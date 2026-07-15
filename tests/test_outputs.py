import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    assert REPORT_PATH.exists(), "report.json was not created"
    with REPORT_PATH.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def test_report_file_and_keys():
    """Success criterion: create /app/report.json as a JSON object with exactly the required keys."""
    report_data = _load_report()
    assert isinstance(report_data, dict), "report.json must contain a JSON object"
    assert set(report_data) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }, "report.json must contain exactly total_requests, unique_ips, and top_path"


def test_total_requests():
    """Success criterion: report total_requests equals the number of log entries."""
    report_data = _load_report()
    assert report_data["total_requests"] == 6, "total_requests must be 6"


def test_unique_ips():
    """Success criterion: report unique_ips equals the number of distinct client IPs."""
    report_data = _load_report()
    assert report_data["unique_ips"] == 3, "unique_ips must be 3"


def test_top_path():
    """Success criterion: report top_path equals the most frequently requested path."""
    report_data = _load_report()
    assert report_data["top_path"] == "/index.html", "top_path must be /index.html"
