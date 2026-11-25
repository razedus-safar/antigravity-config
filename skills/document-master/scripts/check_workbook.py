"""Offline Excel (.xlsx/.xlsm) XML, formula syntax, and error validator."""

import json
import sys
import zipfile
from pathlib import Path
from xml.parsers import expat

import openpyxl

EXCEL_ERRORS = ("#VALUE!", "#DIV/0!", "#REF!", "#NAME?", "#NULL!", "#NUM!", "#N/A")
SUPPORTED_EXTS = {".xlsx", ".xlsm"}


def _check_xml_integrity(path: Path) -> str | None:
    """Verify every XML and rels entry in the workbook archive parses cleanly."""
    try:
        with zipfile.ZipFile(path, "r") as archive:
            for item in archive.infolist():
                if not item.filename.endswith((".xml", ".rels")) or item.file_size > 50_000_000:
                    continue
                data = archive.read(item)
                if b"<!" in data[:128]:
                    continue
                expat.ParserCreate().Parse(data, True)
    except (zipfile.BadZipFile, OSError, expat.ExpatError) as exc:
        return f"{path.name} archive/XML error: {exc}"
    return None


def _has_unbalanced_parens(formula: str) -> bool:
    """Check balanced parentheses in an Excel formula, ignoring quoted strings."""
    depth = 0
    in_quotes = False
    i = 0
    while i < len(formula):
        ch = formula[i]
        if ch == '"':
            if in_quotes and i + 1 < len(formula) and formula[i + 1] == '"':
                i += 2
                continue
            in_quotes = not in_quotes
        elif not in_quotes:
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth < 0:
                    return True
        i += 1
    return in_quotes or depth != 0


def _record_error(summary: dict[str, dict], err_type: str, location: str) -> None:
    entry = summary.setdefault(err_type, {"count": 0, "locations": []})
    entry["count"] += 1
    if len(entry["locations"]) < 20:
        entry["locations"].append(location)


def check_workbook(filename: str) -> dict:
    """Inspect workbook XML, formula counts, syntax balance, and error cells offline."""
    path = Path(filename)
    if not path.is_file():
        return {"error": f"File not found: {filename}"}
    if path.suffix.lower() not in SUPPORTED_EXTS:
        return {"error": f"Unsupported file extension {path.suffix!r}; expected .xlsx or .xlsm"}

    xml_err = _check_xml_integrity(path)
    if xml_err:
        return {"error": xml_err}

    summary: dict[str, dict] = {}
    total_formulas = 0

    wb_formulas = openpyxl.load_workbook(path, data_only=False, read_only=True)
    wb_values = openpyxl.load_workbook(path, data_only=True, read_only=True)
    try:
        for sheet_name in wb_formulas.sheetnames:
            ws_f = wb_formulas[sheet_name]
            for row in ws_f.iter_rows():
                for cell in row:
                    val = cell.value
                    if isinstance(val, str) and val.startswith("="):
                        total_formulas += 1
                        if _has_unbalanced_parens(val):
                            _record_error(summary, "unbalanced_parentheses", f"{sheet_name}!{cell.coordinate}")
                    elif isinstance(val, str):
                        for err in EXCEL_ERRORS:
                            if err in val:
                                _record_error(summary, err, f"{sheet_name}!{cell.coordinate}")
                                break

            ws_v = wb_values[sheet_name]
            for row in ws_v.iter_rows():
                for cell in row:
                    val = cell.value
                    if isinstance(val, str):
                        for err in EXCEL_ERRORS:
                            if val.strip() == err:
                                loc = f"{sheet_name}!{cell.coordinate}"
                                existing = summary.get(err, {}).get("locations", [])
                                if loc not in existing:
                                    _record_error(summary, err, loc)
                                break
    finally:
        wb_formulas.close()
        wb_values.close()

    total_errors = sum(item["count"] for item in summary.values())
    return {
        "status": "errors_found" if total_errors else "success",
        "total_formulas": total_formulas,
        "total_errors": total_errors,
        "error_summary": summary,
    }


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print("Usage: python check_workbook.py <excel_file.xlsx|.xlsm>")
        return 0 if len(sys.argv) == 2 else 1

    result = check_workbook(sys.argv[1])
    print(json.dumps(result, indent=2))
    return 1 if ("error" in result or result.get("total_errors", 0) > 0) else 0


if __name__ == "__main__":
    sys.exit(main())
