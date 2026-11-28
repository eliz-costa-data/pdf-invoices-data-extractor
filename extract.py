import os
import re
import pdfplumber
import pandas as pd


def extract_invoices_from_pdfs(folder_path: str = "invoices") -> pd.DataFrame:
    """
    Scans a directory for PDF invoices, extracts raw text from each page using
    pdfplumber, parses structured fields via regex, and returns a raw DataFrame.
    """
    records = []

    if not os.path.exists(folder_path):
        print(f"DEBUG: A pasta '{folder_path}' nao foi encontrada.")
        return pd.DataFrame()

    pdf_files = sorted([f for f in os.listdir(folder_path) if f.lower().endswith(".pdf")])
    print(f"DEBUG: Encontradas {len(pdf_files)} faturas PDF na pasta '{folder_path}/'.")

    for filename in pdf_files:
        file_path = os.path.join(folder_path, filename)
        full_text = ""

        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text() or ""
                full_text += page_text + "\n"

        inv_num_match = re.search(r"Invoice Number:\s*(.+)", full_text)
        inv_date_match = re.search(r"Invoice Date:\s*(.+)", full_text)
        vendor_match = re.search(r"Vendor Name:\s*(.+)", full_text)
        subtotal_match = re.search(r"Subtotal \(EUR\):\s*([\d.,]+)", full_text)
        tax_match = re.search(r"VAT 23% \(EUR\):\s*([\d.,]+)", full_text)
        total_match = re.search(r"Total Amount \(EUR\):\s*([\d.,]+)", full_text)

        records.append({
            "Source_File": filename,
            "Invoice_Number": inv_num_match.group(1).strip() if inv_num_match else "UNKNOWN",
            "Invoice_Date": inv_date_match.group(1).strip() if inv_date_match else "UNKNOWN",
            "Vendor_Name": vendor_match.group(1).strip() if vendor_match else "UNKNOWN",
            "Subtotal_EUR": subtotal_match.group(1).strip() if subtotal_match else "0.0",
            "Tax_EUR": tax_match.group(1).strip() if tax_match else "0.0",
            "Total_EUR": total_match.group(1).strip() if total_match else "0.0"
        })

    return pd.DataFrame(records)