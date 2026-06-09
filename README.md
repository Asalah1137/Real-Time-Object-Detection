# Real-Time Object Detection with YOLOv8

This project runs real-time object detection using the `ultralytics` YOLOv8 model and a webcam feed.

## Files

- `main.py` — main script that loads the YOLOv8 model, captures frames from your webcam, performs detection, and displays annotated output.
- `yolov8n.pt` — YOLOv8 Nano model weights used by `main.py`.
- `requirements.txt` — Python dependencies needed to run the project.

## Requirements

Install the dependencies into your Python environment:

```bash
pip install -r requirements.txt
```

> If you are using GPU acceleration, install a matching `torch` wheel from https://pytorch.org/get-started/locally/.

## Usage

Activate your virtual environment, then run:

```bash
python main.py
```

The script will open a window showing live object detection results. Press `q` to quit.

## Notes

- Make sure your webcam is connected and accessible.
- If your default camera is not `0`, edit `cap = cv2.VideoCapture(0)` in `main.py` to try another device ID.
- If you are running on a headless server or do not need GUI support, use `opencv-python-headless` instead of `opencv-python`.

## Optional Improvements

- Add model selection or command-line flags.
- Save detection results to a file or video.
- Use a higher-resolution camera or GPU-enabled `torch` for better performance.
