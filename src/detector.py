from pathlib import Path
import cv2
from ultralytics import YOLO


class WeaponDetector:
    def __init__(self, weights_path: str, conf: float = 0.25) -> None:
        weights = Path(weights_path)
        if not weights.exists():
            raise FileNotFoundError(f"Model weights not found at: {weights}")

        self.model = YOLO(str(weights))
        self.conf = conf

    def run_on_image(self, image_path: str, save_dir: Path) -> None:
        image = Path(image_path)
        if not image.exists():
            raise FileNotFoundError(f"Image not found: {image}")

        self.model.predict(
            source=str(image),
            conf=self.conf,
            save=True,
            project=str(save_dir),
            name="image_run",
        )

        actual_output_dir = Path(self.model.predictor.save_dir)
        output_path = self._get_latest_output(actual_output_dir)

        print(f"Image processed successfully. Output saved at: {output_path}")
        self._show_result(output_path)

    def run_on_video(self, video_path: str, save_dir: Path) -> None:
        video = Path(video_path)
        if not video.exists():
            raise FileNotFoundError(f"Video not found: {video}")

        self.model.predict(
            source=str(video),
            conf=self.conf,
            save=True,
            project=str(save_dir),
            name="video_run",
        )

        actual_output_dir = Path(self.model.predictor.save_dir)
        output_path = self._get_latest_output(actual_output_dir)

        print(f"Video processed successfully. Output saved at: {output_path}")

    def run_on_webcam(self, save_dir: Path) -> None:
        print("Starting webcam. Press 'q' to quit.")
        self.model.predict(
            source=0,
            conf=self.conf,
            show=True,
            save=True,
            project=str(save_dir),
            name="webcam_run",
        )

    def _get_latest_output(self, directory: Path) -> Path:
        if not directory.exists():
            raise FileNotFoundError(f"Directory not found: {directory}")

        valid_extensions = {".jpg", ".jpeg", ".png", ".bmp", ".mp4", ".avi"}
        files = [f for f in directory.rglob("*") if f.is_file() and f.suffix.lower() in valid_extensions]

        if not files:
            raise FileNotFoundError(f"No output image/video files found in {directory}")

        return max(files, key=lambda x: x.stat().st_mtime)

    def _show_result(self, output_path: Path) -> None:
        image = cv2.imread(str(output_path))
        if image is None:
            print(f"Could not preview image, but saved at: {output_path}")
            return

        cv2.imshow("Detection Result", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()