from csv_tool.cleaner import clean

def test_clean_trims_and_normalizes_headers(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    (tmp_path / "rules.json").write_text(
        '{"required_columns":["id"],"key_columns":["id"],"date_columns":["date"]}',
        encoding="utf-8",
    )

    data_dir = tmp_path / "data"
    data_dir.mkdir()
    (data_dir / "a.csv").write_text(" ID , Date \n 1 , 01/02/2026 \n", encoding="utf-8")

    clean(str(data_dir))

    out = tmp_path / "output" / "clean_a.csv"
    assert out.exists()

    content = out.read_text(encoding="utf-8")
    assert "id,date" in content.lower()
    assert "2026-02-01" in content