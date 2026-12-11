from pathlib import Path

from PIL import Image, ImageOps


SCRIPT_DIRECTORY = Path(__file__).resolve().parent
IMAGE_DIRECTORY = SCRIPT_DIRECTORY / "images"
OUTPUT_PDF = SCRIPT_DIRECTORY / "screenshots_landscape.pdf"
SUPPORTED_EXTENSIONS = {".bmp", ".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp"}
PDF_RESOLUTION = 150


def create_landscape_page(image_path: Path) -> Image.Image:
    with Image.open(image_path) as source:
        image = ImageOps.exif_transpose(source).convert("RGB")

    page_size = (max(image.width, image.height), min(image.width, image.height))
    page = Image.new("RGB", page_size, "white")
    fitted_image = ImageOps.contain(image, page_size)
    position = (
        (page.width - fitted_image.width) // 2,
        (page.height - fitted_image.height) // 2,
    )
    page.paste(fitted_image, position)
    return page


def main() -> None:
    if not IMAGE_DIRECTORY.is_dir():
        raise FileNotFoundError(f"Image folder not found: {IMAGE_DIRECTORY}")

    image_paths = sorted(
        (
            path
            for path in IMAGE_DIRECTORY.iterdir()
            if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
        ),
        key=lambda path: path.name.casefold(),
    )
    if not image_paths:
        raise FileNotFoundError(f"No supported images found in {IMAGE_DIRECTORY}")

    pages = [create_landscape_page(path) for path in image_paths]
    pages[0].save(
        OUTPUT_PDF,
        "PDF",
        save_all=True,
        append_images=pages[1:],
        resolution=PDF_RESOLUTION,
    )
    print(f"Created {OUTPUT_PDF} with {len(pages)} screenshot pages.")


if __name__ == "__main__":
    main()