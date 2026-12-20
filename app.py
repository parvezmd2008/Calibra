"""Start Calibra locally or point Uvicorn at app:app."""

from backend.api import app


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=3000)
