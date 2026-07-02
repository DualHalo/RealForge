from flask import Flask, render_template, request, send_from_directory

from config import Config
from realforge.services.generation_service import GenerationRequest, GenerationService
from realforge.services.gallery_service import GalleryService

app = Flask(__name__)
Config.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

generator = GenerationService(output_dir=Config.OUTPUT_DIR, model_id=Config.MODEL_ID, device=Config.DEVICE)
gallery = GalleryService(output_dir=Config.OUTPUT_DIR, max_items=Config.MAX_GALLERY_ITEMS)


@app.route("/", methods=["GET"])
def index():
    return render_template(
        "index.html",
        app_name=Config.APP_NAME,
        images=gallery.list_images(),
        model_id=Config.MODEL_ID,
    )


@app.route("/generate", methods=["POST"])
def generate():
    prompt = request.form.get("prompt", "").strip()
    style = request.form.get("style", "realistic_photo")
    aspect_ratio = request.form.get("aspect_ratio", "1:1")
    quality = request.form.get("quality", "fast")

    error = None
    if not prompt:
        error = "Please enter a prompt."
    else:
        try:
            generator.generate(
                GenerationRequest(
                    prompt=prompt,
                    style=style,
                    aspect_ratio=aspect_ratio,
                    quality=quality,
                )
            )
        except Exception as exc:  # surfaced in UI for local debugging
            error = str(exc)

    return render_template(
        "index.html",
        app_name=Config.APP_NAME,
        images=gallery.list_images(),
        model_id=Config.MODEL_ID,
        error=error,
        last_prompt=prompt,
        last_style=style,
        last_aspect_ratio=aspect_ratio,
        last_quality=quality,
    )


@app.route("/outputs/<path:filename>")
def outputs(filename):
    return send_from_directory(Config.OUTPUT_DIR, filename)


if __name__ == "__main__":
    app.run(host=Config.HOST, port=Config.PORT, debug=False)
