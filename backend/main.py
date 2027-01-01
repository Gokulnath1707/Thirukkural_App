from fastapi import FastAPI
from pydantic import BaseModel

from alagiduthal_parser import analyze

app = FastAPI(title="Thirukkural App API")


class AlagiduthalRequest(BaseModel):
    kural_text: str


@app.post("/alagiduthal")
def alagiduthal(request: AlagiduthalRequest):
    return analyze(request.kural_text)
