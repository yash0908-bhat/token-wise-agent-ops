import os
from openai import OpenAI
from app.schemas import TriageRequest, TriageResult

SYSTEM_PROMPT = (
    "You are a concise technical triage assistant. "
    "Return a clear summary, practical next steps, and a realistic confidence score (0.0 to 1.0)."
)


def run_triage(payload: TriageRequest) -> TriageResult:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("Missing OPENAI_API_KEY environment variable.")

    model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    client = OpenAI(api_key=api_key)

    response = client.responses.parse(
        model=model,
        temperature=0.1,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Complexity: {payload.complexity}\nTask: {payload.task}",
            },
        ],
        text_format=TriageResult,
    )

    if response.output_parsed is None:
        raise RuntimeError("Model did not return a valid structured response.")
    return response.output_parsed
