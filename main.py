from extract import extract_invoices_from_pdfs
from transform import transform_invoice_data
from load import log_progress, load_to_excel, load_to_parquet


def run_pipeline():
    # 1. Project configurations
    invoices_folder = "invoices"
    excel_output = "extracted_invoices_report.xlsx"
    parquet_output = "extracted_invoices_report.parquet"

    log_progress("PDF Invoices Data Extractor pipeline started.")

    # 2. Extract
    raw_df = extract_invoices_from_pdfs(folder_path=invoices_folder)
    log_progress(f"Extraction complete: {len(raw_df)} PDF invoices parsed.")

    # 3. Transform
    clean_df = transform_invoice_data(raw_df)
    log_progress("Transformation & mathematical total validation complete.")

    # 4. Load
    load_to_excel(clean_df, excel_output)
    load_to_parquet(clean_df, parquet_output)
    log_progress("Consolidated invoice report saved to Excel and Parquet.")

    # 5. Executive summary in Terminal
    print("\n--- Consolidated PDF Invoices Report ---")
    print(clean_df)
    print(f"\nTotal Billed Amount (EUR): {clean_df['Total_EUR'].sum():,.2f}")


if __name__ == "__main__":
    run_pipeline()