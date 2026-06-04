# 🚀 Cosmic Assistant — AI Chatbot

A space-themed personal AI chatbot built with **Streamlit** and powered by **Google Gemini**. Cosmic Assistant combines hardcoded personal knowledge with the full intelligence of Gemini 2.5 Flash, all wrapped in a sleek, dark cosmic UI.

---

## ✨ Features

- 🤖 **AI-powered responses** via Google Gemini 2.5 Flash
- 👤 **Personal knowledge base** — answers questions specific to Shreyan (name, age, school, hobbies, etc.)
- 🌠 **Typing animation** — responses stream word by word for a natural feel
- 💾 **Chat history** — conversations are preserved within the session
- 🎨 **Custom space-themed UI** — dark radial background, glowing chat bubbles, cosmic fonts
- 🧭 **Sidebar navigation** — Home, About, and Contact pages

---

## 🖥️ Demo

> Ask things like:
> - *"What is my name?"*
> - *"Which school do I go to?"*
> - *"Explain black holes"*
> - *"Help me with my Physics homework"*

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| [Streamlit](https://streamlit.io) | Frontend UI framework |
| [Google Gemini API](https://ai.google.dev/) | AI language model (gemini-2.5-flash) |
| `difflib` | Fuzzy matching for personal questions |
| Python 3.8+ | Core language |

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/cosmic-assistant.git
cd cosmic-assistant
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get a Google Gemini API Key
- Go to [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
- Create a free API key
- Replace the `API_KEY` value in the code:
```python
API_KEY = "your_api_key_here"
```

> 💡 **Recommended:** Use an environment variable instead of hardcoding your key:
> ```bash
> export GEMINI_API_KEY="your_api_key_here"
> ```
> Then in the code: `API_KEY = os.environ.get("GEMINI_API_KEY")`

### 4. Run the app
```bash
streamlit run app.py
```

The app will open automatically at `http://localhost:8501`

---

## 📁 Project Structure

```
cosmic-assistant/
│
├── app.py               # Main application file
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

---

## 📦 requirements.txt

```
streamlit
google-genai
```

Generate it yourself with:
```bash
pip freeze > requirements.txt
```

---

## 🚀 Deploy Online (Free)

You can host this app for free on **Streamlit Community Cloud** so anyone can use it:

1. Push this project to a GitHub repository
2. Go to [https://share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Add your `GEMINI_API_KEY` as a **Secret** in the Streamlit dashboard
5. Click **Deploy** — you'll get a public link like `yourapp.streamlit.app`

---

## ⚠️ Important Notes

- **Never share your API key publicly.** Remove it from the code before pushing to GitHub and use environment variables or Streamlit Secrets instead.
- The personal responses dictionary is currently hardcoded for Shreyan. You can customize it in `app.py` under the `personal_responses` dictionary.
- Chat history resets when the browser tab is refreshed (session-based only).

---

## 🙋 About the Developer

Built by **Shreyan** — Grade 10 student at Chirec International School, passionate about Physics, Economics, and building cool things with code.

- 📧 Email: Shreyan.rao.gv@gmail.com
- 🐙 GitHub: [@shreyanraogv-cmyk](https://github.com/shreyanraogv-cmyk)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
