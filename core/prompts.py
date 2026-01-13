def summary_prompt(text: str) -> str:
    return f"""
Create a concise, exam-oriented summary of the following content:

{text}
"""


def notes_prompt(text: str) -> str:
    return f"""
Convert the following content into well-structured study notes
using headings and bullet points:

{text}
"""


def flashcards_prompt(text: str) -> str:
    return f"""
Create flashcards in Q/A format from the content below:

{text}
"""


def qa_prompt(text: str) -> str:
    return f"""
Generate important exam-oriented questions and answers
from the following content:

{text}
"""


def expand_prompt(text: str) -> str:
    return f"""
Expand and explain the following content clearly for students,
adding examples where helpful:

{text}
"""
