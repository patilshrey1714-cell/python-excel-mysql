"""Step 1 & 2: Create, append to, and read user records in an Excel (.xlsx) file."""

from pathlib import Path
from typing import Dict, List, Union
from openpyxl import Workbook, load_workbook

HEADERS = ["user_name", "age", "phone_number", "address"]

def create_or_append_user(
    excel_path: Union[str, Path],
    user_name: str,
    age: int,
    phone_number: str,
    address: str,
) -> Path:
    """Create the Excel file if missing, ensure headers exist, and append one user row."""
    path = Path(excel_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.exists():
        wb = load_workbook(path)
        ws = wb.active
        if ws.max_row == 0 or [cell.value for cell in ws[1]] != HEADERS:
            ws.delete_rows(1, ws.max_row)
            ws.append(HEADERS)
    else:
        wb = Workbook()
        ws = wb.active
        ws.title = "Users"
        ws.append(HEADERS)

    ws.append([
        str(user_name).strip(),
        int(age),
        str(phone_number).strip(),
        str(address).strip(),
    ])
    wb.save(path)
    return path


def read_users_from_excel(excel_path: Union[str, Path]) -> List[Dict[str, Union[str, int]]]:
    """Read user rows from an Excel (.xlsx) file and return a list of dicts."""
    path = Path(excel_path)
    if not path.exists():
        raise FileNotFoundError(f"Excel file not found: {path}")

    wb = load_workbook(path, data_only=True)
    ws = wb.active

    rows = list(ws.iter_rows(values_only=True))
    if not rows:
        return []

    records: List[Dict[str, Union[str, int]]] = []
    for row in rows[1:]:
        if not row or all(val is None or str(val).strip() == "" for val in row):
            continue
        user_name = str(row[0]).strip() if len(row) > 0 and row[0] is not None else ""
        age_raw = row[1] if len(row) > 1 and row[1] is not None else 0
        phone_number = str(row[2]).strip() if len(row) > 2 and row[2] is not None else ""
        address = str(row[3]).strip() if len(row) > 3 and row[3] is not None else ""

        if not user_name:
            continue

        records.append({
            "user_name": user_name,
            "age": int(age_raw),
            "phone_number": phone_number,
            "address": address,
        })

    return records
