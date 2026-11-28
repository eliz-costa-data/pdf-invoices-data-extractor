import os
from reportlab.pdfgen import canvas


def create_sample_invoices(folder_path: str = "invoices") -> None:
    """Generates 5 realistic vendor invoice PDFs for portfolio testing."""
    os.makedirs(folder_path, exist_ok=True)

    invoices_data = [
        ("INV-2026-001", "2026-11-05", "Lusitania Cloud Services Lda", "1,250.00", "287.50", "1,537.50"),
        ("INV-2026-002", "2026-11-10", "Porto Data Security SA", "840.00", "193.20", "1,033.20"),
        ("INV-2026-003", "2026-11-14", "Atlantic Office Supplies", "310.50", "71.42", "381.92"),
        ("INV-2026-004", "2026-11-19", "Iberia Fiber Telecom", "499.90", "114.98", "614.88"),
        ("INV-2026-005", "2026-11-24", "Douro Analytics Consulting", "2,100.00", "483.00", "2,583.00"),
    ]

    for inv_num, inv_date, vendor, subtotal, tax, total in invoices_data:
        file_path = os.path.join(folder_path, f"{inv_num}.pdf")
        c = canvas.Canvas(file_path)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, 780, "COMMERCIAL INVOICE")

        c.setFont("Helvetica", 12)
        c.drawString(50, 740, f"Invoice Number: {inv_num}")
        c.drawString(50, 720, f"Invoice Date: {inv_date}")
        c.drawString(50, 700, f"Vendor Name: {vendor}")

        c.drawString(50, 650, f"Subtotal (EUR): {subtotal}")
        c.drawString(50, 630, f"VAT 23% (EUR): {tax}")
        c.drawString(50, 610, f"Total Amount (EUR): {total}")
        c.save()

    print(f"DEBUG: 5 faturas PDF criadas com sucesso na pasta '{folder_path}/'!")


if __name__ == "__main__":
    create_sample_invoices()