# DESIGN.md — Stronghold Crusader Extreme Main Menu Clone (AI Handover)

## 1. Source Asset Inventory

| File | Size | Resolution | Role | Status |
|------|------|------------|------|--------|
| `Stronghold_Crusader_mV217wPWe2.jpg` | ~1.0 MB | 1920x1080 RGB | Main menu — **clearest reference** | Analyzed |
| `Stronghold_Crusader_Extreme_iZlCdVgDHZ.png` | ~1.0 MB | 1024x768 RGBA | Main menu (lower res) | Analyzed |
| `Stronghold_Crusader_3MOpMaarCD.jpg` | ~0.6 MB | 1920x1080 RGB | Network / multiplayer setup | Analyzed |
| `Stronghold_Crusader_Extreme_FybTd7dGZp.png` | ~1.1 MB | 1024x768 RGBA | Network / multiplayer setup | Analyzed |
| `main.png` | ~1.9 MB | 1920x1080 | Original main menu (darker, OCR-noisy) | Analyzed |
| `net.png` | ~1.9 MB | 1920x1080 | Original network screen | Analyzed |
| `win.png` | ~158 KB | 516x417 | Small connection dialog | Analyzed |
| `Stronghold_Crusader_Extreme_NIlWvXYVm4.mp4` | ~83 MB | 1092x830, 30fps, 66.6s | Video reference — **menus/setup only, no gameplay** | Analyzed |

**Video metadata (ffprobe):**
- Codec: H.264 Main profile, yuv420p
- Frame rate: 30 fps
- Duration: 66.633 s (1999 frames)
- Audio: AAC-LC, 48 kHz, stereo
- **Finding:** The video shows skirmish setup / game options screens only. No in-game castle-building, combat, or HUD was captured.

---

## 2. Main Menu — Measured Layout (`Stronghold_Crusader_mV217wPWe2.jpg`)

### 2.1 Canvas
- Resolution: **1920 x 1080**
- Theme: Dark earthy / medieval castle aesthetic

### 2.2 Left Sidebar
- Region: **(0, 0, 581, 1080)**
- Center color: #273C51 (dark blue-gray)
- Spans full height

### 2.3 Title Area (top center)
- Title text: "STRONGHOLD CRUSADER" (OCR fragments: STIS, AT, SADER, HD, BA, RE, der)
- Title spans approximately y: 260–360, x: 525–915
- Font: stylized serif/medieval (OCR cannot reliably read — artistic font, must be matched visually)
- **Note:** Title text not fully confirmed — OCR returned fragments only.

### 2.4 Main Menu Buttons (vertically stacked, center-left)

All four buttons confirmed via OCR on the clearest image:

| # | Label | Text Position (x, y, w, h) | Estimated Button Region | OCR Confidence |
|---|-------|---------------------------|------------------------|----------------|
| 1 | Historical Campaigns | (755, 440, 95x23) + "Campaigns" (856, 436, 134x49) | (~755, 436, ~240x~50) | 94–96 |
| 2 | Castle Builder | "Castle" (729, 510, 73x23) + "Builder" (808, 510, 89x23) | (~729, 500, ~170x~40) | 96 |
| 3 | Multiplayer | Confirmed via targeted crop OCR | (~700, 560, ~220x~50) | Confirmed |
| 4 | Custom Scenarios | "Custom" (734, 650, 90x43) + "Scenarios" (830, 640, 112x43) | (~734, 640, ~210x~50) | 96 |

**Button spacing:** ~50–70px vertical gap between buttons  
**Button alignment:** Left-aligned at x≈700–830, stacked vertically  
**Button text alignment:** Left-aligned within button bounds  
**Button style:** Sharp corners, no visible border radius

### 2.5 Bottom Bar (y ≈ 935–1080)

