# VigilantEye: FirearmSense (Rebuilt Portfolio Version)

A rebuilt portfolio version of my final-year bachelor's project on weapon detection for surveillance use cases.

## Project summary
This project focuses on detecting weapons in images, videos, and webcam streams using deep learning. The original academic work explored CNN-based weapon detection and discussed object-detection pipelines, preprocessing, feature extraction, classification, and result evaluation. This rebuilt version turns that academic project into a practical, portfolio-ready implementation.

## Why I rebuilt it
I lost the original source code, but I still had:
- the final IEEE-style paper
- the full project report
- the architecture, workflow, and result descriptions

So I rebuilt the project as a clean GitHub-ready implementation.

## Features
- Image inference
- Video inference
- Webcam inference
- Output saving with bounding boxes
- Confidence threshold control
- Clean project structure for portfolio use

## Tech stack
- Python
- OpenCV
- Ultralytics YOLO
- NumPy

## Recommended model path
Place your trained model here:

```bash
models/best.pt
```

This repository is already wired to use that file by default.

## Project structure
```text
weapon-detection-ai/
├── README.md
├── requirements.txt
├── .gitignore
├── main.py
├── train_notes.md
├── src/
│   ├── detector.py
│   └── utils.py
├── models/
├── sample_images/
└── results/
```

## Installation
Create and activate a virtual environment, then install dependencies.

### Windows PowerShell
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

### 1) Run on an image
```bash
python main.py --source sample_images/test.jpg --mode image
```

### 2) Run on a video
```bash
python main.py --source sample_video.mp4 --mode video
```

### 3) Run on webcam
```bash
python main.py --mode webcam
```

### 4) Change confidence threshold
```bash
python main.py --source sample_images/test.jpg --mode image --conf 0.35
```

## Output
Processed outputs are saved inside:

```text
results/
```

## How to train your own model
A practical training guide is included in `train_notes.md`.

## Portfolio description you can use
**Built a deep-learning-based weapon detection system for surveillance scenarios. Rebuilt the project from academic documentation into a clean practical implementation using Python, OpenCV, and YOLO for image, video, and webcam inference.**

## Interview explanation
### Problem
Manual CCTV monitoring is slow, tiring, and error-prone.

### Solution
A deep-learning pipeline detects weapons automatically and highlights suspicious objects using bounding boxes.

### My contribution
- Reconstructed the project from academic material
- Organized the codebase for GitHub
- Built an inference pipeline for images, videos, and webcam
- Prepared the project for portfolio and interview presentation

## Future improvements
- Multi-weapon detection in one frame
- Alert system integration
- Email/SMS notification
- Live CCTV deployment
- Tracking with DeepSORT / ByteTrack
- Dashboard for incident logging

## Important note
This repo is a rebuilt implementation for portfolio use. Since the original code was lost, this version is designed to reflect the original project idea in a clean and demonstrable engineering format.
