# AI Agent using Claude and FastAPI

This project is a small AI agent that uses Anthropic Claude together with a FastAPI server. It has a chat interface plus two simple tools: a time tool (returns the current time) and a calculator tool (evaluates basic expressions). The app runs locally and is easy to deploy to AWS.

### Project files
main.py - FastAPI application entry point
agent.py - core agent logic
claude_client.py - simple client for the Claude API
tool_registry.py - registers available tools
tools/time_tool.py - returns current time
tools/math_tool.py - simple calculator
.env - environment variables (not checked into source control)
requirements.txt - Python dependencies
README.md - this file

### Quick setup
1. Clone the repository and open the project folder.
2. Create and activate a Python virtual environment.
   - Windows: `python -m venv venv` then `venv\Scripts\activate`
   - Linux / Mac: `python3 -m venv venv` then `source venv/bin/activate`
3. Install dependencies with `pip install -r requirements.txt`.
4. Create a `.env` file with your Anthropic API key:
   ANTHROPIC_API_KEY=your_api_key_here

### Run the app
Start the development server with: `uvicorn main:app --reload`.
Open the app at http://127.0.0.1:8000 and the API docs at http://127.0.0.1:8000/docs

### API basics
- Health check: GET / returns a small JSON object like {"status": "running"}.
- Chat: POST /chat with JSON {"message": "Hello"} returns a JSON response from the agent.
- Time tool: send the message "time" to get the current time.
- Calculator tool: send messages like "calc:25*4" to evaluate expressions.

### Deploying
For production, run the app on host 0.0.0.0 and a fixed port. You can use Gunicorn with the Uvicorn worker for a simple production setup. Typical AWS components used with this project are EC2, Nginx, and Route 53.

Ideas for the future
- Add Docker support
- Store chats in PostgreSQL
- Add user authentication
- Add Redis caching
- Integrate retrieval-augmented generation (RAG)
