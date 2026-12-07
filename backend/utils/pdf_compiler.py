"""
PDF compiler utility.
compile_images_to_pdf(image_paths, output_pdf_path) -> None
Uses img2pdf. For JPEG inputs, img2pdf embeds the original JPEG streams instead
of decoding and recompressing them; this is the smallest practical PDF output
that preserves the exact scanned image data. Raises RuntimeError on failure.
"""
import img2pdf
import os


def compile_images_to_pdf(image_paths: list, output_pdf_path: str) -> None:
    """
    Compile a list of image file paths into a single PDF.

    Args:
        image_paths: List of absolute paths to image files.
        output_pdf_path: Absolute path for the output PDF.

    Raises:
        RuntimeError: If compilation fails.
    """
    try:
        os.makedirs(os.path.dirname(output_pdf_path), exist_ok=True)
        # Do not rasterize or recompress the supplied scan images.  img2pdf
        # keeps JPEG streams intact and applies lossless PDF compression to
        # other supported image formats.
        with open(output_pdf_path, 'wb') as f:
            f.write(img2pdf.convert(image_paths))
    except Exception as e:
        raise RuntimeError(f'Failed to compile images to PDF: {e}') from e
