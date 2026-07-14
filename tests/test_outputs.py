from pathlib import Path
import json


def load_report():
    return json.loads(Path("/app/report.json").read_text())


def test_report_exists():
    """Success criterion: Save the findings to /app/report.json."""
    assert Path("/app/report.json").exists(), "report.json not found"


def test_total_requests_present():
    """Success criterion: Summarize how many requests there were."""
    report = load_report()
    assert "total_requests" in report


def test_clients_present():
    """Success criterion: Summarize the clients involved."""
    report = load_report()
    assert "clients" in report


def test_popular_pages_present():
    """Success criterion: Summarize which pages were popular."""
    report = load_report()
    assert "popular_pages" in report