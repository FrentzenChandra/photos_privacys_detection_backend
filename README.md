# Privacy Detection AI

Privacy Detection AI is a computer vision system designed to identify sensitive information contained in digital images before they are shared, stored, or published.

The project focuses on detecting privacy-sensitive objects such as identity documents, vehicle license plates, QR codes, barcodes, screens, and other visual elements that may expose personal or confidential information. Once detected, these objects can be classified, assigned a privacy risk score, and optionally blurred automatically.

This project is built using Python and Ultralytics YOLO as the primary object detection framework and is intended to serve as a modular platform for privacy-aware image processing.

---

# Features

## Current

* Dataset Builder
* Image Validation
* Dataset Scanner
* Automatic Image Processing
* Dataset Preparation Pipeline

## Planned

* YOLO Training Pipeline
* Privacy Detection API
* Automatic Privacy Blur
* OCR Integration
* Privacy Risk Scoring
* Batch Image Processing
* Web Dashboard
* Dataset Quality Analyzer

---

# Detection Categories

The initial version of the project focuses on detecting objects that may contain personally identifiable information (PII).

## Identity Documents

* Indonesian Identity Card (KTP)
* Driver License (SIM)
* Passport
* Family Card
* Employee ID Card
* Student ID Card
* Credit Card
* Debit Card

## Location

* Vehicle License Plate
* House Number
* Street Sign
* Package Label

## Technology

* Monitor
* Laptop
* Smartphone
* Tablet

## Human

* Face
* Child
* School Uniform

## Codes

* QR Code
* Barcode
* Data Matrix

---

# Project Architecture

```
                     +----------------------+
                     |     Raw Dataset      |
                     +----------+-----------+
                                |
                                v
                    +-----------------------+
                    |   Dataset Builder     |
                    +----------+------------+
                               |
                               v
                    +-----------------------+
                    |     Annotation        |
                    +----------+------------+
                               |
                               v
                    +-----------------------+
                    |     YOLO Training     |
                    +----------+------------+
                               |
                               v
                    +-----------------------+
                    | Trained YOLO Model    |
                    +----------+------------+
                               |
                               v
                    +-----------------------+
                    |   Privacy Detection   |
                    +----------+------------+
                               |
                               v
                    +-----------------------+
                    | Automatic Blur Engine |
                    +-----------------------+
```

---

# Technology Stack

| Category            | Technology          |
| ------------------- | ------------------- |
| Language            | Python              |
| AI Model            | Ultralytics YOLOv8  |
| Deep Learning       | PyTorch             |
| Computer Vision     | OpenCV              |
| Image Processing    | Pillow              |
| Numerical Computing | NumPy               |
| Configuration       | PyYAML              |
| API *(Planned)*     | FastAPI             |
| OCR *(Planned)*     | EasyOCR / PaddleOCR |

---

# Project Structure

```
privacy-ai/

├── app/
│
├── dataset_builder/
│   ├── builder.py
│   ├── scanner.py
│   ├── validator.py
│   ├── image_processor.py
│   ├── splitter.py
│   ├── yaml_writer.py
│   └── utils.py
│
├── raw_dataset/
│
├── processed_dataset/
│
├── datasets/
│
├── training/
│
├── weights/
│
├── tests/
│
├── requirements.txt
│
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone <repository-url>
cd privacy-ai
```

## Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Dataset Preparation

Place raw images inside the corresponding class folder.

Example

```
raw_dataset/

├── ktp/
├── passport/
├── sim/
├── employee_card/
└── license_plate/
```

Run the Dataset Builder.

```bash
python dataset_builder/builder.py
```

The builder will:

* Scan all dataset folders.
* Validate supported image formats.
* Process and normalize images.
* Generate a clean dataset structure.
* Prepare images for annotation.

---

# Annotation

Images should be annotated using a YOLO-compatible annotation tool such as:

* LabelImg
* CVAT
* Label Studio

Each image must have a corresponding annotation file.

Example

```
ktp_000001.jpg
ktp_000001.txt
```

---

# Training

The training pipeline will be located under the `training/` directory.

Example command

```bash
python training/train.py
```

---

# API (Planned)

Future versions will expose a REST API.

Example

```
POST /api/privacy/check
```

Response

```json
{
    "risk_score": 87,
    "risk_level": "HIGH",
    "detections": [
        {
            "label": "ktp",
            "confidence": 0.99,
            "blur": true
        }
    ]
}
```

---

# Roadmap

## Version 0.1

* Dataset Builder
* Image Validation
* Image Processing
* Dataset Scanner

## Version 0.2

* Dataset Splitter
* Automatic YAML Generator
* Dataset Statistics
* Duplicate Detection

## Version 0.3

* YOLO Training Pipeline
* Weight Management
* Evaluation Metrics

## Version 0.4

* Privacy Detection API
* Automatic Blur
* OCR Integration

## Version 1.0

* Production Ready Privacy Detection Engine
* Web Dashboard
* Batch Processing
* Risk Scoring System
* Multi-Document Detection

---

# License

This project is currently under active development.

The license will be determined before the first stable release.

---

# Author

Developed as an open computer vision project focusing on privacy protection, sensitive object detection, and automated privacy-preserving image processing.