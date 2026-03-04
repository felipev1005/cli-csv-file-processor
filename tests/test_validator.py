import os
from csv_tool.validator import validate

def test_validate_creates_errors_file(tmp_path, monkeypatch):
    # Arrange: run inside temp directory
    monkeypatch.chdir(tmp_path)

    # minimal rules
    (tmp_path / "rules.json").write_text(
        '{"required_columns":["id","name"],"key_columns":["id"],"date_columns":[]}',
        encoding="utf-8",
    )

    data_dir = tmp_path / "data"
    data_dir.mkdir()
    (data_dir / "a.csv").write_text("id\n1\n2\n", encoding="utf-8")

    # Act
    validate(str(data_dir))

    # Assert
    assert (tmp_path / "reports" / "errors.csv").exists()
    content = (tmp_path / "reports" / "errors.csv").read_text(encoding="utf-8")
    assert "Missing required column" in content