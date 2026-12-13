"""
Exercise 05: Terminal chat with memory

Goal:
    A command-line chat with Gemini that remembers the conversation,
    built by hand with client.models.generate_content
    (without the client.chats helper, which manages the history for you).

Requirements:
    - Load the API key from the .env file.
    - Keep asking for user input until the user types "quit".
    - Ignore empty input.
    - Send the conversation history on every call, since the API is stateless
      and does not remember previous messages on its own.
    - Store both the user message and the model reply in the history.
    - Show how many tokens each call used.
    - Bonus: send only the last messages of the history (sliding window)
      to keep the token cost from growing forever.

Concepts: while True with break/continue, lists of dicts, the Gemini
content format (role + parts), negative slicing, Optional values (None).

Example:
    You: My favorite color is blue.
    Gemini: That's a nice color! ...
    You: Tell me a joke.
    Gemini: Why don't scientists trust atoms? Because they make up everything!
    You: What was my first message?
    Gemini: Your first message was: "My favorite color is blue."
    You: quit
    Goodbye!

Trade-off of the sliding window:
    Older messages fall out of the context, so the model "forgets" them.
"""

from dotenv import load_dotenv
from google import genai

MODEL = "gemini-3.5-flash-lite"
EXIT_COMMAND = "quit"
CONTEXT_WINDOW_SIZE = 7

load_dotenv()
client = genai.Client()
history: list[dict] = []

while True:
    prompt = input("You: ").strip()
    if not prompt:
        continue
    if prompt.lower() == EXIT_COMMAND:
        print("Goodbye!")
        break

    history.append({"role": "user", "parts": [{"text": prompt}]})
    response = client.models.generate_content(
        model=MODEL, contents=history[-CONTEXT_WINDOW_SIZE:]
    )
    history.append({"role": "model", "parts": [{response.text}]})

    print(f"Gemini: {response.text}")

    usage = response.usage_metadata
    if usage is not None:
        print(
            f"[tokens: prompt={usage.prompt_token_count}, "
            f"response={usage.candidates_token_count}]\n"
        )
