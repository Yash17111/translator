# Lingua — Language Translation Tool

A responsive Python + Flask web application for translating text between languages.

## Features

- Enter text and choose source and target languages.
- Translate through the MyMemory Translation API.
- Display the translated result.
- Swap the selected languages.
- Copy the translated text.
- Listen to the translation using the browser's built-in text-to-speech feature.
- Character counter, input validation, loading status, and API error handling.
- Responsive layout for desktop and mobile.

## Technology

- **Backend:** Python, Flask, Requests
- **Frontend:** HTML, CSS, JavaScript
- **Translation service:** MyMemory API (`https://api.mymemory.translated.net/get`)
- **Text-to-speech:** Web Speech API provided by the browser

## Project structure

```text
language_translation_tool/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Requirements

- Python 3.9 or newer
- Internet connection (the translation API is online)
- A modern browser such as Chrome, Edge, or Firefox

## Setup and execution

### 1. Extract the project

Extract `language_translation_tool.zip` and open the `language_translation_tool` folder in VS Code.

### 2. Create a virtual environment

**Windows (PowerShell):**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```bat
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables (optional)

Copy `.env.example` to `.env` if you want to customize the translation endpoint or port.
The default endpoint is already configured in `app.py`, so this step is optional.

To load `.env` automatically, add these two lines near the imports in `app.py`:

```python
from dotenv import load_dotenv
load_dotenv()
```

### 5. Run the application

```bash
python app.py
```

Open this address in your browser:

```text
http://127.0.0.1:5000
```

Press `Ctrl + C` in the terminal to stop the server.

## How to use

1. Select the language of the text in the first dropdown.
2. Select the language you want in the second dropdown.
3. Type or paste text into **Your Text**.
4. Click **Translate text**.
5. Read the result in the **Translation** panel.
6. Use **Copy** to copy the result or **Listen** to hear it.
7. Use the swap icon to switch the source and target languages.

## API endpoint

The Flask backend exposes:

`POST /api/translate`

Example request:

```json
{
  "text": "Hello, how are you?",
  "source": "en",
  "target": "hi"
}
```

Example success response:

```json
{
  "translatedText": "नमस्ते, आप कैसे हैं?",
  "detectedLanguage": "en"
}
```

The backend calls the MyMemory endpoint with `q` and `langpair` query parameters. The translation service is external, so an internet connection is required.

## Important notes and limitations

- MyMemory is a third-party service with rate limits and service availability constraints. It is suitable for a student demonstration, not a guaranteed production service.
- Do not send confidential or personal information to a public translation service.
- The browser's speech synthesis voices and language coverage depend on the device and browser.
- The source language must be selected explicitly in this version; automatic source-language detection is not implemented.
- For production use, consider Google Cloud Translation or Microsoft Translator with an API key stored in server-side environment variables. Never expose a private API key in frontend JavaScript.

## Troubleshooting

**`ModuleNotFoundError: No module named 'flask'`**

Activate the virtual environment and run:

```bash
python -m pip install -r requirements.txt
```

**The page opens but translation fails**

Check your internet connection and try again later. The public translation service may be temporarily unavailable or rate-limited.

**Port 5000 is already in use**

Run the app on another port:

```powershell
$env:PORT=5001
python app.py
```

Then open `http://127.0.0.1:5001`.

## Academic task mapping

| Given requirement | Implementation |
|---|---|
| Create a user interface | `templates/index.html` and `static/style.css` |
| Select source and target languages | Language dropdowns in `index.html` |
| Use a translation API | MyMemory API called from `app.py` |
| Send text and receive response | `POST /api/translate` |
| Display translated text | Translation panel updated by `static/script.js` |
| Optional copy button | Clipboard API in `script.js` |
| Optional text-to-speech | Browser Speech Synthesis API in `script.js` |
