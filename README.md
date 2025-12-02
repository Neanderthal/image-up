# image-up

Encode any file into a PNG image and decode it back. Uses PNG's native compression without additional layers.

## How It Works

- Reads raw bytes from any file
- Stores original data length in first 4 bytes (big-endian)
- Packs bytes directly into RGB pixels (3 bytes per pixel)
- Saves as PNG with maximum compression settings
- Decodes by reading pixels back and extracting original bytes

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/image-up.git
cd image-up

# Install dependencies with uv
uv sync
```

## Usage

### Encode a file to PNG

```bash
python encode_to_png.py <input_file> <output.png>
```

Example:
```bash
python encode_to_png.py document.pdf encoded.png
```

### Decode a PNG back to original file

```bash
python decode_from_png.py <input.png> <output_file>
```

Example:
```bash
python decode_from_png.py encoded.png restored.pdf
```

## Features

- No external compression libraries needed (uses PNG's built-in DEFLATE)
- Preserves exact original file bytes
- Automatic padding and dimension calculation
- Square-ish image dimensions for efficiency
- Maximum PNG compression settings

## Capacity

Maximum data capacity per image: `width × height × 3 - 4` bytes (minus 4-byte header)

## Requirements

- Python 3.13+
- Pillow

## License

MIT
