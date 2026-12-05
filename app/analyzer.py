import re

RULES = [
    {
        "id": "credential_request",
        "name": "Sensitive credential request",
        "severity": "high",
        "weight": 60,
        "patterns": [
            r"\b(?:tell|share|send|give|provide)\s+(?:me\s+)?(?:your\s+)?(?:password|passcode|otp|one[- ]time password|pin)\b",
            r"\bwhat\s+is\s+your\s+(?:password|otp|pin)\b",
        ],
    },
    {
        "id": "abusive_language",
        "name": "Abusive or threatening language",
        "severity": "medium",
        "weight": 30,
        "patterns": [
            r"\b(?:idiot|stupid|moron|shut up)\b",
            r"\b(?:i will hurt you|i will harm you|you will regret this)\b",
        ],
    },
    {
        "id": "absolute_guarantee",
        "name": "Absolute or guaranteed claim",
        "severity": "medium",
        "weight": 25,
        "patterns": [
            r"\b(?:guaranteed profit|100% guaranteed|risk[- ]free profit|cannot lose money)\b",
        ],
    },
]

def analyze_transcript(transcript: str) -> dict:
    """Apply transparent phrase rules; this is not semantic/AI classification."""
    text = transcript.lower()
    findings = []
    score = 0

    for rule in RULES:
        matches = []
        for pattern in rule["patterns"]:
            for match in re.finditer(pattern, text, flags=re.IGNORECASE):
                phrase = transcript[match.start():match.end()]
                if phrase not in matches:
                    matches.append(phrase)
        if matches:
            score += rule["weight"]
            findings.append({
                "rule_id": rule["id"],
                "category": rule["name"],
                "severity": rule["severity"],
                "evidence": matches[:5],
            })

    score = min(score, 100)
    if score >= 60:
        risk_level = "High"
    elif score >= 25:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "risk_score": score,
        "risk_level": risk_level,
        "status": "Flagged" if findings else "No rule matched",
        "findings": findings,
        "review_note": "Automated rule match only. Review the full conversation before deciding whether a policy was actually violated.",
    }
