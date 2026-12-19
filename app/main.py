from fastapi import FastAPI, HTTPException
from app.agent_service import run_triage
from app.schemas import TriageRequest, TriageResult

app = FastAPI(title="Token-Wise Agent Ops", version="0.1.0")


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/triage", response_model=TriageResult)
def triage(payload: TriageRequest) -> TriageResult:
    try:
        return run_triage(payload)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
