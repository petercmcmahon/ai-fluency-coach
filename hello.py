"""Send one short test message to Claude to confirm the setup works."""

import os
import sys

import anthropic
from dotenv import load_dotenv

# Read ANTHROPIC_API_KEY from .env into the environment.
load_dotenv()

if not os.environ.get("ANTHROPIC_API_KEY"):
    sys.exit("ANTHROPIC_API_KEY is empty. Add your key to .env and try again.")

# The client picks up ANTHROPIC_API_KEY from the environment automatically.
client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Say hello in one short sentence."}],
)

for block in response.content:
    if block.type == "text":
        print(block.text)
