# RealForge

A tiny, local-first image generation app designed for realistic imagery.

RealForge is intentionally simple on the surface and modular underneath. Version 0.1 uses a Flask UI with a Diffusers-based FLUX backend.

## What it does now

- Minimal web UI
- Prompt box
- Style preset selector
- Aspect ratio selector
- Quality selector
- Local image generation with FLUX.1 schnell
- Local output gallery
- One-click Windows setup/run scripts

## Recommended first model

RealForge defaults to:

```text
black-forest-labs/FLUX.1-schnell
```

This is the best first local target because it is faster and easier than FLUX.1 dev.

## Windows quick start

From PowerShell or Command Prompt inside the project folder:

```bat
setup.bat
run.bat
```

Then open:

```text
http://127.0.0.1:7868
```

## Hugging Face login

Some models may require accepting license terms or logging into Hugging Face.

Install/login helper:

```bat
.venv\Scripts\huggingface-cli.exe login
```

## Project layout

```text
RealForge/
  app.py
  config.py
  requirements.txt
  setup.bat
  run.bat
  realforge/
    models/
    services/
  presets/
  templates/
  static/
  outputs/
```

## Notes for RTX GPUs

The app uses CUDA automatically when available. If you run out of VRAM, use smaller dimensions or the Fast quality preset.

## Roadmap

- FLUX.1 dev backend option
- GGUF/NF4/FP8 model adapters
- Upscaling module
- Reference image module
- Inpainting module
- Background removal module
- Prompt enhancer module
- Saved recipes/gallery metadata
