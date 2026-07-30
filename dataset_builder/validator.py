from PIL import Image

MIN_WIDTH = 640
MIN_HEIGHT = 640


def validate_image(image_path):

    try:

        with Image.open(image_path) as img:

            width, height = img.size

            return {
                "valid": True,
                "width": width,
                "height": height,
                "warning": (
                    "LOW_RESOLUTION"
                    if width < MIN_WIDTH or height < MIN_HEIGHT
                    else None
                )
            }

    except Exception as e:

        return {
            "valid": False,
            "error": str(e)
        }