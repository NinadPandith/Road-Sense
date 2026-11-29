"""Run the RoadSense API on Modal (serverless; the Tech Stack's fallback to Azure).

Deployed by .github/workflows/deploy-modal.yml:
    modal deploy backend/modal_app.py
Settings come from the Modal secret "roadsense-env", which the workflow fills from the GitHub
"production" environment. The container sleeps when idle and wakes on the next request.
"""

from pathlib import Path

import modal

HERE = Path(__file__).resolve().parent

image = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("libglib2.0-0", "libgl1")  # OpenCV runtime libraries
    .uv_sync(str(HERE))  # exact versions from uv.lock (no dev tools)
    .env({"ENVIRONMENT": "production", "SURVEY_WORKER_ENABLED": "true"})
    .add_local_dir(HERE / "app", "/root/app")
    .add_local_dir(HERE / "alembic", "/root/alembic")
    .add_local_dir(HERE / "scripts", "/root/scripts")
    .add_local_file(HERE / "alembic.ini", "/root/alembic.ini")
)

app = modal.App("roadsense", image=image)


@app.function(
    secrets=[modal.Secret.from_name("roadsense-env")],
    cpu=1.0,
    memory=2048,
    scaledown_window=300,  # stay warm 5 minutes after the last request
    timeout=900,  # long enough for a survey video request
    max_containers=1,  # one instance: the survey worker and rate limits assume it
)
@modal.concurrent(max_inputs=20)
@modal.asgi_app(label="roadsense-api")
def api():
    from app.main import app as fastapi_app

    return fastapi_app
