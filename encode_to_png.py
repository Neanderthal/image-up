#!/usr/bin/env python3
import math
import sys
from pathlib import Path

from PIL import Image


def data_to_image(input_path: str, output_png: str) -> None:
    in_path = Path(input_path)
    if not in_path.is_file():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    # 1. Read raw data
    raw = in_path.read_bytes()
    print(f"[+] Read {len(raw)} bytes from {in_path}")

    # 2. Prepend 4-byte length header for the original data
    length = len(raw)
    header = length.to_bytes(4, "big")
    payload = header + raw

    # 3. Pad to multiple of 3 bytes (for RGB pixels)
    pad_len = (-len(payload)) % 3
    if pad_len:
        payload += b"\0" * pad_len

    # 4. Compute image dimensions (square-ish)
    num_pixels = len(payload) // 3
    side = math.ceil(math.sqrt(num_pixels))
    total_pixels = side * side
    total_bytes = total_pixels * 3

    # Final padding so payload exactly fills side*side pixels
    if len(payload) < total_bytes:
        payload += b"\0" * (total_bytes - len(payload))

    # 5. Convert payload to list of (R, G, B) tuples
    pixels = [
        (payload[i], payload[i + 1], payload[i + 2])
        for i in range(0, len(payload), 3)
    ]

    # 6. Create PNG image and save with high compression options
    img = Image.new("RGB", (side, side))
    img.putdata(pixels)

    img.save(
        output_png,
        format="PNG",
        optimize=True,     # let Pillow choose optimal PNG filters
        compress_level=9,  # max PNG compression (0–9)
    )

    out_size = Path(output_png).stat().st_size
    print(
        f"[+] Wrote {output_png} ({side}x{side}) "
        f"→ file size {out_size} bytes "
        f"(raw={len(raw)} bytes)"
    )


def main():
    if len(sys.argv) != 3:
        print("Usage:")
        print("  python encode_to_png.py <input_file> <output.png>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_png = sys.argv[2]

    data_to_image(input_file, output_png)


if __name__ == "__main__":
    main()
