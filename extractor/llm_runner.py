from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional, Tuple, List, Union
import json
import os
import re
import time
import hashlib
import requests
import logging

# Configure logging
logger = logging.getLogger("ollama_client")


# ----------------------------
# Public API (what your app calls)
# ----------------------------
# llm_generate_text(llm_cfg, prompt) -> str
# llm_generate_json(llm_cfg, prompt) -> dict
# check_ollama_health(llm_cfg) -> dict
# warmup_ollama(llm_cfg) -> bool
#
# Designed for local Ollama with:
# - timeouts
# - retries + backoff
# - shorter retry prompt on failure
# - JSON extraction + repair attempts
# - optional /api/chat fallback
# - stable options defaults
# - health checks at startup
# - model warmup


class LLMError(RuntimeError):
    pass


class LLMTimeout(LLMError):
    pass


class LLMHTTPError(LLMError):
    pass


class LLMParseError(LLMError):
    pass


class LLMHealthError(LLMError):
    """Raised when Ollama health check fails."""
    pass


class OllamaNotAvailableError(LLMHealthError):
    """Raised when Ollama is not available at startup."""
    pass


class OllamaModelNotFoundError(LLMHealthError):
    """Raised when the specified model is not available."""
    pass


@dataclass
class OllamaResult:
    text: str
    raw: Dict[str, Any]
    endpoint: str
    elapsed_sec: float


# ----------------------------
# Config helpers
# ----------------------------

class OllamaClient:
    """
    Enhanced Ollama client with health check, warmup, and structured logging.
    
    Usage:
        client = OllamaClient(llm_cfg)
        client.ensure_healthy()  # Call at startup
        response = client.generate(prompt)
        json_response = client.generate_json(prompt)
    """
    
    def __init__(self, llm_cfg: Dict[str, Any]):
        self.llm_cfg = llm_cfg
        self.base_url = _normalize_base_url(_cfg_get_str(llm_cfg, "base_url", "http://127.0.0.1:11434"))
        self.model = _cfg_get_str(llm_cfg, "model", "mistral:latest")
        self.timeout_sec = _cfg_get_int(llm_cfg, "timeout_sec", 300)
        self.max_retries = _cfg_get_int(llm_cfg, "max_retries", 2)
        self._healthy = False
        self._warm = False
    
    def is_healthy(self) -> bool:
        """Check if Ollama is running and responsive."""
        try:
            tags_url = f"{self.base_url}/api/tags"
            _requests_post_json(tags_url, {}, timeout_sec=10)
            return True
        except Exception:
            return False
    
    def ensure_healthy(self, max_attempts: int = 3, backoff_sec: float = 2.0) -> bool:
        """
        Ensure Ollama is healthy, retrying if necessary.
        
        Returns:
            True if healthy, False otherwise
        """
        import time
        
        for attempt in range(1, max_attempts + 1):
            if self.is_healthy():
                self._healthy = True
                print(f"[OllamaClient] Connected to Ollama at {self.base_url}")
                return True
            
            if attempt < max_attempts:
                wait_time = backoff_sec * attempt
                print(f"[OllamaClient] Waiting for Ollama... ({attempt}/{max_attempts}, retrying in {wait_time}s)")
                time.sleep(wait_time)
        
        print(f"[OllamaClient] WARNING: Could not connect to Ollama at {self.base_url}")
        return False
    
    def warmup(self, prompt: str = "Hello") -> bool:
        """
        Perform a warmup call to load the model into memory.
        
        Returns:
            True if warmup successful
        """
        if self._warm:
            return True
        
        try:
            print(f"[OllamaClient] Warming up model {self.model}...")
            result = _ollama_generate_once(
                base_url=self.base_url,
                model=self.model,
                prompt=prompt,
                timeout_sec=self.timeout_sec,
                options=_ollama_options_from_cfg(self.llm_cfg),
            )
            if result.text:
                self._warm = True
                print(f"[OllamaClient] Model {self.model} is ready")
                return True
        except Exception as e:
            print(f"[OllamaClient] Warmup failed: {e}")
        
        return False
    
    def generate(self, prompt: str) -> str:
        """Generate text from prompt."""
        result = llm_generate_text(self.llm_cfg, prompt)
        return result
    
    def generate_json(self, prompt: str) -> Dict[str, Any]:
        """Generate JSON from prompt."""
        result = llm_generate_json(self.llm_cfg, prompt)
        return result


