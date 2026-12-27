# LangChain Prompt Engineering

A hands-on repository demonstrating prompt engineering techniques using **LangChain, Groq LLMs, and Python**.

This repository contains practical implementations of different prompt templates, chat prompts, and output parsers to understand how to interact with Large Language Models (LLMs).

## 🚀 Technologies Used

- Python
- LangChain
- Groq API
- ChatGroq
- PromptTemplate
- ChatPromptTemplate
- StrOutputParser
- Streamlit
- python-dotenv

## 📂 Project Structure

```text
Prompts/
│
├── prompts.py
├── prompttemplate.py
├── project-structureprompts.py
├── project-app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 📌 Concepts Covered

### 1. PromptTemplate
- Creating reusable prompt templates.
- Using dynamic input variables.
- Formatting prompts with user input.

### 2. ChatPromptTemplate
- Creating structured chat prompts.
- Understanding System and Human messages.
- Passing dynamic variables to chat models.

### 3. Structured Prompts
- Creating prompts with multiple instructions.
- Controlling the format of LLM responses.
- Generating organized and meaningful outputs.

### 4. Output Parsers
- Understanding StrOutputParser.
- Extracting plain text from AIMessage responses.
- Working with LangChain output parsing.

### 5. Practical Project – AI Notes Generator
A Streamlit application that converts long paragraphs into short, easy-to-understand notes using an LLM.

**Features:**
- Paragraph input through Streamlit UI.
- AI-generated notes in 5–6 lines.
- Approximately 20 words per line.
- Important keywords at the end.
- Download generated notes as a text file.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Prompts
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/keys).

### 5. Run Python Examples

```bash
python prompts.py
```

You can also execute the other Python examples individually.

### 6. Run Streamlit Application

```bash
streamlit run project-app.py
```

## 🔐 Security

- API keys are stored in environment variables.
- The `.env` file is excluded using `.gitignore`.
- Never upload API keys or secret credentials to GitHub.

## 🎯 Learning Objective

The main objective of this repository is to develop practical knowledge of LangChain prompt engineering and understand how prompts and output parsers work with LLMs.

## 👨‍💻 Author

Developed as part of my Generative AI and LangChain learning journey.
