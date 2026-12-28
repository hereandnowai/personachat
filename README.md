---
title: PersonaChat
emoji: 💬
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: 5.50.0
app_file: app.py
pinned: false
---

# PersonaChat

PersonaChat is a small Gradio chatbot where you can choose a persona and have a streamed
conversation with Azure OpenAI.

## Local setup

Use Python 3.11 and install the approved dependencies:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Copy the local configuration template and fill in the values supplied by your Azure OpenAI
resource:

```bash
cp .env.example .env
```

Required variables:

- `AZURE_OPENAI_API_KEY`
- `AZURE_OPENAI_ENDPOINT`
- `AZURE_OPENAI_MODEL` (the Azure deployment name)
- `AZURE_OPENAI_API_VERSION`

Run the app locally:

```bash
python app.py
```

If configuration is missing, the chat displays a plain-language message instead of crashing.

## Hugging Face Spaces deployment

1. Create or open a Gradio Space using Python 3.11.
2. Add `app.py`, `requirements.txt`, and this README to the Space.
3. Add the required variables as Space secrets in the Space settings.
4. Let the Space build and launch `app.py`.

`AZURE_OPENAI_EMBEDDING_MODEL` is reserved for future use and is not read by this app.
Conversations are kept only for the current session and are not saved.
