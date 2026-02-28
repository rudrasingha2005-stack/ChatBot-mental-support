import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as gen_ai

# Load environment variables from .env file
load_dotenv()

# Set Streamlit page configuration
st.set_page_config(
    page_title="Health Support Chatbot",
    page_icon="🩺",  # Medical-related icon
    layout="centered"
)

# Get API key from environment
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
gen_ai.configure(api_key=GOOGLE_API_KEY)

# Initialize the Generative Model (ensure model ID is correct)
model = gen_ai.GenerativeModel("gemini-2.5-flash-lite")


# Helper function to map role (model or user)
def map_role(role):
    return "assistant" if role == "model" else role


# Start or continue chat session
if "chat_session" not in st.session_state:
    st.session_state.chat_session = model.start_chat(history=[])

# Title of the page
st.title(" Mental Health Support Chatbot")

# Display previous chat messages from history
for message in st.session_state.chat_session.history:
    with st.chat_message(map_role(message.role)):
        st.markdown(message.parts[0].text)

# User input for new message
user_input = st.chat_input("How can I assist you with your health concerns today?")

if user_input:
    st.chat_message("User").markdown(user_input)  # Display user's message

    # Define health-related keywords
    health_keywords = ['fever', 'pain', 'headache', 'stress', 'anxiety', 'fatigue', 'sick', 'depressed',
                       'mental health']
    response = st.session_state.chat_session.send_message(user_input)  # Get response from AI

    # If the input contains health-related keywords, give specific responses
    if any(keyword in user_input.lower() for keyword in health_keywords):
        # Supportive and empathetic response based on health-related keywords
        if "stress" in user_input.lower() or "anxiety" in user_input.lower():
            response_text = (
                "I'm really sorry you're feeling this way. It's important to take time for yourself. "
                "Breathing exercises, mindfulness, and talking to someone you trust can help ease stress. "
                "If you feel like you need professional help, don't hesitate to reach out to a therapist or counselor."
            )
        elif "fever" in user_input.lower() or "pain" in user_input.lower():
            response_text = (
                "It sounds like you're not feeling well. It's important to stay hydrated and rest. "
                "If symptoms persist, please see a healthcare provider to get a proper diagnosis."
            )
        elif "headache" in user_input.lower():
            response_text = (
                "Headaches can be tough. Try drinking water, resting in a quiet, dark room, and applying a cold compress to your forehead. "
                "If headaches continue or worsen, consider seeing a doctor."
            )
        elif "fatigue" in user_input.lower():
            response_text = (
                "Fatigue can be caused by many things. Be sure to get enough sleep, eat nutritious foods, and manage stress. "
                "If you're feeling persistently tired, it might help to consult a doctor to rule out any underlying conditions."
            )
        else:
            response_text = (
                "It's really important to listen to your body. If you're experiencing discomfort or health concerns, "
                "I encourage you to reach out to a healthcare provider for personalized care."
            )
    else:
        # General supportive response if no health-related keywords
        response_text = (
            "I'm here to help. If you're facing any health issues or emotional concerns, feel free to share them, "
            "and I'll provide the best guidance I can."
        )

    # Display assistant's empathetic response
    with st.chat_message("assistant"):
        st.markdown(response_text)


