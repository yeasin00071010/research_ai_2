from flask import Blueprint, request, redirect, url_for, render_template_string
import threading
import uuid

from config import load_settings, build_config
from orchestrator.controller import run_app_pipeline
from ui.state import create_run, get_run, update_run

bp = Blueprint("routes", __name__)

HOME_HTML = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Research AI</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 24px; }
    .card { border: 1px solid #ddd; padding: 16px; border-radius: 10px; max-width: 880px; }
    input[type=text] { width: 100%; padding: 10px; font-size: 16px; }
    button { padding: 10px 14px; font-size: 16px; cursor: pointer; }
    .row { margin-top: 12px; }
    .small { color: #666; font-size: 13px; }
  </style>
</head>
<body>
  <h2>Research AI</h2>
  <div class="card">
    <form method="post" action="{{ url_for('routes.start_run') }}">
      <div class="row">
        <div class="small">Topic</div>
        <input type="text" name="topic" placeholder="Example: ion thruster, cubesat attitude control" required>
      </div>
      <div class="row">
        <button type="submit">Run</button>
      </div>
      <div class="row small">
        Source: arXiv only (V0).
      </div>
    </form>
  </div>
</body>
</html>
"""

RUN_HTML = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Run {{ run.run_id }}</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 24px; }
    .card { border: 1px solid #ddd; padding: 16px; border-radius: 10px; max-width: 980px; }
    .small { color: #666; font-size: 13px; }
    .bad { color: #d33; }
    pre { background: #f7f7f7; padding: 12px; border-radius: 10px; overflow-x: auto; }
    table { border-collapse: collapse; width: 100%; }
    th, td { border-bottom: 1px solid #eee; text-align: left; padding: 8px; vertical-align: top; }
  </style>
  {% if not run.done %}
  <meta http-equiv="refresh" content="2">
  {% endif %}
</head>
<body>
  <h2>Run</h2>

  <div class="card">
    <div><b>Run ID:</b> {{ run.run_id }}</div>
    <div><b>Topic:</b> {{ run.topic }}</div>
    <div><b>Stage:</b> {{ run.stage }}</div>
    <div><b>Progress:</b> {{ run.progress_now }} / {{ run.progress_total }}</div>
    {% if run.error %}
      <div class="bad"><b>Error:</b> {{ run.error }}</div>
    {% endif %}
    <div class="small">This page auto refreshes while running.</div>
  </div>

  <h3>Saved papers</h3>
  <div class="card">
    {% if run.saved %}
      <table>
        <tr><th>Title</th><th>Published</th><th>PDF</th><th>Paper ID</th></tr>
        {% for p in run.saved %}
          <tr>
            <td>{{ p.title }}</td>
            <td>{{ p.published }}</td>
            <td><a href="{{ p.pdf_url }}" target="_blank">open</a></td>
            <td>{{ p.paper_id }}</td>
          </tr>
        {% endfor %}
      </table>
    {% else %}
      <div class="small">No saved papers yet.</div>
    {% endif %}
  </div>

  <h3>Failures</h3>
  <div class="card">
    {% if run.failed %}
      <table>
        <tr><th>Title</th><th>Error</th></tr>
        {% for f in run.failed %}
          <tr><td>{{ f.title }}</td><td class="bad">{{ f.error }}</td></tr>
        {% endfor %}
      </table>
    {% else %}
      <div class="small">No failures.</div>
    {% endif %}
  </div>

  <h3>Logs</h3>
  <pre>{% for line in run.logs %}{{ line }}\n{% endfor %}</pre>

  <div class="small">
    Files saved to data/papers and run summary to data/runs.
  </div>
</body>
</html>
"""

@bp.get("/")
def home():
    return render_template_string(HOME_HTML)

@bp.post("/start")
def start_run():
    topic = (request.form.get("topic") or "").strip()
    if not topic:
        return redirect(url_for("routes.home"))

    run_id = uuid.uuid4().hex[:10]
    create_run(run_id, topic)

    def worker():
        try:
            settings = load_settings("settings.yaml")
            cfg = build_config(settings)
            run_app_pipeline(cfg, run_id, topic)
        except Exception as e:
            update_run(run_id, stage="error", done=True, error=str(e))

    threading.Thread(target=worker, daemon=True).start()
    return redirect(url_for("routes.run_view", run_id=run_id))

@bp.get("/run/<run_id>")
def run_view(run_id: str):
    run = get_run(run_id)
    if not run:
        return "Run not found", 404
    return render_template_string(RUN_HTML, run=run)
