"""
Enhanced PDF Parser with OCR Fallback

Implements parser chain:
1. Fast text extraction (PyMuPDF)
2. Layout-aware extraction fallback
3. OCR fallback if text unusable

pages.json requirements:
- page_number
- clean_text
- chunked_text
- section_hint (abstract, methods, etc.)
- extraction_confidence
"""

from __future__ import annotations

import os
import json
import logging
from typing import Any, Dict, List, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum

import fitz  # PyMuPDF

logger = logging.getLogger("pdf_parser")


class ExtractionMethod(str, Enum):
    """Method used for text extraction."""
    TEXT = "text"           # Direct text extraction
    TEXT_DICT = "text_dict" # Layout-aware with dict output
    OCR = "ocr"            # OCR fallback


@dataclass
class PageData:
    """Extracted page data."""
    page_number: int
    text: str = ""
    clean_text: str = ""
    chunked_text: str = ""
    section_hint: str = ""
    extraction_method: str = ExtractionMethod.TEXT.value
    extraction_confidence: float = 0.0
    metadata: Dict[str, Any] = field(default_factory=dict)


class PDFParseError(Exception):
    """Raised when PDF parsing fails."""
    pass


class OCRUnavailableError(Exception):
    """Raised when OCR is requested but unavailable."""
    pass


def _detect_ocr_availability() -> bool:
    """Check if OCR (pytesseract) is available."""
    try:
        import pytesseract
        return True
    except ImportError:
        return False


def _clean_text(text: str) -> str:
    """Clean extracted text."""
    if not text:
        return ""
    
    # Remove excessive whitespace
    import re
    text = re.sub(r'\s+', ' ', text)
    
    # Remove page numbers that appear alone
    lines = text.split('. ')
    cleaned_lines = []
    for line in lines:
        line = line.strip()
        # Skip lines that are just numbers
        if line and not line.isdigit():
            cleaned_lines.append(line)
    
    return ' '.join(cleaned_lines).strip()


def _chunk_text(text: str, chunk_size: int = 1000) -> List[str]:
    """Chunk text into smaller pieces for LLM processing."""
    if not text:
        return []
    
    words = text.split()
    chunks = []
    current_chunk = []
    current_size = 0
    
    for word in words:
        current_size += len(word) + 1
        if current_size > chunk_size:
            if current_chunk:
                chunks.append(' '.join(current_chunk))
            current_chunk = [word]
            current_size = len(word)
        else:
            current_chunk.append(word)
    
    if current_chunk:
        chunks.append(' '.join(current_chunk))
    
    return chunks


def _detect_section_hint(text: str, page_num: int, total_pages: int) -> str:
    """Detect which section this page likely belongs to."""
    text_lower = text.lower()
    
    # Early pages are typically abstract/intro
    if page_num <= 2:
        if 'abstract' in text_lower:
            return "abstract"
        elif 'introduction' in text_lower or 'motivation' in text_lower:
            return "introduction"
    
    # Middle pages are methods/results
    if page_num <= total_pages * 0.7:
        if any(kw in text_lower for kw in ['method', 'methodology', 'experimental', 'setup', 'approach']):
            return "methods"
        if any(kw in text_lower for kw in ['result', 'finding', 'observation', 'data', 'performance']):
            return "results"
    
    # Late pages are discussion/conclusion
    if any(kw in text_lower for kw in ['conclusion', 'discussion', 'future', 'limitation']):
        return "conclusion"
    
    return ""


def _calculate_confidence(text: str, method: ExtractionMethod) -> float:
    """Calculate extraction confidence score."""
    if not text:
        return 0.0
    
    base_confidence = {
        ExtractionMethod.TEXT: 0.9,
        ExtractionMethod.TEXT_DICT: 0.85,
        ExtractionMethod.OCR: 0.7,
    }.get(method, 0.5)
    
    # Reduce confidence for very short text (might be incomplete)
    if len(text) < 100:
        base_confidence *= 0.7
    
    # Reduce confidence for text with many special characters (OCR noise)
    special_chars = sum(1 for c in text if c in '~!@#$%^&*()_+-={}[]|\\:";\'<>?,./')
    if special_chars > len(text) * 0.1:
        base_confidence *= 0.8
    
    return round(base_confidence, 2)


