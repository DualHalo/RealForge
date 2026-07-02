from pathlib import Path


class GalleryService:
    def __init__(self, output_dir: Path, max_items: int = 36):
        self.output_dir = output_dir
        self.max_items = max_items

    def list_images(self) -> list[str]:
        if not self.output_dir.exists():
            return []

        images = [
            item.name
            for item in self.output_dir.iterdir()
            if item.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}
        ]
        images.sort(reverse=True)
        return images[: self.max_items]
