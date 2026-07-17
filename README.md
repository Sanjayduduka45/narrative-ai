<div align="center">

# 📖 AI Narrative
### AI-Powered Interactive Visual Novel Generator

Build immersive interactive stories with AI-generated narratives, cinematic artwork, and voice narration.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit" />
  <img src="https://img.shields.io/badge/Groq-LLM-black?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Pollinations-AI-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" />
</p>

</div>

---

# 📚 Overview

**AI Narrative** is an AI-powered interactive visual novel application that creates dynamic stories from a single user prompt.

Unlike traditional story generators, every chapter is accompanied by:

- 🎨 AI-generated illustrations
- 🎙️ Automatic voice narration
- 🎮 Interactive branching choices
- 📖 Continuously evolving storylines

Each decision made by the user influences the next chapter, creating a unique storytelling experience every time.

---

# ✨ Features

## 🤖 AI Story Generation

Generate unique fantasy, mystery, horror, adventure, and sci-fi stories powered by Groq LLM.

---

## 🎨 AI Image Generation

Every scene includes an automatically generated illustration using Pollinations AI.

---

## 🔊 Voice Narration

Each generated story is converted into speech using Google Text-to-Speech (gTTS).

---

## 🎮 Interactive Story Choices

The application generates multiple story paths allowing users to influence the storyline.

---

## ⚡ Real-Time Experience

- Fast story generation
- Instant image rendering
- Smooth Streamlit interface
- Dynamic session management

---

# 🖥️ Application Preview

## Home Screen

> Add screenshot here

```
assets/home.png
```

---

## Generated Story

> Add screenshot here

```
assets/story.png
```

---

## AI Generated Illustration

> Add screenshot here

```
assets/image.png
```

---

# 🛠 Tech Stack

<table>

<tr>
<td align="center">

<img src="https://skillicons.dev/icons?i=python" width="60"/>

Python

</td>

<td align="center">

<img src="https://skillicons.dev/icons?i=streamlit" width="60"/>

Streamlit

</td>

<td align="center">

<img src="https://skillicons.dev/icons?i=git" width="60"/>

Git

</td>

<td align="center">

<img src="https://skillicons.dev/icons?i=github" width="60"/>

GitHub

</td>

</tr>

</table>

---

## AI & APIs

- 🧠 Groq LLM API
- 🎨 Pollinations AI Image Generation
- 🔊 Google Text-to-Speech (gTTS)

---

## Python Libraries

- Streamlit
- OpenAI SDK
- Pillow
- Requests
- python-dotenv
- gTTS

---

# 🏗 Project Architecture

```
AI-Narrative
│
├── app.py
├── .env
├── requirements.txt
│
├── temp
│
└── utils
    ├── __init__.py
    ├── llm.py
    ├── prompts.py
    ├── generate.py
    └── tts.py
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Sanjayduduka45/narrative-ai.git
```

Move into the project

```bash
cd narrative-ai
```

Create virtual environment

```bash
python3 -m venv venv
```

Activate virtual environment

### macOS / Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```
GROQ_API_KEY=YOUR_API_KEY
```

---

# ▶️ Run Application

```bash
streamlit run app.py
```

---

# 🔄 Workflow

```text
User Prompt
      │
      ▼
Groq LLM
      │
      ▼
Story JSON
      │
      ├──────────────► Pollinations AI
      │                     │
      │                     ▼
      │              AI Generated Image
      │
      ├──────────────► gTTS
      │                     │
      │                     ▼
      │                Voice Narration
      │
      ▼
Interactive Story UI
```

---

# 📈 Future Improvements

- Multiple AI models
- Story save/load feature
- Character memory
- Multiplayer storytelling
- PDF story export
- Background music
- User authentication
- Story history
- Cloud deployment

---

# 📂 Repository

**GitHub**

https://github.com/Sanjayduduka45/narrative-ai

---

# 👨‍💻 Author

## Sanjay Duduka

Computer Science Engineering Student

Machine Learning • Data Science • AI Applications

GitHub

https://github.com/Sanjayduduka45

---

# ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.

It motivates future open-source development.

---

<div align="center">

### Made with ❤️ using Python, Streamlit, Groq LLM & Pollinations AI

</div>