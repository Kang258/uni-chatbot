from dotenv import load_dotenv
import os
import streamlit as st
import google.generativeai as genai

load_dotenv()
API_KEY = os.getenv("GENAI_API_KEY") or st.secrets.get("GENAI_API_KEY")
if not API_KEY:
    st.error("GENAI_API_KEY is missing. Add it to .env (local) or Streamlit Secrets (cloud).")
    st.stop()

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("models/gemini-1.5-flash")
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("models/gemini-1.5-flash")

st.set_page_config(page_title="Uni Chatbot", page_icon="🎓", layout="centered")
st.title("🎓 University Life Chatbot")
st.write("Ask me anything about university life!")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

def rule_based_response(user_input):
    user_input = user_input.lower()

    if "library" in user_input:
        return "📚 The library is located beside Block H. It opens from 8AM to 9PM on weekdays."
    elif "exam" in user_input or "register" in user_input:
        return "📝 You can register for exams through the UTAR portal under 'Academics > Exam Registration'."
    elif "canteen" in user_input or "food" in user_input:
        return "🍲 The main canteen is located at Block K. It offers halal, vegetarian, and many other options."
    elif "field" in user_input or "football" in user_input:
        return "🏃‍➡️ The field is to the left after the main gate."
    elif "internet" in user_input or "wifi" in user_input:
        return "🛜 Yes, Wi-Fi is available. You just need to connect to 'UTAR WIFI' and log in with your student ID and password."
    elif "hi" in user_input or "hello" in user_input:
        return "👋 Hi there! How can I help you today?"
    else:
        return None  

user_input = st.text_input("Type your question:")

if st.button("Ask"):
    if user_input.strip() != "":
        response = rule_based_response(user_input)

        if response is None:
            try:
                gemini_response = model.generate_content(user_input)
                response = gemini_response.text
            except Exception as e:
                response = f"⚠️ Gemini API error: {e}"

        st.session_state.chat_history.append(("You", user_input))
        st.session_state.chat_history.append(("Bot", response))

st.subheader("💬 Conversation History")
for speaker, message in st.session_state.chat_history:
    if speaker == "You":
        st.markdown(f"**🧑 {speaker}:** {message}")
    else:
        st.markdown(f"**🤖 {speaker}:** {message}")
