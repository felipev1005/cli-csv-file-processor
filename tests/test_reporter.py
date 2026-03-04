import json
from csv_tool.reporter import summary

def test_summary_writes_report_json(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    data_dir = tmp_path / "data"
    data_dir.mkdir()
    (data_dir / "a.csv").write_text("id,name\n1,A\n2,\n", encoding="utf-8")

    summary(str(data_dir))

    report_file = tmp_path / "reports" / "report.json"
    assert report_file.exists()

    report = json.loads(report_file.read_text(encoding="utf-8"))
    # file key might include path, so just check values exist
    assert len(report) == 1
    first = next(iter(report.values()))
    assert first["rows"] == 2