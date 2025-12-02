#!/usr/bin/env python3
import sys
from pathlib import Path

from PIL import Image


def image_to_data(input_png: str, output_path: str) -> None:
    in_path = Path(input_png)
    if not in_path.is_file():
        raise FileNotFoundError(f"Input PNG not found: {input_png}")

    # 1. Load PNG and get raw RGB bytes
    img = Image.open(in_path).convert("RGB")
    pixels = list(img.getdata())

    # Flatten [(R,G,B), ...] → bytes
    payload = bytes([component for rgb in pixels for component in rgb])

    # 2. First 4 bytes = original data length
    if len(payload) < 4:
        raise ValueError("Image payload too small to contain length header")

    length = int.from_bytes(payload[:4], "big")
    data = payload[4:4 + length]

    if len(data) != length:
        raise ValueError(
            f"Declared length {length} bytes, "
            f"but only {len(data)} bytes available after header"
        )

    out_path = Path(output_path)
    out_path.write_bytes(data)

    print(
        f"[+] Decoded {input_png} → wrote {out_path} "
        f"({len(data)} bytes)"
    )


def main():
    if len(sys.argv) != 3:
        print("Usage:")
        print("  python decode_from_png.py <input.png> <output_file>")
        sys.exit(1)

    input_png = sys.argv[1]
    output_file = sys.argv[2]

    image_to_data(input_png, output_file)


if __name__ == "__main__":
    main()
