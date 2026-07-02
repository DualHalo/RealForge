from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Optional

import torch

from realforge.models.flux_schnell import FluxSchnellBackend
from realforge.services.preset_service import build_prompt


@dataclass
class GenerationRequest:
    prompt: str
    style: str = "realistic_photo"
    aspect_ratio: str = "1:1"
    quality: str = "fast"
    seed: Optional[int] = None


class GenerationService:
    def __init__(self, output_dir: Path, model_id: str, device: str = "auto"):
        self.output_dir = output_dir
        self.model_id = model_id
        self.device = self._resolve_device(device)
        self.backend = FluxSchnellBackend(model_id=model_id, device=self.device)

    def generate(self, request: GenerationRequest) -> Path:
        width, height = self._dimensions(request.aspect_ratio, request.quality)
        steps = 4 if request.quality == "fast" else 8
        guidance_scale = 0.0
        final_prompt = build_prompt(request.prompt, request.style)

        image = self.backend.generate(
            prompt=final_prompt,
            width=width,
            height=height,
            steps=steps,
            guidance_scale=guidance_scale,
            seed=request.seed,
        )

        filename = datetime.now().strftime("%Y%m%d-%H%M%S") + ".png"
        output_path = self.output_dir / filename
        image.save(output_path)
        return output_path

    def _resolve_device(self, device: str) -> str:
        if device == "auto":
            return "cuda" if torch.cuda.is_available() else "cpu"
        return device

    def _dimensions(self, aspect_ratio: str, quality: str) -> tuple[int, int]:
        # Conservative defaults for local GPUs. Raise later once stable.
        size = 768 if quality == "fast" else 1024
        if aspect_ratio == "16:9":
            return (1024, 576) if quality == "fast" else (1344, 768)
        if aspect_ratio == "9:16":
            return (576, 1024) if quality == "fast" else (768, 1344)
        if aspect_ratio == "4:5":
            return (768, 960) if quality == "fast" else (1024, 1280)
        return size, size
