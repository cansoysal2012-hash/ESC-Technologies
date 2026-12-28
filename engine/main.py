from fastapi import FastAPI

app = FastAPI(title="ESC Engine")


@app.get("/health")
def health():
    return {"status": "ok"}
