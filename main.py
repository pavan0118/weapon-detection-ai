import argparse
from pathlib import Path

from src.detector import WeaponDetector
from src.utils import ensure_dir


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Weapon detection inference runner")

    parser.add_argument(
        "--weights",
        type=str,
        default="models/best.pt",
        help="Path to trained YOLO weights",
    )

    parser.add_argument(
        "--source",
        type=str,
        default="0",
        help="Image path, video path, or webcam index",
    )

    parser.add_argument(
        "--conf",
        type=float,
        default=0.25,
        help="Confidence threshold",
    )

    parser.add_argument(
        "--save-dir",
        type=str,
        default="results",
        help="Directory to save outputs",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_args()

    
    save_dir = Path(args.save_dir)
    ensure_dir(save_dir)

    detector = WeaponDetector(weights_path=args.weights, conf=args.conf)

    source_path = Path(args.source)

    if args.source == "0":
        detector.run_on_webcam(save_dir)

    elif source_path.suffix.lower() in [".jpg", ".jpeg", ".png", ".bmp"]:
        detector.run_on_image(args.source, save_dir)

    elif source_path.suffix.lower() in [".mp4", ".avi", ".mov", ".mkv"]:
        detector.run_on_video(args.source, save_dir)

    else:
        raise ValueError(f"Unsupported source: {args.source}")


if __name__ == "__main__":
    main()