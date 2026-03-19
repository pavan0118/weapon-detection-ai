# Training Notes for Rebuilding the Project

## Goal
Train a custom YOLO model that detects:
- gun
- knife
- no-weapon (optional as background concept, not usually as a detection class)

## Recommended workflow
1. Collect dataset
2. Annotate images with bounding boxes
3. Export in YOLO format
4. Train with Ultralytics YOLO
5. Copy best weights to `models/best.pt`
6. Run inference with `main.py`

## Dataset sources
- Roboflow
- Kaggle weapon datasets
- Open Images subsets
- Your own collected images

## Annotation tools
- Roboflow
- LabelImg
- CVAT

## Suggested classes
For object detection, start with:
- gun
- knife
- rifle

## Example training command
```bash
yolo detect train data=data.yaml model=yolov8n.pt epochs=50 imgsz=640 batch=16
```

## After training
Copy the best weights file:

```bash
runs/detect/train/weights/best.pt
```

to:

```bash
models/best.pt
```

## Example `data.yaml`
```yaml
path: dataset
train: images/train
val: images/val
names:
  0: gun
  1: knife
  2: rifle
```

## Portfolio advice
Do not claim unrealistic accuracy unless you have measured it. Be honest and show:
- sample outputs
- dataset size
- classes used
- known limitations
