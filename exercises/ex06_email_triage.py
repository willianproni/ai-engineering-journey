"""
Exercise 06: Email triage

Goal:
    Triage a list of customer emails with Gemini: for each email, find its
    category, write a one-line summary and identify who sent it.

Requirements:
    - clean_name: normalize a name (extra spaces and capitalization), no AI.
    - ask_gemini: call the API with configurable temperature and max output tokens.
    - classify_email: return exactly one category from a fixed list. The model
      answer is normalized and validated, falling back to "other" when invalid.
    - summarize_email: summarize the email in one line.
    - extract_sender: take the sender name from the last line of the email (no AI).
    - triage_emails: return a list of dicts with number, category, sender and summary.
    - No print inside the functions: they return data and the caller displays it.
    - Show a total of emails per category at the end.

Concepts: functions with typed parameters and default values, keyword arguments,
str.split/join/splitlines, enumerate, lists of dicts, collections.Counter,
prompt templates, temperature and max_output_tokens, validating LLM output.

Example output:
    #2 [billing] John Smith: The sender is requesting a refund and an updated
    receipt for a duplicate charge on invoice #4821.
    --------------------------------------------------
    Total by category: {'support': 3, 'billing': 2, 'sales': 2, 'hr': 1}

Known limitations:
    - Two API calls per email (classify + summarize). The Gemini Free Tier allows
      15 requests per minute, so more than 7 emails in a row can fail with
      429 RESOURCE_EXHAUSTED. Next step: one call per email with structured
      output (Pydantic) and retry on 429.
    - extract_sender assumes the last line of the email is the sender name.
      An email ending with something else (e.g. "Sent from my iPhone") breaks it.
"""

from collections import Counter

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

EMAILS = [
    # Support
    "Subject: Login issue on mobile app\n\nHi team, I keep getting an 'Invalid credentials' error on the iOS app even after resetting my password twice. Could you please check my account?\n\nThanks,\n  ana   LEE ",
    # Billing
    "Subject: Duplicate charge on invoice #4821\n\nHello, I noticed my credit card was charged twice for this month's subscription. Please refund the duplicate charge and send an updated receipt.\n\nBest regards,\njOHN smith",
    # Sales
    "Subject: Enterprise plan pricing inquiry\n\nHi there, we are a team of 50 looking to migrate to your platform next quarter. Could you share enterprise pricing and schedule a quick demo?\n\nCheers,\n  carlos  mendes  ",
    # HR
    "Subject: Application for Senior Backend Engineer\n\nDear Hiring Manager, I'm excited to apply for the Senior Backend Engineer role. I've attached my resume and would love to discuss how my Python experience fits your team.\n\nKind regards,\nPRIYA patel",
    # Cancellation
    "Subject: Request to cancel my subscription\n\nHi, I'd like to cancel my Pro plan before the next billing cycle on May 1st. Please confirm once the cancellation has been processed.\n\nThanks,\nemma   walker",
    # Partnership
    "Subject: Potential integration partnership\n\nHello, I lead partnerships at DataFlow. Our mutual customers have been asking for a native integration between our tools. Are you open to a brief call next week?\n\nBest,\n  david kim",
    # Security
    "Subject: Suspicious login alert\n\nHi Security Team, I just received a 2FA code I didn't request. Can you verify if there has been any unauthorized access to my corporate account?\n\nRegards,\nLUCAS   ferreira  ",
    # Product feedback
    "Subject: Feature request: CSV export\n\nHey team, loving the new analytics dashboard! It would save us a lot of time if we could export the monthly reports directly to CSV.\n\nThanks!\nsofia ROSSI",
]

MODEL = "gemini-3.5-flash-lite"
CATEGORIES = ["support", "billing", "sales", "hr", "other"]
FALLBACK_CATEGORY = "other"
CLASSIFY_PROMPT = (
    "Classify the email below into exactly one of these categories: {categories}.\n"
    "Reply with the category name only: one word, lowercase, no punctuation.\n\n"
    "Email:\n{email}"
)
SUMMARY_PROMPT = "Summarize this email in one line\n\nEmail:\n{email}"


def clean_name(name: str) -> str:
    return " ".join(name.split()).title()


def ask_gemini(prompt: str, temperature: float = 0.2, max_tokens: int = 100) -> str:
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temperature, max_output_tokens=max_tokens
        ),
    )

    return response.text or ""


def classify_email(email: str) -> str:
    response = ask_gemini(
        CLASSIFY_PROMPT.format(categories=", ".join(CATEGORIES), email=email),
        temperature=0.0,
        max_tokens=5,
    )

    category = response.strip().lower().strip(".!\"'")

    if category in CATEGORIES:
        return category

    return FALLBACK_CATEGORY


def summarize_email(email: str) -> str:
    response = ask_gemini(SUMMARY_PROMPT.format(email=email))
    return response


def extract_sender(email: str) -> str:
    last_line = email.strip().splitlines()[-1]
    return clean_name(last_line)


def triage_emails(emails: list[str]) -> list[dict]:
    results = []

    for i, email in enumerate(emails, start=1):
        category = classify_email(email)
        summary = summarize_email(email)
        sender = extract_sender(email)

        results.append(
            {"number": i, "category": category, "sender": sender, "summary": summary}
        )

    return results


results = triage_emails(EMAILS)

for result in results:
    print(
        f"#{result['number']} [{result['category']}] {result['sender']}: {result['summary']}"
    )
    print("-" * 50)

category_counts = Counter(
    category_email["category"] for category_email in results
).most_common(5)

print(f"Total by category: {dict(category_counts)}")
