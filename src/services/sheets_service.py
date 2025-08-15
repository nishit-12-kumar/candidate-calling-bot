"""Google Sheets read/write layer — the single source of candidate data."""
from google.oauth2 import service_account
from googleapiclient.discovery import build

from config import Config

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]


class SheetsService:
    def __init__(self):
        self.spreadsheet_id = Config.SPREADSHEET_ID
        self.service = build(
            "sheets", "v4",
            credentials=service_account.Credentials.from_service_account_file(
                Config.GOOGLE_SHEETS_CREDENTIALS_FILE, scopes=SCOPES
            ),
        )

    def _get_rows(self, rng="Sheet1!A:J"):
        """Fetch all rows from the sheet."""
        result = self.service.spreadsheets().values().get(
            spreadsheetId=self.spreadsheet_id, range=rng
        ).execute()
        return result.get("values", [])

    def _find_row_index(self, phone, rows):
        """Find row index (0-based) by phone number in column C (index 2)."""
        for idx, row in enumerate(rows):
            if len(row) > 2 and phone in row[2]:
                return idx
        return None

    def _update_cell(self, cell, value):
        """Update a specific cell in A1 notation."""
        self.service.spreadsheets().values().update(
            spreadsheetId=self.spreadsheet_id,
            range=cell,
            valueInputOption="RAW",
            body={"values": [[value]]},
        ).execute()

    def update_candidate_answer(self, phone, question_index, answer):
        rows = self._get_rows()
        row_idx = self._find_row_index(phone, rows)
        if row_idx is None:
            return False
        col_index = 5 + question_index  # F = index 5
        cell = f"{chr(65 + col_index)}{row_idx + 1}"
        self._update_cell(cell, answer)
        print(f"Updated {cell} with {answer}")
        return True

    def update_call_status(self, phone, status):
        rows = self._get_rows()
        row_idx = self._find_row_index(phone, rows)
        if row_idx is None:
            return False
        col_index = 4  # E = index 4
        cell = f"{chr(65 + col_index)}{row_idx + 1}"
        self._update_cell(cell, status)
        print(f"Updated {cell} with {status}")
        return True

    def get_all_candidates(self):
        rows = self._get_rows()
        candidates = []
        for row in rows[1:]:  # Skip header
            candidates.append({
                "id": row[0] if len(row) > 0 else "",
                "name": row[1] if len(row) > 1 else "",
                "phone": row[2] if len(row) > 2 else "",
                "job_description_link": row[3] if len(row) > 3 else "#",
                "status": row[4] if len(row) > 4 else None,
                "error": row[5] if len(row) > 5 else None,
            })
        return candidates
