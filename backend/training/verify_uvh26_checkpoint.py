import hashlib
import json
import os
import shutil
from pathlib import Path

from huggingface_hub import hf_hub_download
from ultralytics import YOLO


MODEL_REPO = "iisc-aim/UVH-26"
MODEL_REVISION = "a750767"
MODEL_FILENAME = "weights/YOLOv11-S/UVH-26-MV-YOLOv11-S.pt"
CLASS_FILENAME = "uvh_classes.txt"
EXPECTED_SHA256 = "12dbeb8f6fa207d19446fa652fc4313359fbec267027c8c01641004dcf1d0150"
OUTPUT_DIR = Path(os.environ.get("UVH26_OUTPUT_DIR", "/kaggle/working/nexsafe_uvh26"))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as checkpoint_file:
        for chunk in iter(lambda: checkpoint_file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    checkpoint_cache = Path(
        hf_hub_download(
            repo_id=MODEL_REPO,
            filename=MODEL_FILENAME,
            revision=MODEL_REVISION,
        )
    )
    actual_sha256 = sha256_file(checkpoint_cache)
    if actual_sha256 != EXPECTED_SHA256:
        raise RuntimeError(f"Checkpoint SHA-256 mismatch: {actual_sha256}")

    classes_path = Path(
        hf_hub_download(
            repo_id=MODEL_REPO,
            filename=CLASS_FILENAME,
            revision=MODEL_REVISION,
        )
    )
    expected_names = [
        line.strip()
        for line in classes_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    model = YOLO(str(checkpoint_cache))
    model_names = model.names
    if isinstance(model_names, dict):
        model_names = [model_names[index] for index in sorted(model_names)]
    model_names = [str(name) for name in model_names]
    if len(expected_names) != 14 or model_names != expected_names:
        raise RuntimeError(
            f"Class-map mismatch: expected {expected_names}, model has {model_names}"
        )
    if model.task != "detect":
        raise RuntimeError(f"Expected object detection, found task {model.task!r}")

    checkpoint_path = OUTPUT_DIR / MODEL_FILENAME
    checkpoint_path.parent.mkdir(parents=True, exist_ok=True)
    if checkpoint_path.exists():
        if sha256_file(checkpoint_path) != EXPECTED_SHA256:
            raise RuntimeError(f"Refusing to overwrite mismatched file: {checkpoint_path}")
    else:
        shutil.copy2(checkpoint_cache, checkpoint_path)

    result = {
        "repository": MODEL_REPO,
        "revision": MODEL_REVISION,
        "source_filename": MODEL_FILENAME,
        "checkpoint_path": str(checkpoint_path),
        "checkpoint_sha256": actual_sha256,
        "checkpoint_integrity": "PASS",
        "model_load": "PASS",
        "task": model.task,
        "class_count": len(model_names),
        "class_names": model_names,
        "inference": "NOT_TESTED",
    }
    result_path = OUTPUT_DIR / "checkpoint_verification.json"
    result_text = json.dumps(result, indent=2) + "\n"
    if result_path.exists():
        if result_path.read_text(encoding="utf-8") != result_text:
            raise RuntimeError(f"Refusing to overwrite existing report: {result_path}")
    else:
        result_path.write_text(result_text, encoding="utf-8")
    print(result_text, end="")


if __name__ == "__main__":
    main()
