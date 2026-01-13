from models.model_loader import client, MODEL_NAME
from core.prompts import (
    summary_prompt,
    notes_prompt,
    flashcards_prompt,
    qa_prompt,
    expand_prompt,
)

# ---------- INTERNAL CHAT HELPER ----------
def _chat(prompt: str) -> str:
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You are a helpful academic study assistant."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=800,
        temperature=0.4
    )
    return response.choices[0].message.content.strip()


# ---------- PUBLIC FUNCTIONS ----------
def generate_summary(text: str) -> str:
    return _chat(summary_prompt(text))


def generate_notes(text: str) -> str:
    return _chat(notes_prompt(text))


def generate_flashcards(text: str) -> str:
    return _chat(flashcards_prompt(text))


def generate_qa(text: str) -> str:
    return _chat(qa_prompt(text))


# 🔥 THIS IS THE FIX 🔥
def generate_expansion(text: str) -> str:
    return _chat(expand_prompt(text))
