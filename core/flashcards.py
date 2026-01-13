from models.model_loader import client, MODEL_NAME

def generate_flashcards(text):
    prompt = f"""
Create clean flashcards in Q&A format.
Each answer should be one clear sentence.

CONTENT:
{text}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You create educational flashcards."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=600
    )

    return response.choices[0].message.content.strip()
