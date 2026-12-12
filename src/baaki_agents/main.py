from fastapi import FastAPI

app = FastAPI(title="Baaki agents")


@app.get("/health/live")
def live() -> dict[str, str]:
    """Kubernetes restarts the pod if this fails."""
    return {"status": "UP"}


@app.get("/health/ready")
def ready() -> dict[str, str]:
    """Kubernetes stops sending traffic if this fails."""
    return {"status": "UP"}