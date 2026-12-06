# AI Toolkit — Student Assistant

A beginner-friendly AI-powered Streamlit application built with Python and the Gemini API. It demonstrates how generative AI can support learning, coding, research planning, and productivity.

## Features

- **Explain a concept:** beginner-to-advanced explanations with examples.
- **Coding helper:** programming explanations, debugging guidance, and code suggestions.
- **Research planner:** research questions, keywords, source types, and source-evaluation prompts. It does not invent citations or claim to browse the web.
- **Productivity planner:** breaks a goal into practical next steps.
- **Downloadable output:** save a response as a Markdown file.

## Tech stack

- Python
- Streamlit
- Google Gen AI Python SDK (`google-genai`)
- Gemini API

## Run locally

1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows:
   .venv\\Scripts\\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey).
6. Start the application:

   ```bash
   streamlit run app.py
   ```

7. Paste your API key into the sidebar. Alternatively, set the `GEMINI_API_KEY` environment variable before launching the app. For Streamlit deployment, the app also reads `GEMINI_API_KEY` and `GEMINI_MODEL` from `st.secrets`.

The default model is `gemini-3.8-flash`. If it is unavailable to your API project, enter a model ID available to your account in the sidebar.

## Deploy on Streamlit Community Cloud

1. Push this repository to your GitHub account.
2. Create a new app in [Streamlit Community Cloud](https://share.streamlit.io/).
3. Select the repository and `app.py`.
4. In the app's **Settings → Secrets**, add:

   ```toml
   GEMINI_API_KEY = "your_real_key"
   GEMINI_MODEL = "gemini-3.8-flash"
   ```

5. Deploy the app.

Never commit a real API key, `.env` file, or `secrets.toml` to GitHub.

## Project structure

```text
ai-toolkit-student-assistant/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── LEARNING_JOURNEY.md
```

## Learning outcomes

After exploring the project, you should be able to explain:

1. What an API is and why an API key is required.
2. How a Streamlit interface collects user input.
3. How prompts guide a generative AI model.
4. How the Gemini SDK sends a request and returns generated text.
5. Why AI output needs human review.
6. Why secrets must be kept out of source control.

## Responsible use

This is an educational prototype, not a source-verification system or professional decision-making tool. Review generated answers before using them. Do not enter personal, confidential, or sensitive information.

## License

MIT — see `LICENSE`.
