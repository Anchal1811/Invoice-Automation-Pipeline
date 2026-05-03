import os
from ocr_engine import extract_text
from parser import InvoiceParser
from database import init_db, save_to_db

def process_pipeline(file_path):
    print(f"--- Processing: {file_path} ---")
    
    # 1. OCR
    raw_text = extract_text(file_path)
    
    # 2. Parsing
    parser = InvoiceParser(raw_text)
    structured_data = parser.to_dict()
    structured_data['filename'] = os.path.basename(file_path)
    
    # 3. Database
    save_to_db(structured_data)
    
    print("Extracted Data:", structured_data)

if __name__ == "__main__":
    init_db()
    sample_path = os.path.join("data", "input", "test.png")
    
    if os.path.exists(sample_path):
        process_pipeline(sample_path)
    else:
        print(f"Please place an invoice image at: {sample_path}")