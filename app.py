import os
import streamlit as st
from google import genai

MODEL_DEFAULT = "gemini-3.8-flash"

st.set_page_config(
    page_title="AI Toolkit | Student Assistant",
    page_icon="✨",
    layout="wide",
)

st.title("✨ AI Toolkit")
st.caption("A practical AI assistant for learning, coding, research planning, and productivity.")

with st.sidebar:
    st.header("Settings")
    api_key_input = st.text_input(
        "Gemini API key",
        type="password",
        help="Your key is used for this session only. Do not paste it into source code or commit it to GitHub.",
    )
    model_name = st.text_input("Model", value=os.getenv("GEMINI_MODEL", MODEL_DEFAULT))
    st.divider()
    st.markdown("**Privacy reminder**")
    st.caption("Avoid entering passwords, personal records, confidential code, or sensitive data.")

try:
    secret_api_key = st.secrets.get("GEMINI_API_KEY", "")
    secret_model = st.secrets.get("GEMINI_MODEL", "")
except Exception:
    secret_api_key = ""
    secret_model = ""

api_key = api_key_input or secret_api_key or os.getenv("GEMINI_API_KEY")
if secret_model and model_name == MODEL_DEFAULT:
    model_name = secret_model

TASKS = {
    "Explain a concept": (
        "Act as a patient tutor. Explain the topic at the requested level. "
        "Use a clear definition, an intuitive analogy, a small example, and a short recap. "
        "If the topic is ambiguous, state your assumption."
    ),
    "Coding helper": (
        "Act as a careful programming mentor. Explain the likely cause before proposing a fix. "
        "Provide readable code, explain important changes, and mention edge cases. "
        "Do not claim code was executed or tested unless it actually was."
    ),
    "Research planner": (
        "Help plan research rather than inventing evidence. Provide: a focused research question, "
        "subtopics, search keywords, credible source types to look for, and questions to evaluate "
        "each source. Do not fabricate citations, papers, URLs, or statistics. Clearly mark claims "
        "that need external verification."
    ),
    "Productivity planner": (
        "Turn the user's goal into a practical plan. Break it into ordered tasks, estimate effort "
        "qualitatively, identify dependencies, and define a realistic first action. Do not invent "
        "deadlines; use only dates supplied by the user."
    ),
}

def build_prompt(task: str, level: str, request: str, context: str) -> str:
    """Build a consistent, task-specific prompt for the selected AI workflow."""
    instruction = TASKS[task]
    context_block = context.strip() or "No additional context supplied."
    return f"""{instruction}

Audience/level: {level}
Additional context:
{context_block}

User request:
{request.strip()}

Response requirements:
- Use headings and concise, actionable language.
- Distinguish known information from assumptions.
- If key information is missing, state what is missing instead of making it up.
"""

def generate_response(client, model: str, prompt: str) -> str:
    response = client.models.generate_content(
        model=model,
        contents=prompt,
    )
    output = getattr(response, "text", None)
    if not output:
        raise RuntimeError("The model returned an empty response. Try rephrasing your request.")
    return output

tab1, tab2 = st.tabs(["AI workspace", "How to use this project"])

with tab1:
    left, right = st.columns([1, 1])
    with left:
        task = st.selectbox("Choose a workflow", list(TASKS.keys()))
        level = st.selectbox(
            "Explanation level",
            ["Beginner", "Intermediate", "Advanced"],
            index=0,
        )
        request = st.text_area(
            "What would you like help with?",
            height=180,
            placeholder="Example: Explain overfitting in machine learning with a simple example.",
        )
        context = st.text_area(
            "Optional context",
            height=100,
            placeholder="Add course, programming language, constraints, or relevant background.",
        )
        generate = st.button("Generate response", type="primary", use_container_width=True)

    with right:
        st.subheader("Generated result")
        if generate:
            if not api_key:
                st.error("Add a Gemini API key in the sidebar or set GEMINI_API_KEY as an environment variable.")
            elif not request.strip():
                st.warning("Enter a request before generating a response.")
            else:
                try:
                    with st.spinner("Thinking..."):
                        client = genai.Client(api_key=api_key)
                        prompt = build_prompt(task, level, request, context)
                        result = generate_response(client, model_name.strip(), prompt)
                    st.session_state["last_result"] = result
                    st.session_state["last_task"] = task
                except Exception as exc:
                    st.error(f"Generation failed: {exc}")
                    st.caption("Check your API key, model name, internet connection, and API quota.")

        if st.session_state.get("last_result"):
            st.markdown(st.session_state["last_result"])
            st.download_button(
                "Download response as Markdown",
                data=st.session_state["last_result"],
                file_name="ai_toolkit_response.md",
                mime="text/markdown",
                use_container_width=True,
            )
        else:
            st.info("Your AI-generated response will appear here.")

with tab2:
    st.markdown(
        """
        ### What this application demonstrates
        - **Coding:** ask for explanations, debugging guidance, or code examples.
        - **Research:** turn a broad topic into research questions and a source-search plan.
        - **Productivity:** convert a goal into actionable tasks.
        - **Learning:** request beginner-friendly explanations and examples.

        ### Important limitations
        - The app sends the request and optional context to the Gemini API.
        - The research workflow is a planning aid; it does not independently browse or verify sources.
        - AI output can be inaccurate. Check code, facts, citations, and important decisions.
        - Never submit confidential or sensitive information.
        """
    )
