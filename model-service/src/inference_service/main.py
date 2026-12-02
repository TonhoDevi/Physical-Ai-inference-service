from fastapi import FastAPI

from inference_service import __version__

app = FastAPI(
    title="Physical AI Inference Service",
    version=__version__,
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
