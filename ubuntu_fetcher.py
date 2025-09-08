import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """
    Extracts filename from a URL.
    If missing, generates one based on hash of the URL.
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename:  
        # Create a unique filename from URL hash
        filename = hashlib.md5(url.encode()).hexdigest() + ".jpg"

    return filename


def fetch_image(url):
    """
    Downloads an image from a URL and saves it to Fetched_Images/.
    Includes duplicate checking, error handling, and user-friendly messages.
    """
    try:
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch with timeout & raise for HTTP errors
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Make sure it's an image (check headers)
        if "image" not in response.headers.get("Content-Type", ""):
            print(f"✗ Skipping (not an image): {url}")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicate downloads
        if os.path.exists(filepath):
            print(f"⚠ Skipped duplicate: {filename}")
            return

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")


def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter one or more image URLs (comma separated): ").split(",")

    for url in urls:
        fetch_image(url.strip())

    print("\n✨ Connection strengthened. Community enriched. ✨")


if __name__ == "__main__":
    main()
