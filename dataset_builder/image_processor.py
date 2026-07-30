from pathlib import Path
from PIL import Image, ImageOps


OUTPUT_DIR = Path("../processed_dataset")


def process_image(image_path, class_name, index):

    output_folder = OUTPUT_DIR / class_name
    output_folder.mkdir(parents=True, exist_ok=True)

    output_name = f"{class_name}_{index:06d}.jpg"

    output_path = output_folder / output_name

    with Image.open(image_path) as img:

        # Perbaiki orientasi berdasarkan EXIF
        img = ImageOps.exif_transpose(img)

        # Pastikan RGB
        img = img.convert("RGB")

        # Simpan JPG
        img.save(
            output_path,
            "JPEG",
            quality=95
        )

    return output_path