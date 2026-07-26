# Rule-Based AI Chatbot — Project 1
DecodeLabs Industrial Training Kit | Batch 2026

## About
A simple rule-based chatbot built in Python for Project 1. It uses a dictionary to match user inputs to responses — no ML, no AI model, just pure Python logic.

## How to run

Console version:
```bash
python chatbot.py
```

Web version (Streamlit):
```bash
pip install streamlit
streamlit run app.py
```

## What it does
- Takes user input, converts it to lowercase, strips whitespace
- Looks it up in a dictionary of 15 predefined intents
- Returns the matching response, or "I don't understand" if nothing matches
- Exits cleanly when you type bye, exit, or goodbye

## Why dictionary instead of if-elif
Using `dict.get()` is cleaner and faster than a long if-elif chain — O(1) lookup instead of checking every condition one by one.

## Files
- `chatbot.py` — the core chatbot logic
- `app.py` — Streamlit web interface
- `style.css` — styling for the web version
