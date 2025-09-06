import requests
import os
from urllib.parse import urlparse
import hashlib

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB max file size

# Defines headers with a realistic User-Agent
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                  'AppleWebKit/537.36 (KHTML, like Gecko) '
                  'Chrome/115.0 Safari/537.36'
}

def is_safe_content_type(content_type):
    return content_type is not None and content_type.startswith("image/")

def sanitize_filename(filename):
    return "".join(c for c in filename if c.isalnum() or c in (' ', '.', '_', '-')).rstrip()

def get_file_hash(content):
    hash_md5 = hashlib.md5(content)
    return hash_md5.hexdigest()

def download_image(url, dir_name="Fetched_Images", existing_hashes=set()):
    try:
        os.makedirs(dir_name, exist_ok=True)

        # Passes the headers including User-Agent
        response = requests.get(url, headers=HEADERS, timeout=10, stream=True)
        response.raise_for_status()

        content_type = response.headers.get('Content-Type', '').lower()
        if not is_safe_content_type(content_type):
            print(f"✗ Skipping {url}, unsupported Content-Type: {content_type}")
            return

        content_length = int(response.headers.get('Content-Length', 0))
        if content_length > MAX_FILE_SIZE:
            print(f"✗ Skipping {url}, file size {content_length} exceeds limit ({MAX_FILE_SIZE} bytes)")
            return

        content = b''
        for chunk in response.iter_content(1024):
            content += chunk
            if len(content) > MAX_FILE_SIZE:
                print(f"✗ Skipping {url}, file size exceeds limit during download")
                return

        file_hash = get_file_hash(content)
        if file_hash in existing_hashes:
            print(f"✗ Duplicate detected, skipping download for {url}")
            return

        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
        filename = sanitize_filename(filename)
        filename = f"{file_hash[:8]}_{filename}"
        filepath = os.path.join(dir_name, filename)

        if os.path.exists(filepath):
            print(f"✗ File {filepath} already exists, skipping to avoid overwrite")
            return

        with open(filepath, 'wb') as f:
            f.write(content)

        existing_hashes.add(file_hash)
        print(f"✓ Successfully fetched: {filename} from {url}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred for {url}: {e}")

def main():
    print("Ubuntu Image Fetcher with Enhanced Safety and User-Agent\n")
    urls_input = input("Enter direct image URLs separated by commas:\n")
    urls = [url.strip() for url in urls_input.split(',') if url.strip()]
    downloaded_hashes = set()

    for url in urls:
        download_image(url, existing_hashes=downloaded_hashes)

if __name__ == "__main__":
    main()
