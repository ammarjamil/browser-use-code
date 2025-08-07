import os
import asyncio
from browser_use import Agent, BrowserSession
from browser_use.llm.google.chat import ChatGoogle  # ✅ Gemini LLM support# from dotenv import load_dotenv
# load_dotenv()
from agents import (
    AsyncOpenAI, OpenAIChatCompletionsModel, Tool, function_tool,
    set_tracing_disabled, enable_verbose_stdout_logging,Runner
)

from openai import OpenAI

# # Optional: for debugging
# enable_verbose_stdout_logging()
# set_tracing_disabled(True)
# print(f"api key is {os.getenv('GOOGLE_API_KEY')}")
# # Step 1: Gemini setup using OpenAI-compatible wrapper
# externalProvider = AsyncOpenAI(
#     api_key=os.getenv('GOOGLE_API_KEY'),  # Gemini API Key
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/"  # Gemini OpenAI-compatible endpoint
# )

# model = OpenAIChatCompletionsModel(
#     model="gemini-2.0-flash",
#     openai_client=externalProvider
# )

def get_chrome_path_windows():
    """
    Automatically find the Chrome executable on a Windows system.
    Checks common locations.
    """
    possible_paths = [
        os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
        os.path.expandvars(r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"),
        os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
    ]
    for path in possible_paths:
        if os.path.exists(path):
            return path
    raise FileNotFoundError("Google Chrome executable not found. Please install Chrome or provide path manually.")
# print(get_chrome_path_windows())

async def run_agent():
    chrome_path = get_chrome_path_windows()
    print(f"Chrome path is : {chrome_path}")
    GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY")  # Set this before running
    base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"

    client = OpenAI(
        api_key=GEMINI_API_KEY,
        base_url=base_url,
    )
    llm_model = ChatGoogle(
        model="gemini-2.0-flash",  # or "gemini-1.5-pro" or "gemini-2.0-pro"
        api_key=os.getenv("GEMINI_API_KEY")  # set this in your environment
    )
    # Set up browser session using detected Chrome path
    browser_session = BrowserSession(
        executable_path=chrome_path,
        user_data_dir=os.path.expandvars(r"%LOCALAPPDATA%\\browseruse\\profiles\\gemini"),
        headless=False
    )

    # Create agent with flight search task
    agent = Agent(
        browser_session=browser_session,
        task="Go to google.com and search what is browser-use and open github repo link of that package then go to docs folder",
        llm=llm_model
    )

    await agent.run()

# Run the agent
asyncio.run(run_agent())