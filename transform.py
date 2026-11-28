import pandas as pd
from datetime import datetime


def transform_invoice_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans extracted PDF invoice records: applies universal text hygiene,
    converts currency strings with commas into real numeric floats, validates
    subtotal + tax math, and adds an audit timestamp.
    """
    if df.empty:
        return df

    df = df.copy()

    # 1. Universal text hygiene: fill missing text with "UNKNOWN" BEFORE string conversion
    text_cols = df.select_dtypes(include="object").columns
    df[text_cols] = df[text_cols].fillna("UNKNOWN")

    # 2. Universal whitespace cleaner across all text columns
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip()

    # 3. Clean currency strings (remove thousand commas like "1,250.00") and convert to float
    numeric_cols = ["Subtotal_EUR", "Tax_EUR", "Total_EUR"]
    for col in numeric_cols:
        df[col] = (
            df[col]
            .str.replace(",", "", regex=False)
            .astype(float)
            .round(2)
        )

    # 4. Data quality validation: verify if Subtotal_EUR + Tax_EUR matches Total_EUR
    df["Math_Check"] = df.apply(
        lambda row: "VALID" if abs((row["Subtotal_EUR"] + row["Tax_EUR"]) - row["Total_EUR"]) < 0.02 else "CHECK_TOTAL",
        axis=1
    )

    # 5. Standardize Invoice_Number to uppercase and add audit timestamp
    df["Invoice_Number"] = df["Invoice_Number"].str.upper()
    df["Extracted_At"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 6. Deduplicate by Invoice_Number, sort chronologically by Invoice_Date, and order columns
    df = df.drop_duplicates(subset=["Invoice_Number"])
    df = df.sort_values(by="Invoice_Date", ascending=True)

    df = df[[
        "Invoice_Date",
        "Invoice_Number",
        "Vendor_Name",
        "Subtotal_EUR",
        "Tax_EUR",
        "Total_EUR",
        "Math_Check",
        "Source_File",
        "Extracted_At"
    ]]

    return df