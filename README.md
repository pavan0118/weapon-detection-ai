# Weapon Detection AI

A project based on my bachelor final year project, **VigilantEye: FirearmSense**, focused on applying computer vision and deep learning for surveillance-based weapon detection.

---

## Overview

This project demonstrates a working object detection pipeline using:

* Python
* Ultralytics YOLO (Deep Learning)
* OpenCV

The system can process:

* Images
* Videos
* Webcam feed

and automatically detect objects and save the output.

---

## Motivation

This project is based on my bachelor final year work on weapon detection for surveillance systems.

Since the original implementation was lost, I rebuilt the project to:

* demonstrate the full pipeline
* show practical implementation skills
* create a portfolio-ready AI project

---

## Features

* Load YOLO model weights
* Run detection on images
* Run detection on videos
* Run detection on webcam
* Automatically save detection results
* Clean modular project structure

---

## Project Structure

```
weapon-detection-ai/
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── train_notes.md
├── models/
├── sample_images/
├── src/
│   ├── detector.py
│   └── utils.py
├── assets/
```

---

## Installation

Create virtual environment:

```
python -m venv venv
```

Activate environment:

```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Usage

### Run on Image

```
python main.py --source sample_images/test.jpg
```

---

### Run on Webcam

```
python main.py --source 0
```

---

### Run on Video

```
python main.py --source sample_video.mp4
```

---

## Demo

Example outputs are stored in the `assets/` folder.

---

## Current Status

* Detection pipeline successfully implemented
* Model inference working correctly
* Output images saved automatically
* Ready for custom weapon model integration

---

## Limitations

* Current model is a general YOLO model
* Not trained specifically for weapons yet

---

## Future Improvements

* Train model on weapon-specific dataset
* Improve detection accuracy for guns and knives
* Add bounding box labels for weapon classes
* Integrate real-time CCTV surveillance system

---

## Tech Stack

* Python
* Ultralytics YOLO
* OpenCV

---

## Author

**Pavan Kumar Reddy**

---

## Note

This project is a reconstructed version of my bachelor final year project to demonstrate implementation and practical understanding of computer vision systems.
