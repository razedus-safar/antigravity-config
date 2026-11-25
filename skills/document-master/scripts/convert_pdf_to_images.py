"""Render PDF pages to PNG images using pdf2image or a native pypdfium2 fallback."""

import argparse
import os
import sys


def _render_with_pdf2image(pdf_path, dpi):
    """Render PDF pages via pdf2image/Poppler when available."""
    from pdf2image import convert_from_path

    return convert_from_path(pdf_path, dpi=dpi)


def _render_with_pypdfium2(pdf_path, dpi):
    """Render PDF pages natively via pypdfium2 when Poppler/pdf2image is absent."""
    import pypdfium2 as pdfium

    doc = pdfium.PdfDocument(pdf_path)
    scale = dpi / 72.0
    images = []
    try:
        for page in doc:
            bitmap = page.render(scale=scale)
            images.append(bitmap.to_pil())
    finally:
        doc.close()
    return images


def _load_rendered_pages(pdf_path, dpi):
    """Load rendered PIL images using pdf2image first, falling back to pypdfium2."""
    try:
        return _render_with_pdf2image(pdf_path, dpi), "pdf2image"
    except Exception:
        return _render_with_pypdfium2(pdf_path, dpi), "pypdfium2"


def convert(pdf_path, output_dir, dpi=200, max_dim=1000):
    """Convert each page of ``pdf_path`` into a bounded PNG image in ``output_dir``."""
    if not os.path.isfile(pdf_path):
        print(f"Error: input PDF not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)

    os.makedirs(output_dir, exist_ok=True)
    images, backend = _load_rendered_pages(pdf_path, dpi)

    for i, image in enumerate(images):
        width, height = image.size
        if max_dim and (width > max_dim or height > max_dim):
            scale_factor = min(max_dim / width, max_dim / height)
            new_width = max(1, int(width * scale_factor))
            new_height = max(1, int(height * scale_factor))
            image = image.resize((new_width, new_height))

        image_path = os.path.join(output_dir, f"page_{i+1}.png")
        image.save(image_path)
        print(f"Saved page {i+1} as {image_path} (size: {image.size}, backend: {backend})")

    print(f"Converted {len(images)} pages to PNG images")


def _parse_args(argv):
    parser = argparse.ArgumentParser(description="Convert PDF pages to PNG images.")
    parser.add_argument("pdf_path", help="Input PDF path")
    parser.add_argument(
        "output_dir_pos",
        nargs="?",
        help="Output directory (positional form for backward compatibility)",
    )
    parser.add_argument(
        "--output-dir",
        dest="output_dir_flag",
        help="Output directory for rendered PNG pages",
    )
    parser.add_argument(
        "--dpi",
        type=int,
        default=200,
        help="Rendering DPI (default: 200)",
    )
    parser.add_argument(
        "--max-dim",
        type=int,
        default=1000,
        help="Maximum width/height in pixels (0 disables resizing, default: 1000)",
    )
    args = parser.parse_args(argv)
    output_dir = args.output_dir_flag or args.output_dir_pos
    if not output_dir:
        parser.error("Output directory is required (pass positionally or via --output-dir)")
    if args.dpi <= 0:
        parser.error("--dpi must be a positive integer")
    if args.max_dim < 0:
        parser.error("--max-dim must be 0 or greater")
    return args.pdf_path, output_dir, args.dpi, args.max_dim


if __name__ == "__main__":
    pdf_path, output_directory, dpi, max_dim = _parse_args(sys.argv[1:])
    convert(pdf_path, output_directory, dpi=dpi, max_dim=max_dim)
