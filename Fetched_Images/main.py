import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image(url, save_dir="Fetched_Images"):
    try:
        # Create folder if it doesn't exist
        os.makedirs(save_dir, exist_ok=True)

        # Download image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # stop if error happens

        # Extract filename or make one
        path = urlparse(url).path
        filename = os.path.basename(path)
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Save the image
        save_path = os.path.join(save_dir, filename)
        with open(save_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Image saved at: {save_path}")

    except Exception as e:
        print(f"⚠️ Error: {e}")

# Example usage
fetch_image("https://www.python.org/static/community_logos/python-logo.png")
