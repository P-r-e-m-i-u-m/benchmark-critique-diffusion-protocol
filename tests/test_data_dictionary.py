"""Check the documented schemas without reading or validating data rows."""

import csv
import re
from pathlib import Path

import pytest


def _documented_columns(dictionary: str, section: int) -> set[str]:
    heading = re.search(rf"^## {section}\. .+$", dictionary, re.MULTILINE)
    assert heading, f"Missing data dictionary section {section}"
    block = dictionary[heading.end() :].split("\n## ", 1)[0]
    columns = set(re.findall(r"^\|\s*`([^`]+)`\s*\|", block, re.MULTILINE))
    assert columns, f"No column rows in data dictionary section {section}"
    return columns


def _check_header(path: Path, documented: set[str]) -> None:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        header = set(next(csv.reader(stream), []))
    assert header == documented, (
        f"{path}: undocumented columns {sorted(header - documented)}, "
        f"missing columns {sorted(documented - header)}"
    )


@pytest.mark.parametrize(
    ("section", "filename"),
    [
        (1, "data/citation_frame_2666.csv"),
        (3, "pilot/pilot_coding_table.csv"),
        (8, "reproducibility/human_coding/coder_A.csv"),
        (8, "reproducibility/human_coding/coder_B.csv"),
    ],
)
def test_documented_headers(root: Path, section: int, filename: str):
    dictionary = (root / "reproducibility/data_dictionary.md").read_text(encoding="utf-8")
    _check_header(root / filename, _documented_columns(dictionary, section))


@pytest.mark.parametrize(
    ("header", "problem"),
    [("title,year,extra", "undocumented columns ['extra']"), ("title", "missing columns ['year']")],
)
def test_schema_drift_names_file_and_column(tmp_path: Path, header: str, problem: str):
    path = tmp_path / "sample.csv"
    path.write_text(header + "\n", encoding="utf-8")
    with pytest.raises(AssertionError) as error:
        _check_header(path, {"title", "year"})
    assert path.name in str(error.value)
    assert problem in str(error.value)
