#!/usr/bin/env python3
"""
Automated UI analysis for Stronghold Crusader Extreme clone DESIGN.md.
OCR text extraction + OpenCV UI element detection + color sampling.
"""
import cv2
import numpy as np
from PIL import Image
import pytesseract
import json
import os
import glob

TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD

BASE = r"C:\Users\ph\Desktop\DESIGN"
OUT = os.path.join(BASE, "analysis")
os.makedirs(OUT, exist_ok=True)

def ocr_image(path):
    """Run Tesseract OCR, return text and word-level bounding boxes."""
    img = cv2.imread(path)
    if img is None:
        return {"error": f"cannot read {path}"}
    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT, config="--psm 11")
    words = []
    n = len(data["text"])
    for i in range(n):
        t = data["text"][i].strip()
        if t:
            words.append({
                "text": t,
                "conf": int(data["conf"][i]),
                "x": int(data["left"][i]),
                "y": int(data["top"][i]),
                "w": int(data["width"][i]),
                "h": int(data["height"][i]),
            })
    full = pytesseract.image_to_string(img, config="--psm 11")
    return {"words": words, "full_text": full.strip()}

def detect_ui_elements(path):
    """Detect rectangular UI regions (buttons, panels) via contour analysis."""
    img = cv2.imread(path)
    if img is None:
        return {"error": f"cannot read {path}"}
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Threshold to find non-background regions
    _, thresh = cv2.threshold(gray, 30, 255, cv2.THRESH_BINARY_INV)
    # Dilate to merge nearby edges into UI blocks
    kernel = np.ones((5, 5), np.uint8)
    dilated = cv2.dilate(thresh, kernel, iterations=2)
    contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    h, w = img.shape[:2]
    elements = []
    for c in contours:
        x, y, cw, ch = cv2.boundingRect(c)
        area = cw * ch
        # Filter: must be a reasonable UI-sized rect, not full image
        if area < 800 or area > (w * h * 0.6):
            continue
        if cw < 15 or ch < 15:
            continue
        # Sample dominant color inside this rect (center region)
        cx, cy = x + cw // 2, y + ch // 2
        px = img[cy, cx].tolist()  # BGR
        elements.append({
            "x": int(x), "y": int(y), "w": int(cw), "h": int(ch),
            "area": int(area),
            "center_px_bgr": [int(v) for v in px],
        })
    # Sort by y then x
    elements.sort(key=lambda e: (e["y"], e["x"]))
    return {"size": [w, h], "elements": elements}

def dominant_colors(path, k=6):
    """Return top k dominant colors via k-means."""
    img = cv2.imread(path)
    if img is None:
        return []
    z = img.reshape((-1, 3)).astype(np.float32)
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0)
    _, labels, centers = cv2.kmeans(z, k, None, criteria, 5, cv2.KMEANS_PP_CENTERS)
    counts = np.bincount(labels.flatten())
    order = np.argsort(-counts)
    colors = []
    for i in order:
        c = centers[i].tolist()
        colors.append({"bgr": [int(v) for v in c], "hex": "#{:02X}{:02X}{:02X}".format(int(c[2]), int(c[1]), int(c[0])), "count": int(counts[i])})
    return colors

def analyze(path):
    print(f"[ANALYZE] {path}")
    result = {"path": path, "name": os.path.basename(path)}
    result["ocr"] = ocr_image(path)
    result["ui"] = detect_ui_elements(path)
    result["colors"] = dominant_colors(path)
    out_path = os.path.join(OUT, os.path.splitext(os.path.basename(path))[0] + ".json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"  OCR words: {len(result['ocr'].get('words', []))}, UI elements: {len(result['ui'].get('elements', []))}, colors: {len(result['colors'])}")
    print(f"  saved -> {out_path}")
    return result

if __name__ == "__main__":
    targets = [
        os.path.join(BASE, "main.png"),
        os.path.join(BASE, "net.png"),
        os.path.join(BASE, "win.png"),
    ] + sorted(glob.glob(os.path.join(BASE, "frames", "*.png")))
    for t in targets:
        analyze(t)
    print("\nDone. JSON outputs in", OUT)