Detected UI regions (labels could not be OCR'd — too small):

| Region (x, y, w, h) | Center Color | Likely Role |
|---------------------|--------------|-------------|
| (609, 935, 148, 68) | #355169 | Bottom button |
| (1056, 935, 46, 20) | #10293D | Bottom button (small) |
| (567, 1041, 170, 39) | #314453 | Bottom bar center |
| (1033, 1043, 66, 24) | #0F2035 | Bottom bar right |

**⚠️ Needs human confirmation:** Bottom bar button labels not readable via OCR. Common conventions suggest Options/Credits/Quit/Load Game — verify against source image.

### 2.6 Logos
- "FIREFLY" at bottom-right: (1262, 810, 90x8), conf 94

---

## 3. Color Palette (k-means from clearest image)

| Hex | RGB | Usage |
|-----|-----|-------|
| #070402 | (2, 4, 7) | Near-black background |
| #2E1F13 | (46, 31, 19) | Dark panel |
| #513A26 | (81, 58, 38) | Mid-tone brown |
| #745C40 | (116, 92, 64) | Light tan-brown |
| #9D8463 | (157, 132, 99) | Highlight tan |
| #D6C6AB | (214, 198, 171) | Pale text/accent |

Button/sidebar center colors:
- #273C51 (left sidebar)
- #355169, #10293D (bottom bar buttons)
- #314453, #0F2035 (bottom bar)

---

## 4. Network / Multiplayer Setup Screens

### `Stronghold_Crusader_Extreme_FybTd7dGZp.png` (1024x768) — clearest network screen

**Verified OCR text (high confidence):**
- "Service Providers" at (372, 185, 118x33) conf 96 + "Providers" at (496, 185, 161x33) conf 96
- "Modem" at (310, 273, 32x13) conf 93
- "Play" at (528, 273, 33x16) conf 96
- "Your IP: 192.1" at (317, 420, ~70x13) conf 73–85
- "IP Port" at (317, 460, ~50x13) conf 84–90
- "Host" at (358, 528, 67x20) conf 79
- "Cancel" at (609, 529, 67x19) conf 95

### `Stronghold_Crusader_3MOpMaarCD.jpg` (1920x1080)

**Verified OCR text:**
- "Service Providers" at (820, 341, 118x33) conf 96
- "Host's IP" at (765, 509, ~95x20) conf 85
- "IP Port" at (765, 616)
- "Cancel" at bottom right

---

## 5. Original `main.png` Analysis (1920x1080, darker version)

**Confirmed buttons (two-pass OCR):**
- "Campaigns" at (820, 420, 200x70) conf ~96
- "Builder" at (780, 490, 140x60) conf ~96
- "Multiplayer" at (700, 560, 220x70) conf ~96
- "Custom Scenarios" at (700, 630, 260x50) conf ~96

**Left sidebar:** (0, 0, 582, 1080), center color #213042  
**Bottom bar regions:** (646, 934, 91x29), (1056, 935, 46x20), (607, 936, 42x60), (253, 1021, 259x50), (572, 1042, 170x38), (1033, 1044, 66x23)

**Color palette:** #050301, #281C11, #4E3824, #745B3E, #9F835F, #D4C4A5

---

## 6. Element Inventory for AI Handover

### Must recreate (confirmed):
- [ ] Background artwork (dark earthy, castle-themed, 1920x1080)
- [ ] Title logo: "STRONGHOLD CRUSADER" (stylized font, top center y:260–360)
- [ ] Button: "Historical Campaigns" at (~755, 436, ~240x~50)
- [ ] Button: "Castle Builder" at (~729, 500, ~170x~40)
- [ ] Button: "Multiplayer" at (~700, 560, ~220x~50)
- [ ] Button: "Custom Scenarios" at (~734, 640, ~210x~50)
- [ ] Left sidebar panel (0, 0, 581, 1080)
- [ ] Bottom bar with 4 regions (y: 935–1080)
- [ ] "FIREFLY" logo at bottom-right (1262, 810, 90x8)
- [ ] Network screen: "Service Providers", "Modem", "Play", IP/Port fields, "Host", "Cancel"

### Needs visual confirmation (OCR failed):
- [ ] Bottom bar button labels (4 regions at y:935–1080)
- [ ] Exact font name/size for title and buttons
- [ ] Button hover/pressed state colors (static image cannot show these)
- [ ] Multiplayer button exact bounding box (text confirmed, coordinates estimated)

---

## 7. Implementation Notes

- Text color: light/cream (#D6C6AB range) on dark background
- Buttons: rectangular, sharp corners, no border radius
- Title: decorative medieval-style font, not body font
- Layout: left-heavy — sidebar on left, buttons stacked center-left, bottom bar spans width
- Button text: left-aligned within each button
- Hover/pressed states: implement as darkened/lightened variants of base colors (not derivable from static image)
- **Do not mix resolutions:** Menus are 1920x1080; video setup screens are 1092x830. Record each screen's native resolution separately.

---

## 8. Data Files

Per-image analysis JSONs live in:
- `C:\Users\ph\Desktop\DESIGN\analysis\new\Stronghold_Crusader_mV217wPWe2.jpg.json` — clearest main menu
- `C:\Users\ph\Desktop\DESIGN\analysis\new\Stronghold_Crusader_Extreme_iZlCdVgDHZ.png.json` — lower-res main menu
- `C:\Users\ph\Desktop\DESIGN\analysis\new\Stronghold_Crusader_3MOpMaarCD.jpg.json` — network screen 1920x1080
- `C:\Users\ph\Desktop\DESIGN\analysis\new\Stronghold_Crusader_Extreme_FybTd7dGZp.png.json` — network screen 1024x768
- `C:\Users\ph\Desktop\DESIGN\analysis\main.json` — original main.png first-pass
- `C:\Users\ph\Desktop\DESIGN\analysis\main_ocr2\` — second-pass cropped OCR on original main.png

Supporting scripts:
- `C:\Users\ph\Desktop\DESIGN\analyze_ui.py` — first-pass OCR + OpenCV UI detection + k-means colors
- `C:\Users\ph\Desktop\DESIGN\ocr2_main.py` — second-pass targeted OCR on crops
- `C:\Users\ph\Desktop\DESIGN\ocr_bottom.py` — bottom bar targeted OCR

---

## 9. Open Items for Human Review

1. **Bottom bar button labels:** Open `Stronghold_Crusader_mV217wPWe2.jpg` and read the 4 bottom button texts at y:935–1080.
2. **Font identification:** Title uses a stylized medieval font — identify or approximate visually.
3. **Button states:** Define hover/pressed colors (not derivable from static image).
4. **Multiplayer exact coords:** Text confirmed; precise bounding box needs visual confirmation.
5. **Copyright:** Stronghold Crusader Extreme is commercial IP (Firefly Studios). Replace art/audio with originals for any public release.

---

## 10. Verification Checklist (AI must confirm before build)

- [ ] All OCR text from main menu matches clone UI exactly
- [ ] Button positions match measured coordinates within ±5px
- [ ] Color palette matches dominant colors from k-means analysis
- [ ] Network screen text matches (Service Providers, Modem, Play, Host, Cancel)
- [ ] 1920x1080 resolution for menus; 1092x830 for video setup screens handled separately
- [ ] All "needs visual confirmation" items reviewed by human
