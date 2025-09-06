# Ubuntu Image Fetcher

A practical and safe Python tool for downloading images from the web. This script supports downloading multiple images from URLs while respecting security, organization, and web etiquette principles.

## Features

- Download multiple images by entering URLs separated by commas.
- Handles HTTP errors and connection issues gracefully.
- Prevents duplicate downloads by hashing image content.
- Validates that files are images by checking HTTP headers.
- Enforces a maximum download size limit (10 MB).
- Sanitizes filenames and avoids overwriting existing files.
- Sends browser-like User-Agent header to avoid access blocks.

## How to use

1. Install the `requests` library with `pip install requests`.
2. Run the script with Python 3
3. When prompted, enter direct URLs to images separated by commas.
4. Find the saved images in the `Fetched_Images` folder.

# Ubuntu_Requests
