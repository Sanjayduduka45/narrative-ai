import os
import json
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

from utils.prompts import SYSTEM_PROMPT

# Load .env
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)


@st.cache_resource
def get_client():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found.")

    return OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )


def start_chat():
    return get_client()


def get_story(client, prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.8,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response.choices[0].message.content.strip()

    if content.startswith("```"):
        content = (
            content.replace("```json", "")
            .replace("```", "")
            .strip()
        )

    return json.loads(content)