import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(page_title="Customer Self-Service", page_icon="💬")

st.title("💬 Customer Self-Service Assistant")
st.caption("AI-powered support")

with st.sidebar:
    customer_id = st.text_input("Customer ID", "CUST-001")
    st.info("Secured via API Gateway")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("How can I help you today?")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            payload = {
                "customer_id": customer_id,
                "messages": st.session_state.messages
            }

            response = requests.post(API_URL, json=payload)
            reply = response.json()["reply"]

            st.markdown(reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

if st.button("🧹 Clear Chat"):
    st.session_state.messages = []
    st.rerun()