def _extract_with_pymupdf_text(pdf_bytes: bytes) -> Tuple[List[PageData], ExtractionMethod]:
    """Fast text extraction with PyMuPDF."""
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    pages: List[PageData] = []
    
    try:
        for i in range(doc.page_count):
            page = doc.load_page(i)
            text = page.get_text("text") or ""
            
            page_data = PageData(
                page_number=i + 1,
                text=text,
                clean_text=_clean_text(text),
                chunked_text="".join(_chunk_text(text)),
                section_hint=_detect_section_hint(text, i + 1, doc.page_count),
                extraction_method=ExtractionMethod.TEXT.value,
                extraction_confidence=_calculate_confidence(text, ExtractionMethod.TEXT),
            )
            pages.append(page_data)
    finally:
        doc.close()
    
    return pages, ExtractionMethod.TEXT


def _extract_with_pymupdf_dict(pdf_bytes: bytes) -> Tuple[List[PageData], ExtractionMethod]:
    """Layout-aware extraction using PyMuPDF dict output."""
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    pages: List[PageData] = []
    
    try:
        for i in range(doc.page_count):
            page = doc.load_page(i)
            # Get text with layout preservation
            text = page.get_text("dict")
            
            # Extract text blocks
            full_text = ""
            if isinstance(text, dict):
                for block in text.get("blocks", []):
                    if "lines" in block:
                        for line in block["lines"]:
                            for span in line.get("spans", []):
                                full_text += span.get("text", "")
                            full_text += "\n"
            
            if not full_text:
                full_text = page.get_text("text") or ""
            
            page_data = PageData(
                page_number=i + 1,
                text=full_text,
                clean_text=_clean_text(full_text),
                chunked_text="".join(_chunk_text(full_text)),
                section_hint=_detect_section_hint(full_text, i + 1, doc.page_count),
                extraction_method=ExtractionMethod.TEXT_DICT.value,
                extraction_confidence=_calculate_confidence(full_text, ExtractionMethod.TEXT_DICT),
            )
            pages.append(page_data)
    finally:
        doc.close()
    
    return pages, ExtractionMethod.TEXT_DICT


def _extract_with_ocr(pdf_bytes: bytes) -> Tuple[List[PageData], ExtractionMethod]:
    """OCR fallback using pytesseract."""
    try:
        from PIL import Image
        import pytesseract
    except ImportError as e:
        raise OCRUnavailableError(f"OCR dependencies not available: {e}")
    
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    pages: List[PageData] = []
    
    try:
        for i in range(doc.page_count):
            page = doc.load_page(i)
            
            # Render page to image
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # 2x scale for better OCR
            img_bytes = pix.tobytes("png")
            
            # Open as PIL image
            from io import BytesIO
            img = Image.open(BytesIO(img_bytes))
            
            # Run OCR
            text = pytesseract.image_to_string(img)
            
            page_data = PageData(
                page_number=i + 1,
                text=text,
                clean_text=_clean_text(text),
                chunked_text="".join(_chunk_text(text)),
                section_hint=_detect_section_hint(text, i + 1, doc.page_count),
                extraction_method=ExtractionMethod.OCR.value,
                extraction_confidence=_calculate_confidence(text, ExtractionMethod.OCR),
            )
            pages.append(page_data)
    finally:
        doc.close()
    
    return pages, ExtractionMethod.OCR


