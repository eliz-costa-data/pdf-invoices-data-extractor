# PDF Invoices Data Extractor (pdfplumber + Regex + Pandas ETL)

An automated Python ETL pipeline that scans directories of vendor PDF invoices, extracts structured financial fields using *pdfplumber* and *Regular Expressions (re)*, validates subtotal and tax calculations, and exports consolidated executive-ready Excel and Parquet reports.

## Business Problem & Solution
Accounting and finance teams often spend hours manually typing data from supplier PDF invoices into spreadsheets. This automated pipeline parses multiple PDF invoices in seconds, cleans currency strings into real numeric types, runs an automated mathematical audit (Subtotal + Tax = Total), deduplicates records, and generates a formatted Excel workbook ready for accounting software or BI tools.

## Sample Output Preview (extracted_invoices_report.xlsx)

| Invoice_Date | Invoice_Number | Vendor_Name | Subtotal_EUR | Tax_EUR | Total_EUR | Math_Check | Source_File | Extracted_At |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-11-05 | INV-2026-001 | Lusitania Cloud Services Lda | 1250.00 | 287.50 | 1537.50 | *VALID* | INV-2026-001.pdf | 2026-11-28 08:05:26 |
| 2026-11-10 | INV-2026-002 | Porto Data Security SA | 840.00 | 193.20 | 1033.20 | *VALID* | INV-2026-002.pdf | 2026-11-28 08:05:26 |
| 2026-11-14 | INV-2026-003 | Atlantic Office Supplies | 310.50 | 71.42 | 381.92 | *VALID* | INV-2026-003.pdf | 2026-11-28 08:05:26 |
| 2026-11-19 | INV-2026-004 | Iberia Fiber Telecom | 499.90 | 114.98 | 614.88 | *VALID* | INV-2026-004.pdf | 2026-11-28 08:05:26 |
| 2026-11-24 | INV-2026-005 | Douro Analytics Consulting | 2100.00 | 483.00 | 2583.00 | *VALID* | INV-2026-005.pdf | 2026-11-28 08:05:26 |

## Key Technical Features
- *Automated PDF Parsing:* Extracts raw text across multi-page PDF documents using pdfplumber and parses structured fields (Invoice Number, Date, Vendor, Subtotal, VAT, Total) via fault-tolerant Regex patterns.
- *Currency Normalization & Math Audit:* Strips thousand separators, casts monetary fields to real float types, and flags any arithmetic discrepancies (VALID vs. CHECK_TOTAL).
- *Executive-Ready Deliverables:* Exports styled Excel workbooks (openpyxl with auto-adjusted column widths, frozen headers, and corporate navy styling) alongside .parquet files and execution logs.

## Project Structure
text
pdf-invoices-data-extractor/
├── invoices/                       # Sample vendor PDF invoices directory
├── generate_sample_pdfs.py         # Utility script to generate sample test PDFs
├── extract.py                      # PDF text & Regex field extraction
├── transform.py                    # Currency cleaning & math validation
├── load.py                         # Styled Excel, Parquet & audit logging
├── main.py                         # End-to-end pipeline orchestrator
├── requirements.txt                # Project dependencies
└── README.md                       # Project documentation


## How to Run Locally
bash
pip install -r requirements.txt
python generate_sample_pdfs.py
python main.py