
# 🤖 Gemini AI Chatbot

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini_API-4285F4?logo=google)
![Generative AI](https://img.shields.io/badge/Generative-AI-purple)
![Status](https://img.shields.io/badge/Project-Completed-success)
![GitHub](https://img.shields.io/badge/GitHub-Repository-black?logo=github)

A conversational AI chatbot built using Python and Google's Gemini API. This project demonstrates the integration of Generative AI into an interactive chatbot with conversation history, automatic retry handling, and secure API key management.

---

## 📸 Project Screenshot

![Gemini Chatbot Screenshot](screenshots/chatbot-demo.png)

---

## 🚀 Features

- Interactive AI chatbot using Python
- Google Gemini API integration
- Maintains conversation history during the session
- Automatic retry for temporary server errors (503)
- Secure API key management using environment variables
- Graceful API error handling
- Simple command-line chat interface

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Google Gemini API | Generative AI responses |
| Google GenAI SDK | Gemini API integration |
| python-dotenv | Environment variable management |
| Git | Version control |
| GitHub | Code hosting and documentation |

---

## 📂 Project Structure

```text
gemini-chatbot/
│
├── chatbot.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    └── chatbot-demo.png
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/gemini-chatbot.git
```

### 2. Navigate to Project Directory

```bash
cd gemini-chatbot
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.env` file in the project directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your API key from Google AI Studio:

https://aistudio.google.com/

### 5. Run the Chatbot

```bash
python chatbot.py
```

---

## 💬 Example Conversation

```text
Gemini AI Chatbot Started!
Type 'exit' or 'quit' to stop.

You: What is Python?

AI: Python is a high-level programming language
known for its readability and versatility.

You: Explain Generative AI

AI: Generative AI is a type of artificial
intelligence that can generate new content
such as text, images, and code.

You: exit

Chatbot stopped.
```

---

## 🔐 Security

- API keys are stored in environment variables.
- The `.env` file is excluded from Git using `.gitignore`.
- Never expose your Gemini API key in public repositories.

---

## 🎯 Project Objective

The objective of this project is to understand Generative AI integration, API-based chatbot development, conversational context management, and error handling using Python and Google's Gemini API.

---

## 👨‍💻 Author

Aditya Parida

GitHub: https://github.com/iamadipari

---

⭐ If you find this project useful, consider giving it a star!
