from fastapi import FastAPI
from rules import classify_status

app = FastAPI()

@app.post("/analyze")
def analyze(sample: dict):
    status, score, reasons = classify_status(sample)

    return {
        "status_oleo": status,
        "score": score,
        "reasons": reasons
    }


@app.post("/analyze-batch")
def analyze_batch(samples: list):
    results = []

    for sample in samples:
        status, score, reasons = classify_status(sample)

        results.append({
            "status_oleo": status,
            "score": score,
            "reasons": reasons
        })

    return results