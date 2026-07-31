# Privacy Detection AI

Privacy Detection AI is an object detection system designed to identify sensitive information in images before they are shared publicly.

The project is built using **YOLOv8 (Ultralytics)** and focuses on detecting privacy-related objects such as identity documents, QR codes, license plates, work IDs, package labels, and other sensitive visual information.

The long-term objective is to provide an API that automatically detects and anonymizes sensitive objects by applying blur or masking.

---

## Features

- Object detection using YOLOv8
- Custom dataset training
- REST API for image analysis
- Automatic privacy object detection
- Blur or mask detected sensitive objects
- Dataset builder utilities
- Annotation workflow using LabelMe
- Export annotations to YOLO format

---

## Supported Privacy Objects (Roadmap)

### Identity Documents

- Indonesian ID Card (KTP)
- Driver License (SIM)
- Passport
- Student Card
- Employee ID
- Family Card (KK)
- NPWP

### Identification

- QR Code
- Barcode

### Vehicle Information

- License Plate

### Address Information

- Package Labels
- Shipping Labels

### Future Classes

- House Number
- Street Sign
- Computer Screen
- Financial Documents
- Company Confidential Documents

---

# Project Structure

```
backend-lomba/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── services/
│   ├── models/
│   └── utils/
│
├── dataset_builder/
│
├── raw_dataset/
│
├── processed_dataset/
│
├── labels/
│
├── training/
│
├── tests/
│
├── weights/
|
|
├── requirements.txt
├── requirements-dev.txt
├── README.md
└── .gitignore
```

---

# Installation

Clone repository

```bash
git clone https://github.com/your-username/backend-lomba.git

cd backend-lomba
```

Create virtual environment

```bash
py -3.11 -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

Install development dependencies

```bash
pip install -r requirements-dev.txt
```

---

# Requirements

- Python 3.11.x
- Git

---

# Runtime Dependencies

- Ultralytics YOLOv8
- OpenCV
- Pillow
- FastAPI
- Uvicorn
- PyYAML
- tqdm

---

# Development Dependencies

- LabelMe
- labelme2yolo
- Pytest
- Black
- isort
- Flake8
- MyPy
- pre-commit

---

# Dataset Preparation

Raw images should be placed inside

```
raw_dataset/
```

Example

```
raw_dataset/

    ktp/

        ktp1.jpg
        ktp2.jpg
        ktp3.png
```

Processed images

```
processed_dataset/

    ktp/
```

Annotations

```
labels/

    ktp/
```

---

# Annotation Workflow

1. Collect images.
2. Annotate using LabelMe.
3. Export annotations to YOLO format.
4. Generate `data.yaml`.
5. Train YOLOv8.
6. Evaluate the model.
7. Deploy inference API.

---

# Planned API

## Detect Privacy Objects

```
POST /detect
```

Returns detected privacy objects and their bounding boxes.

---

## Blur Sensitive Information

```
POST /blur
```

Returns a blurred version of the uploaded image.

---

## Privacy Score

```
POST /privacy-score
```

Calculates the overall privacy risk score of an image.

---

# Technology Stack

- Python 3.11
- Ultralytics YOLOv8
- OpenCV
- FastAPI
- PyTorch
- LabelMe
- labelme2yolo

---

# Development Roadmap

- [x] Project initialization
- [x] Dataset builder
- [x] Image validator
- [x] LabelMe annotation workflow
- [ ] Dataset splitter
- [ ] data.yaml generator
- [ ] YOLOv8 training pipeline
- [ ] Evaluation metrics
- [ ] FastAPI backend
- [ ] Privacy Detection API
- [ ] Automatic blur engine
- [ ] OCR integration
- [ ] Docker deployment

---

# License

This project is released under the MIT License.