from pathlib import Path

SUPPORTED_FORMATS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp"
}

RAW_DATASET = Path("../raw_dataset")


def scan_dataset():

    dataset = []

    for class_dir in RAW_DATASET.iterdir():

        if not class_dir.is_dir():
            continue

        for image in class_dir.iterdir():

            if image.suffix.lower() not in SUPPORTED_FORMATS:
                continue

            dataset.append({
                "class": class_dir.name,
                "path": image
            })

    return dataset