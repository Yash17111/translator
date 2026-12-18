import os
import requests
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

load_dotenv()

app = Flask(__name__)
app.config["JSON_AS_ASCII"] = False

# MyMemory provides a free translation endpoint with usage limits.
# Set TRANSLATION_API_URL in .env if you want to use another compatible endpoint.
TRANSLATION_API_URL = os.getenv(
    "TRANSLATION_API_URL",
    "https://api.mymemory.translated.net/get"
)
REQUEST_TIMEOUT = 15
MAX_TEXT_LENGTH = 5000


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/translate")
def translate():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    source = (data.get("source") or "en").strip().lower()
    target = (data.get("target") or "hi").strip().lower()

    if not text:
        return jsonify(error="Please enter some text to translate."), 400
    if len(text) > MAX_TEXT_LENGTH:
        return jsonify(error=f"Text must be {MAX_TEXT_LENGTH} characters or fewer."), 400
    if not source or not target:
        return jsonify(error="Please select both source and target languages."), 400
    if source == target:
        return jsonify(translatedText=text, detectedLanguage=source)

    params = {
        "q": text,
        "langpair": f"{source}|{target}",
    }

    try:
        response = requests.get(
            TRANSLATION_API_URL,
            params=params,
            timeout=REQUEST_TIMEOUT,
            headers={"User-Agent": "LanguageTranslationTool/1.0"}
        )
        response.raise_for_status()
        payload = response.json()

        response_data = payload.get("responseData") or {}
        translated = response_data.get("translatedText")
        status = payload.get("responseStatus", 200)

        if not translated or str(status) not in ("200", "0"):
            details = payload.get("responseDetails") or "The translation service did not return a translation."
            return jsonify(error=str(details)), 502

        return jsonify(
            translatedText=translated,
            detectedLanguage=response_data.get("detectedLanguage") or source
        )

    except requests.Timeout:
        return jsonify(error="The translation service took too long to respond. Please try again."), 504
    except requests.RequestException:
        return jsonify(error="Could not connect to the translation service. Check your internet connection and try again."), 502
    except (ValueError, TypeError):
        return jsonify(error="Received an invalid response from the translation service."), 502


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    # Debug mode is useful locally. Do not enable it on a public production server.
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", "5000")), debug=True)
