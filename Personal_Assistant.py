import streamlit as st
import time
import difflib
import random
from google import genai 

st.header("🚀 Cosmic Assistant - Your Personal AI Chatbot")
st.subheader("🛰️ Transmitting across the galaxy... Ask me anything, Shreyan!")
st.set_page_config(page_title="Cosmic Assistant", page_icon="🚀", layout="centered")

st.sidebar.title("🐙 Navigation Menu")
option = st.sidebar.selectbox("Choose an option", ["Home", "About", "Contact"])

if option == "About":
    st.title("ℹ️ About This App")
    st.markdown("""
    Welcome to my personal Cosmic Assistant! This is a custom-built AI chatbot designed to be your witty, space-themed companion for all things knowledge and fun. 🚀✨
   
    
    ### 🛠️ Built With:
    * **Streamlit:** For the interactive frontend UI.
    """)
    
elif option == "Contact":
    st.title("✉️ Contact Details")
    st.markdown("""
    Have questions, feedback, or feature suggestions? Get in touch!
    
    * **📧 Email:** Shreyan.rao.gv@gmail.com
    * **🐙 GitHub:** [@shreyanraogv-cmyk](https://github.com)
    *  ** 📱: +91 1234567890
    """)

elif option == "Home":
    secure_password = "Cosmic"

st.markdown("""
    <style>
    .stApp {
        background: radial-gradient(circle, #0d1b2a 0%, #010811 100%);
        color: #e0e1dd;
    }
    h1 {
        color: #64dfdf !important;
        text-shadow: 0 0 10px #64dfdf, 0 0 20px #48cae4;
        font-family: 'Courier New', Courier, monospace;
    }
    hr {
        border: 1px solid #72efdd !important;
        box-shadow: 0 0 8px #72efdd;
    }
    .stChatInput textarea {
        background-color: #1b263b !important;
        color: #ffffff !important;
        border: 1px solid #415a77 !important;
    }
    div[data-testid="stChatMessage"]:nth-child(even) {
        background-color: rgba(65, 90, 119, 0.4) !important;
        border: 1px solid #415a77 !important;
        border-radius: 15px;
        box-shadow: 0 0 10px rgba(65, 90, 119, 0.3);
    }
    div[data-testid="stChatMessage"]:nth-child(odd) {
        background-color: rgba(13, 27, 42, 0.6) !important;
        border: 1px solid #72efdd !important;
        border-radius: 15px;
        box-shadow: 0 0 12px rgba(114, 239, 221, 0.2);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🛰️ Cosmic Assistant")
st.caption("🌠 Transmitting across the galaxy... Ask me anything, Shreyan!")
st.write("---")

API_KEY = "YOUR_API_KEY" 

if API_KEY == "YOUR_API_KEY":
    st.warning("⚠️ Please insert your Google Gemini API Key in the code to unlock infinite cosmic knowledge!")

client = genai.Client(api_key=API_KEY)

personal_responses = {
    "Hi": "🛰️ *Beep boop* Connection established! Hello Shreyan! Hope things are stellar at school today! 🚀",
    "Hello": "👋 Greetings, space traveler! Ready to conquer the cosmos today? 🌟",
    "What is my name?": "👤 Rocket telemetry confirms: Your name is Shreyan! 😎",
    "How old am I?": "🎂 You have completed 15 trips around the Sun! 🌍☀️",
    "Am i eligible to vote?": "🚫 Negative, captain! You have a few more orbital cycles until you hit 18. 🗳️",
    "What are my hobbies?": "🏊‍♂️ You love diving into deep waters to visit the aquatic creatures, Martial arts like taekwondo, and 🏀 shooting hoops across the court! ☄️",
    "Which school do I go to?": "🏫 Your current coordinates point to Chirec International School! 🏆",
    "What grade am I in?": "📝 You are cruising through Grade 10. Stay sharp! 🧠",
    "What subjects do I like?": "🧪 Your scanners are locked onto Physics and Economics! Master of the astronomical and financial universe! 🔬",
    "What is my favorite sport?": " Rooted on the mat, but kicking past the stratosphere! ☄️",
    "Do I have exams?": "📚 Grade 10 spotted. Those IGCSEs are approaching like an asteroid belt! You've got the skills to fly right through them! 💪",
    "What is my favorite food?": "🍕 Rations indicate a high preference for pizza or a cosmic bowl of pasta! 🍝",
    "Bye": "👋 Rocket thrusters engaged! Goodbye Shreyan, see you in the next solar system! 🚀"
}

def stream_text(text):
    for word in text.split(" "):
        yield word + " "
        time.sleep(0.03)

if "space_logs" not in st.session_state:
    st.session_state.space_logs = [
        {"role": "assistant", "content": "🛸 SYSTEM READY: Infinite communications matrix online. What knowledge shall we retrieve from the cosmos today, Shreyan? ✨"}
    ]

for log in st.session_state.space_logs:
    with st.chat_message(log["role"]):
        st.markdown(log["content"])

message = st.chat_input("Send a transmission to your bot...")

if message:
    
    with st.chat_message("user"):
        st.markdown(message)
    st.session_state.space_logs.append({"role": "user", "content": message})
        
    with st.chat_message("assistant"):
        
        lowered_msg = message.lower()
        reply_text = ""
        
        possible_matches = list(personal_responses.keys())
        closest_matches = difflib.get_close_matches(message, possible_matches, n=1, cutoff=0.7)
        
        if closest_matches:
            matched_key = closest_matches[0]
            reply_text = personal_responses[matched_key]
            
        elif "intro" in lowered_msg or "self" in lowered_msg:
            reply_text = (
                "✨ **Data Log - Shreyan:** I am a 15-year-old Grade 10 student at Chirec International. "
                "I actively study STEM subjects like Physics and Economics. When off-duty, you will find me "
                "swimming laps 🏊‍♂️ or hitting gravity-defying shots on the basketball court! 🏀"
            )
            
        else:
            try:
                system_instruction = (
                    "You are 'Cosmic Assistant', a witty, space-themed AI assistant built for Shreyan, "
                    "a 15-year-old Grade 10 student. Use space emojis, sci-fi terms, and maintain a cool, "
                    "futuristic tone. Answer any questions accurately, whether they are about science, "
                    "history, math, coding, or general trivia, but always frame them within your cosmic persona."
                )
                
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=message,
                    config={"system_instruction": system_instruction}
                )
                reply_text = response.text
                
            except Exception as e:
                reply_text = f"🛰️ *Static* Connection interrupted! Could not reach the cosmic supercomputer. Error: {str(e)}"
            
        full_response = st.write_stream(stream_text(reply_text))
        
        st.session_state.space_logs.append({"role": "assistant", "content": full_response})
