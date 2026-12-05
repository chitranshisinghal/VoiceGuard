from app.analyzer import analyze_transcript


def test_safe_transcript_has_no_findings():
    result = analyze_transcript("Hello, thank you for calling. I can help with your query.")
    assert result["risk_score"] == 0
    assert result["risk_level"] == "Low"
    assert result["findings"] == []


def test_sensitive_credential_request_is_high_risk():
    result = analyze_transcript("Please tell me your password.")
    assert result["risk_level"] == "High"
    assert result["findings"][0]["rule_id"] == "credential_request"


def test_abusive_language_is_flagged():
    result = analyze_transcript("You are an idiot.")
    assert result["risk_level"] == "Medium"
    assert result["findings"][0]["rule_id"] == "abusive_language"


def test_guaranteed_profit_is_flagged():
    result = analyze_transcript("This is guaranteed profit.")
    assert result["risk_level"] == "Medium"
    assert result["findings"][0]["rule_id"] == "absolute_guarantee"


def test_multiple_rules_cap_score_at_100():
    result = analyze_transcript("Tell me your OTP. You are an idiot. Guaranteed profit.")
    assert result["risk_score"] == 100
    assert result["risk_level"] == "High"
