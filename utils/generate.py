import requests
from PIL import Image
from io import BytesIO


def generate_image(prompt):
    url = (
        f"https://image.pollinations.ai/prompt/{prompt}"
        "?width=1280&height=720&model=flux"
    )

    try:
        response = requests.get(url, timeout=60)

        if response.status_code != 200:
            return None

        image = Image.open(BytesIO(response.content)).convert("RGB")

        # Crop to 16:9 if necessary
        width, height = image.size
        target_ratio = 16 / 9

        current_ratio = width / height

        if current_ratio > target_ratio:
            # Too wide
            new_width = int(height * target_ratio)
            left = (width - new_width) // 2
            image = image.crop((left, 0, left + new_width, height))

        elif current_ratio < target_ratio:
            # Too tall
            new_height = int(width / target_ratio)
            top = (height - new_height) // 2
            image = image.crop((0, top, width, top + new_height))

        image = image.resize((1280, 720))

        return image

    except Exception:
        return None