
import argparse
from pathlib import Path

from PIL import Image, ImageChops


def crop_image(input_file, output_file=None):
    input_path = Path(input_file)

    if not input_path.exists():
        raise FileNotFoundError(f"Image not found: {input_path}")

    # Automatically generate output filename.
    if output_file is None:
        output_file = input_path.with_name(
            f"{input_path.stem}-cropped.png"
        )
    else:
        output_file = Path(output_file)

    image = Image.open(input_path).convert("RGBA")

    # Create a background matching the corner colour.
    background = Image.new(
        "RGBA",
        image.size,
        image.getpixel((0, 0))
    )

    # Detect pixels that differ from the background.
    difference = ImageChops.difference(image, background)

    # Include alpha transparency in detection.
    alpha = image.getchannel("A")
    difference.putalpha(alpha)

    # Find the bounding box of visible content.
    bbox = difference.getbbox()

    if bbox:
        cropped = image.crop(bbox)
        cropped.save(output_file)

        print(f"Successfully cropped: {output_file}")
        print(f"Original dimensions: {image.size}")
        print(f"Cropped dimensions: {cropped.size}")
    else:
        print("No visible content detected.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Automatically crop empty image borders."
    )

    parser.add_argument(
        "input",
        help="Path to the input image."
    )

    parser.add_argument(
        "-o", "--output",
        help="Optional output image path."
    )

    args = parser.parse_args()

    crop_image(args.input, args.output)
