
# 🤖 Gemini AI Chatbot

A conversational AI chatbot built using Python and Google's Gemini API. This project demonstrates how to integrate a Generative AI model into a simple interactive chatbot with conversation history and automatic error handling.

## 📸 Screenshots

### Chatbot in Action
![Gemini Chatbot](screenshots/chatbot-demo.png)

## 🚀 Features

- Interactive chatbot using Python
- Google Gemini API integration
- Maintains conversation history during the session
- Automatic retry for temporary server errors (503)
- Secure API key management using environment variables
- Handles API errors gracefully

## 🛠️ Technologies Used

- Python 3.12
- Google Gemini API
- Google GenAI SDK
- python-dotenv
- Git & GitHub

## 📂 Project Structure

```text
gemini-chatbot/
├── chatbot.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
    └── chatbot-demo.png
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/gemini-chatbot.git
cd gemini-chatbot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

### 4. Run the chatbot

```bash
python chatbot.py
```

## 💬 Example

```text
You: What is Python?
AI: Python is a high-level programming language...

You: Explain Generative AI
AI: Generative AI is a type of artificial intelligence...

You: exit
```

## 🔐 Security

API keys are stored in environment variables and excluded from Git using `.gitignore`.

## 👨‍💻 Author

Aditya Parida

GitHub: https://github.com/iamadipari
