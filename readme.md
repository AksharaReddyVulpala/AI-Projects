# CLI AI Coding Agent

A simple CLI-based AI Coding Agent built with Python that uses a free Gemini model through the OpenAI-compatible API. The agent can plan tasks, execute file system tools, and iteratively solve coding requests by interacting with an LLM.

## Features

* 🤖 AI-powered CLI coding assistant
* 📁 Create directories and files
* ✍️ Read from and write to files
* 🧠 Iterative planning and tool execution
* 🔄 Conversation history for multi-step tasks
* ⚡ Uses Gemini 2.5 Flash via the OpenAI-compatible API

## Project Structure

```text
ai_agent/
├── agent.py
├── llm.py
├── prompts.py
├── schemas.py
├── tools.py
├── requirements.txt
├── .env
└── README.md
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd ai_agent
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root and add the following values:

```env
OPENAI_API_KEY=YOUR_GEMINI_API_KEY
BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
MODEL=gemini-2.5-flash
```

You can generate a free Gemini API key from:

https://aistudio.google.com/

## Run the Agent

Start the CLI agent using:

```bash
python agent.py
```

## Example

```text
You: Create a folder named todo and build a Todo application using HTML, CSS, and JavaScript.
```

The agent will iteratively:

* Create the project directory
* Create the required files
* Write the HTML
* Write the CSS
* Write the JavaScript
* Return a final response when the task is complete

## Technologies Used

* Python
* OpenAI Python SDK
* Google Gemini 2.5 Flash
* Pydantic
* python-dotenv
* OpenAI-Compatible API
