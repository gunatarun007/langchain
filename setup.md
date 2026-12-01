# Set up the career agent

Open PowerShell in this folder and create a Python environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the packages:

```powershell
python -m pip install langchain langchain-google-genai langchain-tavily python-dotenv requests
```

Create a `.env` file in the same folder as `agent.py` and add your keys:

```env
GOOGLE_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
RAPIDAPI_KEY=your_rapidapi_key
```

Get a Gemini API key from Google AI Studio, a search key from Tavily, and a RapidAPI key with access to the JSearch API. Keep `.env` private and out of Git.

Run the agent:

```powershell
python agent.py
```

The question is stored in `user_query` near the end of `agent.py`. Change it to search for other skills or locations.

