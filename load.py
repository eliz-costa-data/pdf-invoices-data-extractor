import pandas as pd
from datetime import datetime
from openpyxl.utils import get_column_letter
from openpyxl.styles import Alignment, Font, PatternFill


def log_progress(message: str, log_file: str = "pipeline_log.txt") -> None:
    """Appends a timestamped progress message to the log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"{timestamp} : {message}\n")


def load_to_excel(df: pd.DataFrame, excel_path: str) -> None:
    """Saves the cleaned DataFrame to Excel with corporate formatting."""
    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Extracted_Invoices")
        worksheet = writer.sheets["Extracted_Invoices"]

        # 1. Adjust column width (min 12, max 60, +5 padding)
        for idx, col in enumerate(df.columns, 1):
            exact_max = max([len(str(v)) for v in df[col]] + [len(str(col))])
            worksheet.column_dimensions[get_column_letter(idx)].width = min(max(exact_max + 5, 12), 60)

        # 2. Style header row (dark navy background + white bold text)
        header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
        header_font = Font(color="FFFFFF", bold=True)
        for row in worksheet.iter_rows(min_row=1, max_row=1):
            for cell in row:
                cell.fill = header_fill
                cell.font = header_font

        # 3. Align all cells left + top vertical alignment + wrap text
        for row in worksheet.iter_rows():
            for cell in row:
                cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)

        # 4. Freeze the top header row so it stays visible when scrolling
        worksheet.freeze_panes = "A2"


def load_to_parquet(df: pd.DataFrame, parquet_path: str) -> None:
    """Saves the cleaned DataFrame to a Parquet file for analytics."""
    df.to_parquet(parquet_path, index=False)