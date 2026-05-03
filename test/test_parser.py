import pytest
from src.parser import InvoiceParser

def test_invoice_extraction():
    sample_text = "Invoice Number: INV-2026-99 | Total Amount: $450.00 | Date: 05/05/2026"
    parser = InvoiceParser(sample_text)
    data = parser.to_dict()
    
    assert data['invoice_no'] == "INV-2026-99"
    assert data['total_amount'] == "450.00"
    assert data['date'] == "05/05/2026"