STYLE_PRESETS = {
    "realistic_photo": "ultra realistic photo, natural skin texture, realistic lighting, sharp focus, professional photography",
    "cinematic": "cinematic realistic photography, dramatic natural lighting, film still, detailed environment, shallow depth of field",
    "portrait": "realistic portrait photography, flattering natural light, detailed eyes, natural skin texture, professional lens",
    "product": "realistic product photography, clean studio lighting, crisp details, premium commercial photo",
    "interior": "realistic interior photography, natural window light, architectural magazine style, clean composition",
}

NEGATIVE_REALISM_HINTS = "cartoon, anime, illustration, painting, plastic skin, extra fingers, distorted hands, deformed anatomy, blurry, low quality"


def build_prompt(prompt: str, style: str) -> str:
    preset = STYLE_PRESETS.get(style, STYLE_PRESETS["realistic_photo"])
    return f"{prompt.strip()}, {preset}"
