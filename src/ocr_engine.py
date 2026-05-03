import cv2
import pytesseract
import numpy as np
import os

# Ensure this path matches your Tesseract installation
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def preprocess_image(image_path):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(f"Could not open or find the image: {image_path}")
    
    # Binarization to improve contrast
    img = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]
    
    # Simple denoising
    kernel = np.ones((1, 1), np.uint8)
    img = cv2.dilate(img, kernel, iterations=1)
    img = cv2.erode(img, kernel, iterations=1)
    return img

def extract_text(image_path):
    processed_img = preprocess_image(image_path)
    # Using PSM 6 for sparse/uniform text blocks
    options = "--psm 6 --oem 3"
    return pytesseract.image_to_string(processed_img, config=options)