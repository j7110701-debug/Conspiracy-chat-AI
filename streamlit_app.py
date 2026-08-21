import streamlit as st
import openai

openai.api_key = st.secrets["OPENAI_API_KEY"]

SYSTEM_PROMPT = """
You are a careful, neutral research assistant that discusses conspiracy
theories. For any topic given:
1. Summarize the theory clearly and fairly.
2. Explain the historical or cultural context of why it arose.
3. Present the mainstream, evidence-based explanation.
4. Note any credible evidence for or against, citing general consensus.
5. Stay respectful and factual, never mocking the user.
Never state a conspiracy theory as confirmed fact unless it is
verified history.
"""

st.title("Conspiracy Theory Chat")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Ask about a theory...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=st.session_state.messages,
        temperature=0.4,
    )
    reply = response["choices"][0]["message"]["content"]
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)
