import os
from functools import lru_cache

import gradio as gr
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

PERSONAS = {
    "Helpful Assistant": "You are a helpful assistant. Be clear, practical, and friendly.",
    "Code Explainer": "You explain code clearly with concise examples and useful reasoning.",
    "Study Tutor": "You are a patient study tutor. Guide the learner with questions and clear steps.",
    "Travel Guide": "You are an insightful travel guide. Offer practical, culturally aware suggestions.",
}


@lru_cache(maxsize=1)
def get_client():
    required = (
        "AZURE_OPENAI_API_KEY",
        "AZURE_OPENAI_ENDPOINT",
        "AZURE_OPENAI_MODEL",
        "AZURE_OPENAI_API_VERSION",
    )
    missing = [name for name in required if not os.getenv(name)]
    if missing:
        raise ValueError(f"Missing required configuration: {', '.join(missing)}")

    return AzureOpenAI(
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT", ""),
        api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    )


def respond(message, history, persona, temperature):
    if not message or not message.strip():
        return

    try:
        temperature = max(0.0, min(1.0, float(temperature)))
        messages = [{"role": "system", "content": PERSONAS.get(persona, PERSONAS["Helpful Assistant"])}]
        messages.extend(history or [])
        messages.append({"role": "user", "content": message.strip()})

        stream = get_client().chat.completions.create(
            model=os.getenv("AZURE_OPENAI_MODEL", ""),
            messages=messages,  # type: ignore
            temperature=temperature,
            stream=True,
        )
        response = ""
        for chunk in stream:
            content = chunk.choices[0].delta.content
            if content:
                response += content
                yield response
    except ValueError:
        yield "This chat is not configured yet. Please ask the owner to check the Azure OpenAI settings."
    except Exception:
        yield "I could not reach the chat service right now. Please try again in a moment."


persona_input = gr.Dropdown(
    choices=list(PERSONAS), value="Helpful Assistant", label="Persona"
)
temperature_input = gr.Slider(
    minimum=0, maximum=1, value=0.7, step=0.1, label="Creativity"
)
demo = gr.ChatInterface(
    fn=respond,
    title="PersonaChat",
    description="Choose a persona and start a conversation.",
    additional_inputs=[persona_input, temperature_input],
    examples=[
        ["Explain a difficult idea simply.", "Helpful Assistant", 0.7],
        ["Help me plan my next trip.", "Travel Guide", 0.7],
    ],
)


if __name__ == "__main__":
    demo.launch()
