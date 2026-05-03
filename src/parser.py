import re

class InvoiceParser:
    def __init__(self, raw_text):
        self.text = raw_text

    def get_invoice_number(self):
        pattern = r"(?:Invoice|Inv|Bill|Number|ID|#)[:.\s]*([A-Z0-9\-_/]+)"
        match = re.search(pattern, self.text, re.IGNORECASE)
        return match.group(1).strip() if match else "N/A"

    def get_total_amount(self):
        pattern = r"(?:Total|Amount|Due|Balance|Payable)[:\s]*[^\d]*([\d,]+\.\d{2})"
        match = re.search(pattern, self.text, re.IGNORECASE)
        return match.group(1).replace(',', '').strip() if match else "0.00"

    def get_date(self):
        # Fixed: hyphen moved to end of group [./\s-] to avoid range error
        pattern = r"(\d{1,2}[./\s-]\d{1,2}[./\s-]\d{2,4})"
        match = re.search(pattern, self.text)
        return match.group(1).strip() if match else "N/A"

    def to_dict(self):
        return {
            "invoice_no": self.get_invoice_number(),
            "total_amount": self.get_total_amount(),
            "date": self.get_date()
        }