"""Image preprocessing shared by the API and the training code.

Both sides import this module, so the model sees exactly the same pixels in
production as it did during evaluation.
"""

from PIL import Image, ImageOps


def to_model_square(image: Image.Image, size: int) -> Image.Image:
    """Apply EXIF rotation, take the centre square and resize to ``size``."""
    image = ImageOps.exif_transpose(image)
    if image.mode != "RGB":
        # Flatten transparency onto white instead of letting it turn black.
        image = image.convert("RGBA")
        canvas = Image.new("RGBA", image.size, (255, 255, 255, 255))
        image = Image.alpha_composite(canvas, image).convert("RGB")
    return ImageOps.fit(image, (size, size), Image.Resampling.BILINEAR)
