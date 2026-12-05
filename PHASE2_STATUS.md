# UVH-26 Phase 2 Checkpoint Status

Checked: 2026-12-06 (local project, cached dataset paths, and shared Kaggle notebook page).

## Result

- **CHECKPOINT: FOUND remotely; NOT AVAILABLE locally or in the visible Kaggle workspace.**
- **DIRECT DOWNLOAD: NOT EXECUTED.** The existing notebook requests the single pinned Hugging Face checkpoint file; the Kaggle page had no running kernel, so download and load remain unverified. No attached Kaggle input reference was visible.
- **VALIDATION: NOT RUN** — no checkpoint was available to load, and the shared Kaggle page remained an empty editor (“No sections detected”).
- **IMAGES EVALUATED: 0.** No accuracy, mAP, precision/recall, or confusion matrix was produced.
- **BLOCKER:** A local cache contains 5,472 PNGs under `D:\NexSafeAI\datasets\uvh26\UVH-26-Train\data`; these are training images, not validation data. The expected local `UVH-26-Val` directory is absent. The remote Kaggle session showed no usable kernel or output.
- **EXACT NEXT ACTION:** In the existing Kaggle notebook, start a fresh session with Internet enabled and a T4 GPU. Run only code-cell indexes **1, 3, 4, 6, and 8** (zero-based) to verify setup, fetch/hash-check the official checkpoint in Kaggle, load/check the 14 classes, and run the 20-image smoke test. Alternatively, upload and run [`backend/training/verify_uvh26_checkpoint.py`](backend/training/verify_uvh26_checkpoint.py); it fetches only the pinned checkpoint and class map, verifies SHA-256 and model classes, and writes a JSON verification manifest. Then run official evaluation only if validation data can be evaluated within Kaggle storage. Do not train.

## Evidence

- Project notebook: [`backend/training/kaggle_uvh26.ipynb`](backend/training/kaggle_uvh26.ipynb)
  - 14 cells; every code cell has a null execution count and no saved output.
  - The notebook pins model revision `a750767`, checkpoint `weights/YOLOv11-S/UVH-26-MV-YOLOv11-S.pt`, and expected SHA-256 `12dbeb8f6fa207d19446fa652fc4313359fbec267027c8c01641004dcf1d0150`.
- Recovery script: [`backend/training/verify_uvh26_checkpoint.py`](backend/training/verify_uvh26_checkpoint.py); static Python syntax check passed. It has not been run and does not establish checkpoint load or inference success.
- Official Hugging Face tree at that revision confirms the checkpoint exists and is 57,142,241 bytes (about 54.5 MiB). Its LFS SHA-256 matches the notebook’s expected hash. The companion `uvh_classes.txt` is also present.
  - Repository: <https://huggingface.co/iisc-aim/UVH-26/tree/a750767>
  - Checkpoint: <https://huggingface.co/iisc-aim/UVH-26/blob/a750767/weights/YOLOv11-S/UVH-26-MV-YOLOv11-S.pt>
- Local scans found no `.pt`, `.pth`, `.onnx`, `.safetensors`, `.engine`, or `.ckpt` files in the project or `D:\NexSafeAI`.
- Shared Kaggle notebook: <https://www.kaggle.com/code/loshinig/notebook2d1c608ecd/edit>. It showed no rendered notebook sections or visible checkpoint outputs. No model file was downloaded during this check.
- Available image count is from the existing local training split only; the attempted direct check of `D:\NexSafeAI\datasets\uvh26\UVH-26-Val` returned “The system cannot find the file specified.” These training images were deliberately not used to report validation metrics.

## Saved result paths

- Status and evaluation result: `PHASE2_STATUS.md`
- Kaggle-only recovery script: `backend/training/verify_uvh26_checkpoint.py` (not executed)
- Checkpoint (remote source, not downloaded): `https://huggingface.co/iisc-aim/UVH-26/blob/a750767/weights/YOLOv11-S/UVH-26-MV-YOLOv11-S.pt`
- Local/Kaggle checkpoint artifact: none available
- Metrics/confusion-matrix artifact: none; evaluation could not run

No government-data integration, notebook, checkpoint, database, or other existing project file was changed. No downloads or inference operations were started.
