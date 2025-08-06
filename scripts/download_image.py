#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Download an image from a URL and save it locally."""

import os
import requests


def download_image(url: str, save_dir: str, filename: str | None = None) -> str:
    """Download image at ``url`` into ``save_dir``.

    Args:
        url: Web location of the image to fetch.
        save_dir: Directory where the image will be stored.
        filename: Optional name for the saved file. If omitted, the
            basename of ``url`` is used.

    Returns:
        The path to the saved image.
    """
    if not os.path.exists(save_dir):
        os.makedirs(save_dir, exist_ok=True)

    if filename is None:
        filename = url.rstrip("/").split("/")[-1] or "downloaded_image"

    save_path = os.path.join(save_dir, filename)

    response = requests.get(url, stream=True, timeout=10)
    response.raise_for_status()

    with open(save_path, "wb") as f:
        for chunk in response.iter_content(1024):
            f.write(chunk)

    return save_path


def main() -> None:
    image_url = "https://example.com/path/to/image.jpg"
    path = download_image(image_url, "images")
    print(f"Image saved to {path}")


if __name__ == "__main__":
    main()
