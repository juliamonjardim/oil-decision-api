def classify_status(sample):
    score = 0
    reasons = []

    # iron
    if sample["ferro"] > 300:
        score += 3
        reasons.append("High Ferro")
    elif sample["ferro"] > 100:
        score += 2
    elif sample["ferro"] > 30:
        score += 1

    # PQ INDEX
    if sample["pq_index"] > 80:
        score += 3
        reasons.append("High PQ Index")
    elif sample["pq_index"] > 30:
        score += 2
    elif sample["pq_index"] > 10:
        score += 1

    # Silicon
    if sample["silicio"] > 15:
        score += 2
        reasons.append("Contamination (Silicon)")
    elif sample["silicio"] > 5:
        score += 1

    # Sodium
    if sample["sodio"] > 8:
        score += 2
        reasons.append("Coolant contamination")
    elif sample["sodio"] > 2:
        score += 1

    # KF
    if sample["kf_volumetrico"] > 350:
        score += 3
        reasons.append("Water contamination")
    elif sample["kf_volumetrico"] > 200:
        score += 2
    elif sample["kf_volumetrico"] > 120:
        score += 1

    # Visual
    visual = sample["visual"].lower()

    if score >= 3 or "metálicas" in visual or sample["pq_index"] > 50:
        status = "Observação"
    else:
        status = "Normal"

    if "escura" in visual:
        score += 1
        reasons.append("Oil degradation")

    if "turva" in visual:
        score += 1
        reasons.append("Oil turbidity")

    return status, score, reasons