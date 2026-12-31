"""Core services. Health data is intentionally simple."""


def health_status():
    return {"status": "ok", "service": "Learning Platform API", "version": "0.1.0"}
