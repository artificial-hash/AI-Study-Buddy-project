from models.model_loader import client, MODEL_NAME

def generate_exam_questions(text):
    prompt = f"""
From the content below, generate:
1. Five 1–2 mark questions
2. Five 3–5 mark questions
3. Five 8–15 mark questions

CONTENT:
{text}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You are an exam paper setter."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=700
    )

    return response.choices[0].message.content.strip()
