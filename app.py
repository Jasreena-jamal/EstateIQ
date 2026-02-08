import streamlit as st
from estate_agent import ask_gemini


st.set_page_config(page_title="EstateIQ")
st.title("EstateIQ - Real Estate AI Agent")
st.write("Ask any question about Dubai properties, and EstateIQ will answer like a real estate agent!")


user_question = st.text_input("Type your question here:")

if user_question:
    with st.spinner("EstateIQ is thinking..."):
        try:
            answer = ask_gemini(user_question)
            st.subheader("EstateIQ says:")
            st.write(answer)
        except Exception as e:
            st.error(f"Oops! Something went wrong: {e}")
