from core.generator import (
    generate_summary,
    generate_notes,
    generate_flashcards,
    generate_qa,
    generate_expansion
)

def run_task(task, text):
    if task == "Summary":
        return generate_summary(text)
    if task == "Notes":
        return generate_notes(text)
    if task == "Flashcards":
        return generate_flashcards(text)
    if task == "Q&A":
        return generate_qa(text)
    if task == "Expand":
        return generate_expansion(text)
    return "Invalid task"
