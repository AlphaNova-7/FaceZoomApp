# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the App

```bash
pip install flask
python app.py
# Open http://127.0.0.1:5000 in Chrome or Edge
```

## Architecture

This is a single-page web app where Flask is a thin static server — it has one route (`GET /`) that serves `templates/index.html`. All logic lives in the browser.

**`app.py`** — Flask server, nothing more. Do not add CV logic here.

**`templates/index.html`** — The entire application: HTML, CSS, and JS in one file. MediaPipe Hands and FaceDetection are loaded from jsDelivr CDN (no npm/build step). The hidden `<video>` element feeds frames into MediaPipe; the visible `<canvas>` element is what the user sees and what gets CSS-scaled.

### JS data flow (per frame)

```
Camera.onFrame()
  → hands.send(video)       → onHandsResults()  → updates state.targetZoom / state.zoomDirection
  → faceDetection.send(video) → onFaceResults() → updates state.faceOriginX/Y
requestAnimationFrame loop
  → lerps state.currentZoom toward state.targetZoom
  → sets canvas.style.transform + canvas.style.transformOrigin
```

### Key constants (all in `index.html` JS)

| Constant | Value | Purpose |
|---|---|---|
| `PINCH_CLOSE_THRESHOLD` | `0.06` | Normalised landmark distance → pinch-in |
| `PINCH_OPEN_THRESHOLD` | `0.12` | Normalised landmark distance → spread-out |
| `MIN_HOLD_FRAMES` | `3` | Debounce: frames gesture must hold before committing |
| `ZOOM_STEP` | `0.05` | Zoom delta accumulated per frame while gesture held |
| `ZOOM_MIN / ZOOM_MAX` | `1.0 / 3.0` | Zoom clamp range |
| `ZOOM_LERP` | `0.10` | Interpolation factor for zoom smoothing |
| `ORIGIN_LERP` | `0.15` | Interpolation factor for face-origin smoothing |
| `ZOOM_DECAY` | `0.02` | Rate zoom drifts back to 1× when no hand detected |

### MediaPipe landmark indices used
- Landmark **4** — thumb tip
- Landmark **8** — index finger tip
- Distance between them (normalised coords) drives the pinch gesture.

### Canvas mirroring
The canvas is drawn with a horizontal flip (`ctx.scale(-1, 1)`) for a natural selfie view. Face bounding box X is therefore mirrored: `originX = (1 - box.xCenter) * 100`.
