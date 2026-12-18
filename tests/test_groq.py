#!/usr/bin/env python3
"""Quick test: Groq API + Llama 4 Scout connectivity and summarization."""

import os
import sys
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = os.getenv("LLM_MODEL", "llama-4-scout-17b-16e-instruct")
BASE_URL = os.getenv("LLM_BASE_URL", "https://api.groq.com/openai/v1")
API_KEY = os.getenv("LLM_API_KEY", "")

def main():
    print(f"Model  : {MODEL}")
    print(f"API URL: {BASE_URL}")
    print(f"API Key: {'SET ✓' if API_KEY else 'NOT SET ✗  →  add LLM_API_KEY to .env'}")

    if not API_KEY:
        print("\nGet a free key at https://console.groq.com/keys then add to .env:")
        print("  LLM_API_KEY=gsk_...")
        sys.exit(1)

    client = OpenAI(base_url=BASE_URL, api_key=API_KEY)

    # --- Test 1: basic ping ---
    print("\n[Test 1] Basic ping...")
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": "Reply with exactly: OK"}],
        max_tokens=10,
        temperature=0,
    )
    reply = resp.choices[0].message.content.strip()
    assert "OK" in reply, f"Unexpected reply: {reply}"
    print(f"  Response: {reply!r}  ✓")

    # --- Test 2: paper summarization ---
    print("\n[Test 2] Paper summarization...")
    SAMPLE_ABSTRACT = (
        "We present U-Net, a convolutional network for biomedical image segmentation. "
        "The architecture consists of a contracting path to capture context and a symmetric "
        "expanding path that enables precise localization. We show that with very few annotated "
        "images the network can be trained end-to-end from scratch. The network outperforms the "
        "prior best method on the ISBI cell tracking challenge by a large margin."
    )

    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a research assistant. Summarize concisely."},
            {"role": "user", "content":
                f"Title: U-Net: Convolutional Networks for Biomedical Image Segmentation\n"
                f"Abstract: {SAMPLE_ABSTRACT}\n\n"
                "Summarize in 2 bullet points."},
        ],
        max_tokens=256,
        temperature=0.2,
    )
    summary = resp.choices[0].message.content.strip()
    tokens = resp.usage.total_tokens
    print(f"  Tokens used : {tokens}")
    print(f"  Summary:\n{summary}")
    print("\n✅ All tests passed. Groq + Llama 4 Scout is working.")


if __name__ == "__main__":
    main()
