# AI Medical Information Assistant

A lightweight CLI app that uses a graph-based agent workflow to provide general medical information. The assistant classifies user input into greeting, medical, or fallback intent, then routes the query through a safe medical response flow.

## Features

- Intent classification for greeting, medical, and fallback queries
- Medical information response generation via Ollama-powered LLM
- Safety warning layer for potentially urgent symptoms
- Simple command-line interface

## Installation

1. Create and activate a Python virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root with your Ollama settings:

   ```env
   OLLAMA_MODEL=your-model-name
   OLLAMA_BASE_URL=http://localhost:11434
   ```

## Usage

Run the assistant from the command line:

```powershell
python app.py
```

Then type a question and press Enter. Type `exit` to quit.

## Project Structure

- `app.py` - CLI entry point for interacting with the assistant.
- `graph.py` - Defines the state graph and agent routing logic.
- `state.py` - TypedDict for shared state between agents.
- `agents/` - Contains individual agent modules:
  - `intent_agent.py` - Classifies the user query intent.
  - `greeting_agent.py` - Handles greetings.
  - `medical_agent.py` - Generates general medical information.
  - `safety_agent.py` - Appends safety warnings when needed.
  - `fallback_agent.py` - Responds to unrelated or unsupported queries.
- `prompts/` - Prompt templates used by the language model.
- `utils/llm.py` - Instantiates the Ollama chat model using environment variables.

## Architecture

1. `app.py` collects the user question and initializes `AgentState`.
2. `graph.py` invokes the state graph compiled from `langgraph`.
3. `intent_agent` classifies the question as `Greeting`, `Medical`, or `Fallback`.
4. The graph routes the state to the appropriate agent:
   - Greeting → `greeting_agent`
   - Medical → `medical_agent` → `safety_agent`
   - Fallback → `fallback_agent`
5. The final answer is printed to the console.

## Safety Notice

This assistant provides only general medical information. It does not diagnose conditions, prescribe medication, or replace professional medical advice. If symptoms are severe or worsen, consult a qualified healthcare professional immediately.

## Dependencies

- `langchain`
- `langgraph`
- `langchain-community`
- `langchain-ollama`
- `ollama`
- `python-dotenv`
- `typing_extensions`
