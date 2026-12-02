# Set up the career agent

Open PowerShell in this folder and create a Python environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the packages:

```powershell
python -m pip install langchain langchain-openai langchain-tavily python-dotenv requests
```

Create a `.env` file in the same folder as `agent.py` and add your keys:

```env
EXPERIENTIAL_API_KEY=your_experiential_api_key
TAVILY_API_KEY=your_tavily_api_key
RAPIDAPI_KEY=your_rapidapi_key
```

Get an API key from Experiential Labs, a search key from Tavily, and a RapidAPI key with access to the JSearch API. Keep `.env` private and out of Git.

Run the agent:

```powershell
python agent.py
```

Enter your questions at the `You:` prompt. The agent remembers the conversation while the script is running. Type `exit` or `quit` to stop.

