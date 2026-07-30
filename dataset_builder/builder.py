from scanner import scan_dataset
from validator import validate_image
from image_processor import process_image

dataset = scan_dataset()

print(f"Total Image : {len(dataset)}")

for index, item in enumerate(dataset, start=1):

    result = validate_image(item["path"])

    if not result["valid"]:
        continue

    output = process_image(
        item["path"],
        item["class"],
        index
    )

    print(f"Processed -> {output}")