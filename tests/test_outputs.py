import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    with REPORT_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def test_criterion_1_report_exists_and_is_valid_json():
    """Success criterion 1: report.json exists and contains a valid JSON object."""
    assert REPORT_PATH.is_file(), "missing /app/report.json"
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_criterion_2_exact_keys():
    """Success criterion 2: the JSON object contains exactly the required keys."""
    report = load_report()
    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_criterion_3_total_requests():
    """Success criterion 3: total_requests is the number of non-empty log lines."""
    report = load_report()
    assert report["total_requests"] == 6


def test_criterion_4_unique_ips():
    """Success criterion 4: unique_ips is the number of distinct client IPs."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_criterion_5_top_path():
    """Success criterion 5: top_path is the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"