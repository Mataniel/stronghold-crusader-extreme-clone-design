#!/usr/bin/env python3
"""
Second-pass OCR cleanup for main.png main menu.
Crops detected button/title regions, upscales, preprocesses, re-OCRs with multiple PSM modes.
"""
import cv2
import numpy as np
import pytesseract
import json
import os

TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD

BASE = r"C:\Users\ph\Desktop\DESIGN"
IMG = os.path.join(BASE, "main.png")
OUT = os.path.join(BASE, "analysis", "main_ocr2")
os.makedirs(OUT, exist_ok=True)

img = cv2.imread(IMG)
if img is None:
    raise SystemExit("Cannot read main.png")
h, w = img.shape[:2]
print(f"Image size: {w}x{h}")

# Regions of interest from first-pass analysis (x, y, w, h, label)
regions = {
    "title_top_left":   (490, 0, 300, 60),
    "title_center":     (561, 0, 300, 60),
    "title_right":      (867, 0, 350, 60),
    "button_campaigns": (820, 420, 200, 70),
    "button_builder":   (780, 490, 140, 60),
    "button_multiplayer":(700, 560, 220, 70),
    "button_custom":    (700, 630, 260, 50),
    "bottom_left":      (240, 1010, 300, 70),
    "bottom_center":    (550, 1030, 200, 60),
    "bottom_right":     (1020, 1030, 120, 50),
    "logo_area":        (480, 240, 500, 120),
}

def preprocess(crop):
    """Upscale and threshold for better OCR."""
    scale = 4
    up = cv2.resize(crop, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    gray = cv2.cvtColor(up, cv2.COLOR_BGR2GRAY)
    # CLAHE for contrast
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    cl = clahe.apply(gray)
    # Otsu threshold
    _, th = cv2.threshold(cl, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return {"gray": gray, "clahe": cl, "thresh": th}

def ocr_variants(img_cv, name):
    """Run OCR with multiple PSM modes and configs."""
    results = {}
    configs = {
        "psm6":  "--psm 6",
        "psm7":  "--psm 7",
        "psm11": "--psm 11",
        "psm13": "--psm 13",
        "digits": "--psm 7 -c tessedit_char_whitelist=0123456789.",
    }
    for cname, cfg in configs.items():
        try:
            data = pytesseract.image_to_data(img_cv, output_type=pytesseract.Output.DICT, config=cfg)
            words = []
            for i in range(len(data["text"])):
                t = data["text"][i].strip()
                if t and int(data["conf"][i]) > 0:
                    words.append({
                        "text": t,
                        "conf": int(data["conf"][i]),
                        "x": int(data["left"][i]),
                        "y": int(data["top"][i]),
                        "w": int(data["width"][i]),
                        "h": int(data["height"][i]),
                    })
            full = pytesseract.image_to_string(img_cv, config=cfg).strip()
            results[cname] = {"words": words, "full_text": full}
        except Exception as e:
            results[cname] = {"error": str(e)}
    return results

all_results = {}

for label, (x, y, rw, rh) in regions.items():
    # Clamp to image bounds
    x = max(0, min(x, w - 1))
    y = max(0, min(y, h - 1))
    rw = min(rw, w - x)
    rh = min(rh, h - y)
    crop = img[y:y+rh, x:x+rw]
    if crop.size == 0:
        continue

    print(f"\n=== {label} ({x},{y},{rw}x{rh}) ===")
    variants = preprocess(crop)
    label_results = {"region": [x, y, rw, rh], "variants": {}}

    for pname, pimg in variants.items():
        # Save preprocessed image for inspection
        cv2.imwrite(os.path.join(OUT, f"{label}_{pname}.png"), pimg)
        res = ocr_variants(pimg, label)
        label_results["variants"][pname] = res
        # Print best full text
        best = ""
        best_conf = 0
        for cname, cres in res.items():
            if "full_text" in cres and cres["full_text"]:
                if len(cres["full_text"]) > len(best):
                    best = cres["full_text"]
        if best:
            print(f"  [{pname}] {best}")

    all_results[label] = label_results

# Save full JSON
out_path = os.path.join(OUT, "main_ocr2.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(all_results, f, indent=2, ensure_ascii=False)
print(f"\nSaved full results to {out_path}")
print(f"Preprocessed crops saved to {OUT}/")
