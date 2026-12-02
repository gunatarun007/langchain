import os
import json
import requests
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.messages import SystemMessage, HumanMessage
from langchain_tavily import TavilySearch
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver



load_dotenv()



tavily_api_key = os.getenv("TAVILY_API_KEY")
skill_demand_tool = TavilySearch(
    max_results=5,
    search_depth="advanced",
    tavily_api_key=tavily_api_key
)

# result = skill_demand_tool.invoke({
#     "query": "Gen AI skills demand in 2026"
# })
# print(result)


# Job search tool using RapidAPI
@tool
def search_jobs(skill: str, location: str) -> str:
    """Search for jobs based on skill and location."""

    print(f"Calling search_jobs tool, for {skill} and {location}")

    rapidapi_key = os.getenv("RAPIDAPI_KEY")
    url = "https://jsearch.p.rapidapi.com/search-v2"
    headers = {
        "X-RapidAPI-Key": rapidapi_key,
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
    }
    querystring = {
        "query": f"{skill} jobs in {location}",
        "num_pages": "1",
        "country": "in",
        "employment_types": "INTERN,FULLTIME",
        "job_requirements": "no_experience,under_3_years_experience",
    }

    response = requests.get(url, headers=headers, params=querystring)
    response.raise_for_status()
    data = response.json()
    jobs = data.get("data", {}).get("jobs", [])

    result = []
    for job in jobs:
        result.append({
            "title": job.get("job_title"),
            "company": job.get("employer_name"),
            "location": job.get("job_city"),
            "apply_link": job.get("job_apply_link")
        })
    return json.dumps(result)

# Initialize the chat model
experiential_api_key = os.getenv("EXPERIENTIAL_API_KEY")
if not experiential_api_key:
    raise ValueError("Set EXPERIENTIAL_API_KEY in your .env file.")

model = ChatOpenAI(
    model="deepseek-v4.1-flash",
    base_url="https://api.experientiallabs.ai/v1",
    api_key=experiential_api_key,
)

checkpointer = InMemorySaver()

# Createing an agent
agent = create_agent(
    model=model,
    tools=[skill_demand_tool, search_jobs],
    checkpointer=checkpointer,
    system_prompt = """You are a Skill-to-Career Mapping assistant that helps students
                   understand skill demand and find matching job opportunities.

                    You have access to these tools:
                    - skill_demand_tool: Search for industry demand, insights, and career trends
                    - search_jobs: Find actual job listings requiring specific skills

                    Help the student by researching the skill they ask about and finding relevant
                    opportunities.

                    Present results in a clean, readable format with clear sections and proper spacing.
                    Include all job details with apply links. Don't use markdown format.""",
)

config = {"configurable": {"thread_id": "1"}}

while True:
    try:
        user_query = input("You: ").strip()
    except (EOFError, KeyboardInterrupt):
        print()
        break
    if user_query.lower() in {"exit", "quit"}:
        break
    if not user_query:
        continue
    response = agent.invoke(
        {"messages": [HumanMessage(content=user_query)]},
        config=config,
    )
    print(response["messages"][-1].text)


