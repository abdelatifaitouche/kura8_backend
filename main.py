from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="kura8",
    version="1",
)


@app.get("/health")
def health():
    return JSONResponse(
        content={
            "health": "healthing",
        },
    )
