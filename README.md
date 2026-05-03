# 📑 Invoice Automation Pipeline

A robust, end-to-end data engineering pipeline designed to automate the extraction of key financial data from invoice images. This project demonstrates the transition from unstructured image data to structured database insights using OCR and Intelligent Parsing.

## 🚀 Project Overview
In manual data entry, processing hundreds of invoices is time-consuming and prone to human error. This pipeline solves that by:
1. **Capturing** raw invoice images (PNG/JPG).
2. **Preprocessing** images using OpenCV for higher OCR accuracy.
3. **Extracting** text using Tesseract OCR.
4. **Parsing** critical fields (Invoice No, Date, Total Amount) using optimized Regular Expressions (RegEx).
5. **Storing** results in a structured SQLite database for further analysis.

## 🛠️ Technical Stack
- **Language:** Python 3.10+
- **Computer Vision:** OpenCV (Image thresholding & denoising)
- **OCR Engine:** Tesseract OCR
- **Data Parsing:** Regular Expressions (Regex)
- **Database:** SQLite (Relational storage)
- **Testing:** Pytest (Unit testing for parser logic)

## 📂 Project Structure
```text
invoice-automation-pipeline/
├── src/
│   ├── main.py            # Main execution pipeline
│   ├── ocr_engine.py      # Image processing & OCR logic
│   ├── parser.py          # Data extraction via RegEx
│   └── database.py        # SQL database management
├── data/
│   └── input/             # Sample invoice images
├── test/
│   └── test_parser.py     # Unit tests for parsing accuracy
├── .env                   # Environment configurations
├── .gitignore             # Security: hides .env & .db files
└── requirements.txt       # Project dependencies
