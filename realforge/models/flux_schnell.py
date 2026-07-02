from typing import Optional

import torch
from diffusers import FluxPipeline


class FluxSchnellBackend:
    def __init__(self, model_id: str, device: str):
        self.model_id = model_id
        self.device = device
        self.pipe = None

    def _load(self):
        if self.pipe is not None:
            return

        dtype = torch.bfloat16 if self.device == "cuda" else torch.float32
        self.pipe = FluxPipeline.from_pretrained(self.model_id, torch_dtype=dtype)

        if self.device == "cuda":
            self.pipe.enable_model_cpu_offload()
        else:
            self.pipe.to(self.device)

    def generate(
        self,
        prompt: str,
        width: int,
        height: int,
        steps: int,
        guidance_scale: float,
        seed: Optional[int] = None,
    ):
        self._load()
        generator = None
        if seed is not None:
            generator = torch.Generator(device="cpu").manual_seed(seed)

        result = self.pipe(
            prompt=prompt,
            width=width,
            height=height,
            num_inference_steps=steps,
            guidance_scale=guidance_scale,
            generator=generator,
        )
        return result.images[0]
