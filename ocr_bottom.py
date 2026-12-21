#!/usr/bin/env python3
"""Targeted OCR on bottom bar buttons of main.png"""
import cv2
import pytesseract
import json

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

img = cv2.imread(r"C:\Users\ph\Desktop\DESIGN\main.png")

# Bottom button regions from first-pass analysis
bottom_regions = {
    "bottom_btn_1": (646, 934, 91, 29),      # center-bottom
    "bottom_btn_2": (1056, 935, 46, 20),     # right-bottom small
    "bottom_btn_3": (607, 936, 42, 60),      # center-bottom tall
    "bottom_bar_left": (253, 1021, 259, 50), # large left bottom
    "bottom_bar_center": (572, 1042, 170, 38),
    "bottom_bar_right": (1033, 1044, 66, 23),
}

for label, (x, y, w, h) in bottom_regions.items():
    crop = img[y:y+h, x:x+w]
    if crop.size == 0:
        print(f"{label}: empty crop")
        continue
    scale = 5
    up = cv2.resize(crop, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    gray = cv2.cvtColor(up, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    cl = clahe.apply(gray)
    _, th = cv2.threshold(cl, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    print(f"\n=== {label} region=({x},{y},{w}x{h}) ===")
    for pname, pimg in [("gray", gray), ("clahe", cl), ("thresh", th)]:
        for psm in ["6", "7", "11", "13"]:
            try:
                txt = pytesseract.image_to_string(pimg, config=f"--psm {psm}").strip()
                if txt:
                    print(f"  [{pname}/psm{psm}] {txt}")
            except:
                pass
