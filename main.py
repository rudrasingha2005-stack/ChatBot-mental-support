
import os
import streamlit as st
from dotenv import load_dotenv
from google.genai import Client

load_dotenv()

st.set_page_config(page_title="Mental Health Chatbot", page_icon="🧠")

client = Client(api_key=os.getenv("GOOGLE_API_KEY"))

SYSTEM_PROMPT = """You are a compassionate mental health support chatbot.
Respond with empathy, care, and helpful guidance.
Always recommend professional help for serious concerns."""

# ✅ Personalized keyword-based messages from your original code
def get_personalized_response(user_input):
    health_keywords = [
        'fever', 'pain', 'headache', 'stress', 'anxiety',
        'fatigue', 'sick', 'depressed', 'mental health'
    ]
    text = user_input.lower()

    if any(keyword in text for keyword in health_keywords):
        if "stress" in text or "anxiety" in text:
            return (
                "I'm really sorry you're feeling this way. It's important to take time for yourself. "
                "Breathing exercises, mindfulness, and talking to someone you trust can help ease stress. "
                "If you feel like you need professional help, don't hesitate to reach out to a therapist or counselor."
            )
        elif "fever" in text or "pain" in text:
            return (
                "It sounds like you're not feeling well. It's important to stay hydrated and rest. "
                "If symptoms persist, please see a healthcare provider to get a proper diagnosis."
            )
        elif "headache" in text:
            return (
                "Headaches can be tough. Try drinking water, resting in a quiet, dark room, "
                "and applying a cold compress to your forehead. "
                "If headaches continue or worsen, consider seeing a doctor."
            )
        elif "fatigue" in text:
            return (
                "Fatigue can be caused by many things. Be sure to get enough sleep, eat nutritious foods, "
                "and manage stress. If you're feeling persistently tired, it might help to consult a "
                "doctor to rule out any underlying conditions."
            )
        else:
            return (
                "It's really important to listen to your body. If you're experiencing discomfort or "
                "health concerns, I encourage you to reach out to a healthcare provider for personalized care."
            )
    else:
        return None  # No keyword match → fall through to AI response


if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("🧠 Mental Health Support Chatbot")

# ✅ STEP 1: Display all existing messages first
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ✅ STEP 2: Get new user input
user_input = st.chat_input("How are you feeling today?")

if user_input:
    # ✅ STEP 3: Show user message immediately
    with st.chat_message("user"):
        st.markdown(user_input)

    # ✅ STEP 4: Save user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    # ✅ STEP 5: Check for personalized keyword response first
    personalized = get_personalized_response(user_input)

    with st.chat_message("assistant"):
        if personalized:
            # Use your custom hardcoded response
            reply = personalized
            st.markdown(reply)
        else:
            # Fall back to Gemini AI for everything else
            with st.spinner("Thinking..."):
                context = SYSTEM_PROMPT + "\n\n"
                for msg in st.session_state.messages:
                    context += f"{msg['role']}: {msg['content']}\n"

                response = client.models.generate_content(
                    model="gemini-2.5-flash-lite",
                    contents=context
                )
                reply = response.text
            st.markdown(reply)

    # ✅ STEP 6: Save assistant reply
    st.session_state.messages.append({"role": "assistant", "content": reply})