def pdf_to_pages(
    pdf_bytes: bytes,
    use_ocr_fallback: bool = True,
    min_text_length: int = 100,
) -> List[Dict[str, Any]]:
    """
    Extract pages from PDF with automatic fallback chain.
    
    Args:
        pdf_bytes: PDF file content
        use_ocr_fallback: Whether to use OCR if text extraction fails
        min_text_length: Minimum text length to consider extraction successful
        
    Returns:
        List of page dicts with extraction metadata
    """
    # Try fast text extraction first
    logger.info("Attempting fast text extraction with PyMuPDF")
    try:
        pages, method = _extract_with_pymupdf_text(pdf_bytes)
        
        # Check if we got usable text
        total_text = sum(len(p.text) for p in pages)
        if total_text >= min_text_length * len(pages):
            logger.info(f"Fast extraction successful: {len(pages)} pages, method={method.value}")
            return _pages_to_dict(pages)
        
        logger.warning(f"Fast extraction produced insufficient text: {total_text} chars")
    except Exception as e:
        logger.warning(f"Fast extraction failed: {e}")
    
    # Try layout-aware extraction
    logger.info("Attempting layout-aware extraction with PyMuPDF dict")
    try:
        pages, method = _extract_with_pymupdf_dict(pdf_bytes)
        
        total_text = sum(len(p.text) for p in pages)
        if total_text >= min_text_length * len(pages):
            logger.info(f"Layout-aware extraction successful: {len(pages)} pages, method={method.value}")
            return _pages_to_dict(pages)
        
        logger.warning(f"Layout-aware extraction produced insufficient text: {total_text} chars")
    except Exception as e:
        logger.warning(f"Layout-aware extraction failed: {e}")
    
    # Try OCR fallback
    if use_ocr_fallback:
        logger.info("Attempting OCR extraction")
        try:
            pages, method = _extract_with_ocr(pdf_bytes)
            logger.info(f"OCR extraction successful: {len(pages)} pages, method={method.value}")
            return _pages_to_dict(pages)
        except OCRUnavailableError as e:
            logger.warning(f"OCR not available: {e}")
        except Exception as e:
            logger.warning(f"OCR extraction failed: {e}")
    
    # If all else fails, return empty pages
    logger.error("All extraction methods failed")
    return []


def _pages_to_dict(pages: List[PageData]) -> List[Dict[str, Any]]:
    """Convert PageData objects to dict format for JSON serialization."""
    return [
        {
            "page_number": p.page_number,
            "text": p.text,
            "clean_text": p.clean_text,
            "chunked_text": p.chunked_text,
            "section_hint": p.section_hint,
            "extraction_method": p.extraction_method,
            "extraction_confidence": p.extraction_confidence,
        }
        for p in pages
    ]


# Backward compatibility functions
def pdf_bytes_to_pages(pdf_bytes: bytes) -> List[Dict[str, Any]]:
    """Legacy function for backward compatibility."""
    return pdf_to_pages(pdf_bytes)


def ensure_pages_json(paper_dir: str, pdf_bytes: bytes | None) -> str:
    """Ensure pages.json exists with enhanced format."""
    path = os.path.join(paper_dir, "pages.json")
    if os.path.exists(path):
        return path
    
    os.makedirs(paper_dir, exist_ok=True)
    
    if pdf_bytes is None:
        pages: List[Dict[str, Any]] = []
    else:
        pages = pdf_to_pages(pdf_bytes)
    
    # Wrap in standard format
    data = {
        "pages": pages,
        "metadata": {
            "extraction_version": "2.0",
            "parser": "pdf_parser.py",
        }
    }
    
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    return path


def pdf_bytes_to_text(pdf_bytes: bytes) -> str:
    """Legacy function for backward compatibility."""
    pages = pdf_to_pages(pdf_bytes)
    return "\n\n".join(p.get("text", "") for p in pages)


# Legacy format converter
def convert_legacy_pages(pages_path: str) -> None:
    """Convert legacy pages.json format to new format."""
    if not os.path.exists(pages_path):
        return
    
    try:
        with open(pages_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        # Check if already in new format
        if isinstance(data, dict) and "pages" in data:
            return
        
        # Convert from array format to new format
        if isinstance(data, list):
            new_data = {
                "pages": data,
                "metadata": {
                    "extraction_version": "2.0",
                    "parser": "pdf_parser.py",
                    "converted_from": "legacy_array_format",
                }
            }
            
            with open(pages_path, "w", encoding="utf-8") as f:
                json.dump(new_data, f, ensure_ascii=False, indent=2)
            
            logger.info(f"Converted {pages_path} to new format")
    except Exception as e:
        logger.warning(f"Could not convert legacy format: {e}")