# Legacy functions for backward compatibility
def get_ollama_client(llm_cfg: Dict[str, Any]) -> OllamaClient:
    """Get an OllamaClient instance."""
    return OllamaClient(llm_cfg)


def check_ollama_health(llm_cfg: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Check if Ollama is healthy.
    
    Returns:
        (is_healthy, message)
    """
    client = OllamaClient(llm_cfg)
    if client.ensure_healthy(max_attempts=2, backoff_sec=1.0):
        return True, f"Ollama is healthy at {client.base_url}"
    return False, f"Cannot connect to Ollama at {client.base_url}"


def warmup_ollama(llm_cfg: Dict[str, Any]) -> bool:
    """
    Warmup the Ollama model.
    
    Returns:
        True if successful
    """
    client = OllamaClient(llm_cfg)
    if not client.ensure_healthy():
        return False
    return client.warmup()


def _cfg_get_str(cfg: Dict[str, Any], key: str, default: str) -> str:
    v = cfg.get(key, default)
    return str(v) if v is not None else default


def _cfg_get_int(cfg: Dict[str, Any], key: str, default: int) -> int:
    v = cfg.get(key, default)
    try:
        return int(v)
    except Exception:
        return default


def _cfg_get_float(cfg: Dict[str, Any], key: str, default: float) -> float:
    v = cfg.get(key, default)
    try:
        return float(v)
    except Exception:
        return default


def _cfg_get_bool(cfg: Dict[str, Any], key: str, default: bool) -> bool:
    v = cfg.get(key, default)
    if isinstance(v, bool):
        return v
    if isinstance(v, str):
        return v.strip().lower() in ("1", "true", "yes", "y", "on")
    return default


def _normalize_base_url(base_url: str) -> str:
    base_url = (base_url or "").strip()
    if not base_url:
        return "http://127.0.0.1:11434"
    return base_url.rstrip("/")


# ----------------------------
# Ollama options (good defaults)
# ----------------------------

def _ollama_options_from_cfg(llm_cfg: Dict[str, Any]) -> Dict[str, Any]:
    # Keep conservative defaults for stability.
    # You can override in settings.yaml under llm.options.
    options = dict(llm_cfg.get("options", {}) or {})

    # Common stability knobs.
    options.setdefault("temperature", _cfg_get_float(llm_cfg, "temperature", 0.2))
    options.setdefault("top_p", _cfg_get_float(llm_cfg, "top_p", 0.9))
    options.setdefault("top_k", _cfg_get_int(llm_cfg, "top_k", 40))

    # Context and output length.
    # num_ctx is model dependent. Keep moderate to avoid RAM blowups.
    options.setdefault("num_ctx", _cfg_get_int(llm_cfg, "num_ctx", 4096))

    # num_predict is output tokens. Large values can hang locally.
    options.setdefault("num_predict", _cfg_get_int(llm_cfg, "num_predict", 1200))

    # Repetition control.
    options.setdefault("repeat_penalty", _cfg_get_float(llm_cfg, "repeat_penalty", 1.1))

    # Threading. Let Ollama decide unless user overrides.
    if "num_thread" in llm_cfg:
        options["num_thread"] = _cfg_get_int(llm_cfg, "num_thread", 0)

    return options


# ----------------------------
# Prompt utilities
# ----------------------------

def _hash_prompt(prompt: str) -> str:
    return hashlib.sha256(prompt.encode("utf-8", errors="ignore")).hexdigest()[:12]


def _compress_whitespace(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip())


def _shorten_prompt_for_retry(prompt: str, max_chars: int = 8000) -> str:
    # Keep the front instructions, clip evidence, keep the tail constraints.
    p = prompt or ""
    if len(p) <= max_chars:
        return p

    head = p[: max_chars // 2]
    tail = p[-(max_chars // 3):]
    mid_notice = "\n\n[TRUNCATED FOR RETRY: evidence reduced]\n\n"
    return head + mid_notice + tail


def _json_only_guard(prompt: str) -> str:
    # Strengthen "JSON only" behavior for local models.
    # This reduces Markdown fences and chatter.
    guard = (
        "Return only valid JSON. No Markdown. No code fences. No comments. "
        "No trailing commas. Use double quotes for keys and strings.\n"
    )
    if "Return only JSON" in prompt or "Output only JSON" in prompt:
        return prompt
    return guard + prompt


# ----------------------------
# HTTP layer
# ----------------------------

def _requests_post_json(
    url: str,
    payload: Dict[str, Any],
    timeout_sec: int,
) -> Dict[str, Any]:
    try:
        r = requests.post(url, json=payload, timeout=timeout_sec)
    except requests.Timeout as e:
        raise LLMTimeout(f"Timeout calling {url} after {timeout_sec}s") from e
    except requests.RequestException as e:
        raise LLMHTTPError(f"Request error calling {url}: {e}") from e

    if r.status_code >= 400:
        # Try to capture Ollama error message.
        body = ""
        try:
            body = r.text[:1000]
        except Exception:
            body = ""
        raise LLMHTTPError(f"HTTP {r.status_code} from {url}. Body: {body}")

    try:
        return r.json()
    except Exception as e:
        txt = ""
        try:
            txt = r.text[:2000]
        except Exception:
            txt = ""
        raise LLMParseError(f"Non-JSON response from {url}. Body: {txt}") from e


def _ollama_probe_endpoints(base_url: str, timeout_sec: int) -> Tuple[bool, bool]:
    # Returns (has_generate, has_chat) by probing /api/tags and assuming endpoints exist.
    # Ollama typically supports both in modern versions, but keep safe.
    tags_url = f"{base_url}/api/tags"
    try:
        _ = _requests_post_json(tags_url, payload={}, timeout_sec=timeout_sec)
    except Exception:
        # If tags fails, still allow trying endpoints. Some setups block tags.
        return True, True
    return True, True


# ----------------------------
# Core Ollama calls
# ----------------------------

def _ollama_generate_once(
    base_url: str,
    model: str,
    prompt: str,
    timeout_sec: int,
    options: Dict[str, Any],
    endpoint_preference: str = "generate",  # generate | chat
) -> OllamaResult:
    base_url = _normalize_base_url(base_url)
    model = (model or "").strip()
    if not model:
        raise ValueError("llm_cfg.model is empty")

    # Some models behave better on /api/chat with a system prompt.
    # Some behave better on /api/generate.
    # We support both.

    t0 = time.time()
    
    logger.debug(f"Generating with {endpoint_preference} endpoint, model={model}, timeout={timeout_sec}s")
    
    if endpoint_preference == "chat":
        url = f"{base_url}/api/chat"
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": "You are a precise research assistant."},
                {"role": "user", "content": prompt},
            ],
            "stream": False,
            "options": options,
        }
        raw = _requests_post_json(url, payload, timeout_sec)
        # Ollama chat response typically has: message: {content: "..."}
        text = ""
        msg = raw.get("message") or {}
        if isinstance(msg, dict):
            text = str(msg.get("content") or "")
        if not text:
            # Some versions return "response"
            text = str(raw.get("response") or "")
        elapsed = time.time() - t0
        logger.info(f"Ollama generation successful: endpoint=chat, elapsed={elapsed:.2f}s")
        return OllamaResult(text=text, raw=raw, endpoint="chat", elapsed_sec=elapsed)

    # default generate
    url = f"{base_url}/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": options,
    }
    raw = _requests_post_json(url, payload, timeout_sec)
    text = str(raw.get("response") or "")
    elapsed = time.time() - t0
    logger.info(f"Ollama generation successful: endpoint=generate, elapsed={elapsed:.2f}s")
    return OllamaResult(text=text, raw=raw, endpoint="generate", elapsed_sec=elapsed)


def _ollama_generate_with_retries(
    llm_cfg: Dict[str, Any],
    prompt: str,
    want_json: bool,
) -> OllamaResult:
    base_url = _cfg_get_str(llm_cfg, "base_url", "http://127.0.0.1:11434")
    model = _cfg_get_str(llm_cfg, "model", "mistral:latest")
    timeout_sec = _cfg_get_int(llm_cfg, "timeout_sec", 300)
    
    logger.debug(f"Starting generation with model={model}, want_json={want_json}")

    # Retry controls
    max_retries = _cfg_get_int(llm_cfg, "max_retries", 2)
    backoff_base = _cfg_get_float(llm_cfg, "backoff_base_sec", 1.2)
    backoff_mul = _cfg_get_float(llm_cfg, "backoff_mul", 1.8)

    # Endpoint preference
    prefer = _cfg_get_str(llm_cfg, "endpoint", "generate").lower()
    if prefer not in ("generate", "chat", "auto"):
        prefer = "generate"

    options = _ollama_options_from_cfg(llm_cfg)

    # For JSON tasks, reduce creativity.
    if want_json:
        options = dict(options)
        options["temperature"] = min(float(options.get("temperature", 0.2)), 0.2)
        options["top_p"] = min(float(options.get("top_p", 0.9)), 0.9)

    # If auto, we try generate first, then chat.
    has_gen, has_chat = _ollama_probe_endpoints(_normalize_base_url(base_url), min(timeout_sec, 15))

    endpoint_order: List[str] = []
    if prefer == "auto":
        if has_gen:
            endpoint_order.append("generate")
        if has_chat:
            endpoint_order.append("chat")
        if not endpoint_order:
            endpoint_order = ["generate", "chat"]
    else:
        endpoint_order = [prefer]
        if prefer == "generate" and has_chat:
            endpoint_order.append("chat")
        if prefer == "chat" and has_gen:
            endpoint_order.append("generate")

    last_err: Optional[Exception] = None

    # Attempt 0 uses original prompt and options
    # Retry attempts shorten prompt and reduce num_predict
    prompt0 = prompt
    if want_json:
        prompt0 = _json_only_guard(prompt0)

    for attempt in range(0, max_retries + 1):
        # Adjust prompt for retry
        cur_prompt = prompt0 if attempt == 0 else _shorten_prompt_for_retry(prompt0)

        # Adjust options for retry
        cur_opts = dict(options)
        if attempt >= 1:
            # Reduce output and speed up
            cur_opts["num_predict"] = max(300, int(cur_opts.get("num_predict", 1200) * 0.6))
            cur_opts["temperature"] = max(0.1, float(cur_opts.get("temperature", 0.2)) * 0.8)

        # Try endpoints in order
        for ep in endpoint_order:
            try:
                res = _ollama_generate_once(
                    base_url=base_url,
                    model=model,
                    prompt=cur_prompt,
                    timeout_sec=timeout_sec,
                    options=cur_opts,
                    endpoint_preference=ep,
                )
                if not (res.text or "").strip():
                    raise LLMParseError(f"Empty model output via {ep}")

                return res

            except (LLMTimeout, LLMHTTPError, LLMParseError) as e:
                last_err = e
                logger.warning(f"Attempt {attempt+1} failed with {ep}: {str(e)}")

        # Backoff before next attempt
        if attempt < max_retries:
            sleep_s = backoff_base * (backoff_mul ** attempt)
            logger.debug(f"Retrying after {sleep_s:.1f}s (attempt {attempt+1}/{max_retries})")
            time.sleep(sleep_s)

    logger.error(f"Ollama generation failed after {max_retries+1} attempts. Last error: {last_err}")
    raise LLMError(f"Ollama failed after retries. Last error: {last_err}")


# ----------------------------
# JSON extraction and repair
# ----------------------------

_JSON_BLOCK_RE = re.compile(r"\{.*\}", re.DOTALL)


def _extract_json_object(text: str) -> Dict[str, Any]:
    # Best effort JSON extraction.
    # Handles:
    # - pure JSON
    # - JSON wrapped in text
    # - JSON inside code fences
    raw = (text or "").strip()

    # Remove code fences if present
    raw = raw.replace("```json", "```").replace("```JSON", "```")
    if raw.startswith("```") and raw.endswith("```"):
        raw = raw.strip("`").strip()

    # Try direct parse
    try:
        obj = json.loads(raw)
        if isinstance(obj, dict):
            return obj
        # If list returned, wrap to dict for compatibility
        return {"items": obj}
    except Exception:
        pass

    # Find first { ... } block
    m = _JSON_BLOCK_RE.search(raw)
    if not m:
        raise LLMParseError("No JSON object found in model output")

    block = m.group(0)

    # Try parse block
    try:
        obj = json.loads(block)
        if isinstance(obj, dict):
            return obj
        return {"items": obj}
    except Exception:
        pass

    # Repair common mistakes:
    # - trailing commas
    # - single quotes
    repaired = block

    # Remove trailing commas before } or ]
    repaired = re.sub(r",\s*([}\]])", r"\1", repaired)

    # Replace single quotes with double quotes cautiously
    # This is imperfect but helps many local outputs.
    if "'" in repaired and '"' not in repaired:
        repaired = repaired.replace("'", '"')

    try:
        obj = json.loads(repaired)
        if isinstance(obj, dict):
            return obj
        return {"items": obj}
    except Exception as e:
        preview = _compress_whitespace(raw)[:260]
        raise LLMParseError(f"Failed to parse JSON. Preview: {preview}") from e


def _force_schema_defaults(obj: Dict[str, Any], defaults: Dict[str, Any]) -> Dict[str, Any]:
    out = dict(defaults)
    out.update(obj or {})
    return out


# ----------------------------
# Public functions
# ----------------------------


def check_ollama_health(llm_cfg: Dict[str, Any]) -> Dict[str, Any]:
    """
    Check if Ollama is available and the specified model is loaded.
    
    Args:
        llm_cfg: LLM configuration dict
        
    Returns:
        Dict with status: {available: bool, model_available: bool, message: str, models: list}
    """
    base_url = _cfg_get_str(llm_cfg, "base_url", "http://127.0.0.1:11434")
    model = _cfg_get_str(llm_cfg, "model", "mistral:latest")
    timeout = _cfg_get_int(llm_cfg, "timeout_sec", 30)
    
    result = {
        "available": False,
        "model_available": False,
        "message": "",
        "models": [],
        "base_url": base_url,
        "model": model,
    }
    
    # Try to get list of available models
    tags_url = f"{_normalize_base_url(base_url)}/api/tags"
    try:
        response = requests.get(tags_url, timeout=timeout)
        if response.status_code == 200:
            result["available"] = True
            data = response.json()
            models = data.get("models", [])
            result["models"] = [m.get("name", "") for m in models]
            
            # Check if our model is available
            model_short = model.split(":")[0] if ":" in model else model
            for m in models:
                m_name = m.get("name", "")
                if model_short in m_name or m_name.startswith(model_short):
                    result["model_available"] = True
                    result["message"] = f"Model '{model}' is available"
                    break
            
            if not result["model_available"]:
                result["message"] = f"Model '{model}' not found. Available: {result['models']}"
        else:
            result["message"] = f"Ollama returned status {response.status_code}"
    except requests.exceptions.ConnectionError:
        result["message"] = f"Cannot connect to Ollama at {base_url}. Is Ollama running?"
    except requests.exceptions.Timeout:
        result["message"] = f"Timeout connecting to Ollama at {base_url}"
    except Exception as e:
        result["message"] = f"Error checking Ollama: {str(e)}"
    
    logger.info(f"Ollama health check: {result}")
    return result


def warmup_ollama(llm_cfg: Dict[str, Any]) -> bool:
    """
    Warm up Ollama by making a small generation request.
    
    This helps ensure the model is loaded into memory before
    the main pipeline runs.
    
    Args:
        llm_cfg: LLM configuration dict
        
    Returns:
        True if warmup successful, False otherwise
    """
    model = _cfg_get_str(llm_cfg, "model", "mistral:latest")
    base_url = _cfg_get_str(llm_cfg, "base_url", "http://127.0.0.1:11434")
    timeout = _cfg_get_int(llm_cfg, "timeout_sec", 120)
    
    # Simple warmup prompt
    warmup_prompt = "Hello."
    
    try:
        logger.info(f"Warming up Ollama model: {model}")
        result = _ollama_generate_once(
            base_url=base_url,
            model=model,
            prompt=warmup_prompt,
            timeout_sec=timeout,
            options={"num_predict": 5, "temperature": 0.1},
        )
        
        if result.text and result.text.strip():
            logger.info(f"Ollama warmup successful for model: {model}")
            return True
        else:
            logger.warning(f"Ollama warmup returned empty response")
            return False
            
    except Exception as e:
        logger.warning(f"Ollama warmup failed: {str(e)}")
        return False


def ensure_ollama_ready(llm_cfg: Dict[str, Any], warmup: bool = True) -> Dict[str, Any]:
    """
    Ensure Ollama is ready for use.
    
    Runs health check and optionally warms up the model.
    
    Args:
        llm_cfg: LLM configuration dict
        warmup: Whether to warm up the model
        
    Returns:
        Health check result dict
    """
    # First check health
    health = check_ollama_health(llm_cfg)
    
    if not health["available"]:
        logger.error(f"Ollama not available: {health['message']}")
        raise OllamaNotAvailableError(health["message"])
    
    if not health["model_available"]:
        logger.error(f"Model not available: {health['message']}")
        raise OllamaModelNotFoundError(health["message"])
    
    # Optionally warm up
    if warmup:
        if not warmup_ollama(llm_cfg):
            logger.warning("Ollama warmup failed, but continuing anyway")
    
    return health


def llm_generate_text(llm_cfg: Dict[str, Any], prompt: str) -> str:
    provider = _cfg_get_str(llm_cfg, "provider", "ollama").lower()
    if provider != "ollama":
        raise ValueError(f"Unsupported provider for local mode: {provider}")

    if not _cfg_get_bool(llm_cfg, "enabled", True):
        raise LLMError("LLM is disabled")

    # Cheap cache if you want it (off by default)
    # Stores last outputs in a temp folder.
    use_cache = _cfg_get_bool(llm_cfg, "cache_enabled", False)
    cache_dir = _cfg_get_str(llm_cfg, "cache_dir", os.path.join(".cache", "llm"))
    cache_key = _hash_prompt((_cfg_get_str(llm_cfg, "model", "") + "\n" + (prompt or "")))

    if use_cache:
        os.makedirs(cache_dir, exist_ok=True)
        cache_path = os.path.join(cache_dir, f"{cache_key}.txt")
        if os.path.exists(cache_path):
            try:
                with open(cache_path, "r", encoding="utf-8") as f:
                    cached = f.read()
                if cached.strip():
                    return cached
            except Exception:
                pass

    res = _ollama_generate_with_retries(llm_cfg, prompt, want_json=False)
    text = (res.text or "").strip()

    if use_cache:
        try:
            with open(cache_path, "w", encoding="utf-8") as f:
                f.write(text)
        except Exception:
            pass

    return text


def llm_generate_json(llm_cfg: Dict[str, Any], prompt: str) -> Dict[str, Any]:
    provider = _cfg_get_str(llm_cfg, "provider", "ollama").lower()
    if provider != "ollama":
        raise ValueError(f"Unsupported provider for local mode: {provider}")

    if not _cfg_get_bool(llm_cfg, "enabled", True):
        raise LLMError("LLM is disabled")

    # For JSON, keep smaller output to reduce failures.
    # You can override llm_cfg.num_predict for JSON tasks by setting json_num_predict.
    json_num_predict = _cfg_get_int(llm_cfg, "json_num_predict", 900)

    llm_cfg2 = dict(llm_cfg)
    opts = _ollama_options_from_cfg(llm_cfg2)
    opts["num_predict"] = min(int(opts.get("num_predict", 1200)), json_num_predict)
    llm_cfg2["options"] = opts

    prompt2 = _json_only_guard(prompt)
    res = _ollama_generate_with_retries(llm_cfg2, prompt2, want_json=True)

    obj = _extract_json_object(res.text)

    # Optional: ensure keys exist if you want strict output.
    defaults = llm_cfg.get("json_defaults")
    if isinstance(defaults, dict) and defaults:
        obj = _force_schema_defaults(obj, defaults)

    return obj


# ----------------------------
# Optional helpers (nice for debugging)
# ----------------------------

def ollama_healthcheck(llm_cfg: Dict[str, Any]) -> Dict[str, Any]:
    base_url = _normalize_base_url(_cfg_get_str(llm_cfg, "base_url", "http://127.0.0.1:11434"))
    timeout_sec = min(_cfg_get_int(llm_cfg, "timeout_sec", 300), 10)
    url = f"{base_url}/api/tags"
    return _requests_post_json(url, payload={}, timeout_sec=timeout_sec)


def ollama_list_models(llm_cfg: Dict[str, Any]) -> List[str]:
    data = ollama_healthcheck(llm_cfg)
    models = data.get("models") or []
    out = []
    for m in models:
        name = m.get("name") or m.get("model")
        if name:
            out.append(str(name))
    return out


def explain_llm_cfg(llm_cfg: Dict[str, Any]) -> Dict[str, Any]:
    # Useful for UI debug.
    base_url = _normalize_base_url(_cfg_get_str(llm_cfg, "base_url", "http://127.0.0.1:11434"))
    return {
        "enabled": _cfg_get_bool(llm_cfg, "enabled", False),
        "provider": _cfg_get_str(llm_cfg, "provider", "ollama"),
        "base_url": base_url,
        "model": _cfg_get_str(llm_cfg, "model", ""),
        "timeout_sec": _cfg_get_int(llm_cfg, "timeout_sec", 300),
        "options": _ollama_options_from_cfg(llm_cfg),
        "max_retries": _cfg_get_int(llm_cfg, "max_retries", 2),
    }
