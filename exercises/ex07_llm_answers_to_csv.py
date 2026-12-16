"""
Exercise 07: LLM answers to CSV

Goal:
    Save a list of questions to a text file, read them back, answer each one
    with Gemini and store the results in a CSV file loaded with pandas.

Known limitations:
    - One API call per question (Free Tier: 15 requests per minute).
    - Factual answers may vary between runs or be hallucinated.
"""

import csv
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

DATA_DIR = Path("data")
QUESTIONS_PATH = DATA_DIR / "questions.txt"
ANSWERS_PATH = DATA_DIR / "answers_questions.csv"

DATA_DIR.mkdir(exist_ok=True)

MODEL = "gemini-3.5-flash-lite"
ANSWER_PROMPT = (
    "Answer the question below in one line, plain text, no markdown:\n"
    "question: {question}"
)

QUESTIONS = [
    "How the first nation arrived at moon?",
    "What is vulcan?",
    "What is PIB at Brazil in 2024?",
    "How difficult it is to climb Mount Everest?",
    "What is a token, and why does it cost money?",
    "O que é overfitting?",
]


def ask_gemini(prompt: str) -> str:
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0.2, max_output_tokens=100),
    )
    return response.text or ""


def answer_questions(question_list: list[str]) -> list[dict[str, str]]:
    answered_questions = []

    for question in question_list:
        result = ask_gemini(ANSWER_PROMPT.format(question=question))
        answered_questions.append({"question": question, "answer": result})

    return answered_questions


with open(QUESTIONS_PATH, "w", encoding="utf-8") as file:
    file.writelines(question.strip() + "\n" for question in QUESTIONS)

with open(QUESTIONS_PATH, "r", encoding="utf-8") as file:
    questions_read = file.read()

question_list = questions_read.splitlines()

answered_questions = answer_questions(question_list)

FIELDNAMES = ["question", "answer"]

with open(ANSWERS_PATH, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=FIELDNAMES)

    writer.writeheader()
    writer.writerows(answered_questions)

df = pd.read_csv(ANSWERS_PATH)

print(df)
print(df.shape == (6, 2))
