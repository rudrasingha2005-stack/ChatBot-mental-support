🩺 Mental Health Support Chatbot (Streamlit + Gemini)

A simple and empathetic Mental Health Support Chatbot built using Streamlit and Google Gemini API.
This chatbot provides supportive responses for common mental and physical health concerns like stress, anxiety, fatigue, headaches, and general wellness.

It is designed as a safe, non-diagnostic companion that encourages self-care and professional help when needed.

✨ Features

💬 Chat-based UI using Streamlit

🧠 Context-aware conversation with Gemini (gemini-2.5-flash-lite)

❤️ Empathetic, supportive responses for mental health topics

🩹 Basic guidance for common symptoms (fever, headache, fatigue, etc.)

🔐 API key stored securely using .env

📜 Persistent chat history during the session

🛠️ Tech Stack

Frontend/UI: Streamlit

LLM: Google Gemini API (google-generativeai)

Environment Management: python-dotenv

Language: Python 3.9+

📂 Project Structure
Mental-Health-Support-Chatbot/
│── app.py                # Main Streamlit app
│── .env                  # API key (not pushed to GitHub)
│── requirements.txt      # Python dependencies
│── README.md             # Project documentation
⚙️ Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/your-username/mental-health-support-chatbot.git
cd mental-health-support-chatbot
2️⃣ Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate   # macOS/Linux
3️⃣ Install dependencies
pip install -r requirements.txt
4️⃣ Add your Gemini API key

Create a .env file in the root directory:

GOOGLE_API_KEY=your_api_key_here

⚠️ Never commit your .env file.

▶️ Run the App
streamlit run app.py

The app will open in your browser at:

http://localhost:8501
🧠 How It Works

Starts a Gemini chat session with empty history

Stores conversation in st.session_state

Detects health-related keywords

Returns:

Empathetic mental health support

Basic wellness suggestions

Encouragement to seek professional care when needed

⚠️ Disclaimer

This chatbot is not a medical professional and does not provide diagnosis or treatment.
It is intended for supportive and educational purposes only.
Always consult a qualified healthcare provider for medical advice.

🚀 Future Improvements

Crisis detection & helpline suggestions

Multilingual support

Mood tracking dashboard

Deployment on Streamlit Cloud

Database for long-term chat history

RAG with verified mental health resources

🤝 Contributing

Pull requests are welcome!
If you’d like to improve responses, UI, or add features, feel free to fork the repo and submit a PR.

📜 License

This project is licensed under the MIT License.
