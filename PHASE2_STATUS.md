# UVH-26 Phase 2 Checkpoint Status

Checked: 2026-12-06 (official single-file download and local integrity checks).

## Result

- **CHECKPOINT: DOWNLOADED** from the pinned official Hugging Face revision to `D:\NexSafeAI\model-backups\UVH-26\UVH-26-MV-YOLOv11-S.pt`.
- **DOWNLOAD/INTEGRITY: PASS** — HTTP 200; 57,142,241 bytes; SHA-256 `12dbeb8f6fa207d19446fa652fc4313359fbec267027c8c01641004dcf1d0150` matches the official LFS digest. PyTorch ZIP archive CRC check passed and contains `data.pkl`.
- **MODEL LOAD: NOT TESTED** — the available Python environments do not have `torch` or `ultralytics`; dependencies were not installed.
- **KAGGLE: UNAVAILABLE** — no Kaggle CLI, config, or auth environment was present; previous notebook inspection showed no active kernel.
- **VALIDATION: NOT RUN** — no inference or validation dataset was used.
- **IMAGES EVALUATED: 0.** No accuracy, mAP, precision/recall, or confusion matrix was produced.
- **BLOCKER:** Model-loading verification requires compatible PyTorch and Ultralytics dependencies. The local validation directory remains absent; the 5,472 cached PNGs belong to the training split and were not used.
- **EXACT NEXT ACTION:** In Kaggle or another approved environment with compatible `torch` and `ultralytics`, run [`backend/training/verify_uvh26_checkpoint.py`](backend/training/verify_uvh26_checkpoint.py) against the official checkpoint (it is already backed up locally). Confirm the embedded model class names against `uvh_classes.txt`; do not train.

## Evidence

- Project notebook: [`backend/training/kaggle_uvh26.ipynb`](backend/training/kaggle_uvh26.ipynb)
  - 14 cells; every code cell has a null execution count and no saved output.
  - The notebook pins model revision `a750767`, checkpoint `weights/YOLOv11-S/UVH-26-MV-YOLOv11-S.pt`, and expected SHA-256 `12dbeb8f6fa207d19446fa652fc4313359fbec267027c8c01641004dcf1d0150`.
- Recovery script: [`backend/training/verify_uvh26_checkpoint.py`](backend/training/verify_uvh26_checkpoint.py); static Python syntax check passed. It has not been run and does not establish checkpoint load or inference success.
- Official Hugging Face tree at that revision confirms the checkpoint exists and is 57,142,241 bytes (about 54.5 MiB). Its LFS SHA-256 matches the notebook’s expected hash. The companion `uvh_classes.txt` is also present.
  - Repository: <https://huggingface.co/iisc-aim/UVH-26/tree/a750767>
  - Checkpoint: <https://huggingface.co/iisc-aim/UVH-26/blob/a750767/weights/YOLOv11-S/UVH-26-MV-YOLOv11-S.pt>
- Before download, `D:` had 207,322,042,368 free bytes; the destination did not exist. The file was saved outside temporary folders. No existing checkpoint was overwritten.
- Direct official URL returned HTTP 200 and the expected 57,142,241-byte length. Only the single checkpoint file was downloaded; no dataset or validation images were downloaded.
- Kaggle CLI/auth check: CLI unavailable, `~\.kaggle\kaggle.json` absent, and Kaggle auth environment variables absent. No credentials were displayed.
- Shared Kaggle notebook: <https://www.kaggle.com/code/loshinig/notebook2d1c608ecd/edit>. Earlier view showed no rendered notebook sections or active kernel.
- Available image count is from the existing local training split only; the attempted direct check of `D:\NexSafeAI\datasets\uvh26\UVH-26-Val` returned “The system cannot find the file specified.” These training images were deliberately not used to report validation metrics.

## Saved result paths

- Status and verification result: `PHASE2_STATUS.md`
- Recovery script: `backend/training/verify_uvh26_checkpoint.py` (syntax-checked; model load not run)
- Verified local checkpoint: `D:\NexSafeAI\model-backups\UVH-26\UVH-26-MV-YOLOv11-S.pt` (57,142,241 bytes; SHA-256 above)
- Official source: `https://huggingface.co/iisc-aim/UVH-26/blob/a750767/weights/YOLOv11-S/UVH-26-MV-YOLOv11-S.pt`
- Metrics/confusion-matrix artifact: none; evaluation could not run

No government-data integration, notebook, database, or prior checkpoint was changed. The new checkpoint is outside the Git repository and was not staged or uploaded to GitHub.

## NEXT_RESUME_STEPS

1. Start a future authenticated Kaggle notebook session with Internet enabled and a T4 GPU.
2. Upload or attach only the verified file `D:\NexSafeAI\model-backups\UVH-26\UVH-26-MV-YOLOv11-S.pt` as a Kaggle dataset/input; do not upload or extract the UVH-26 validation dataset.
3. Add the existing repository recovery script to Kaggle working storage.
4. Run:

```bash
python -m pip install -q huggingface_hub ultralytics
python /kaggle/working/verify_uvh26_checkpoint.py
```

5. Require successful SHA-256, `model.task == "detect"`, and exactly 14 class names matching `uvh_classes.txt`. Save `/kaggle/working/nexsafe_uvh26/checkpoint_verification.json` and `/kaggle/working/nexsafe_uvh26/logs/` if produced.
6. Do not run training or full validation until model loading and class verification pass. Validation, metrics, and checkpoint integration remain pending.
