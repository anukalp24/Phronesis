# # A centralized get_llm() function that returns a LangChain chat model connected to LiteLLM Proxy.


# # So, langchain-openai is the client integration package, while LiteLLM Proxy is your actual gateway server.
# # langchain-openai is a Python package that allows your LangChain application to communicate with LLMs through an OpenAI-compatible API.

import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
load_dotenv(Path(__file__).resolve().parents[1] / ".env")

LITELLM_BASE_URL = os.getenv("LITELLM_BASE_URL")
LITELLM_MASTER_KEY= os.getenv("LITELLM_MASTER_KEY")

# # centeralized llm client
llm = ChatOpenAI(model="crew-ai-model" , base_url=LITELLM_BASE_URL , api_key=LITELLM_MASTER_KEY  , max_retries=0,   # let LiteLLM handle retries, not the client
    timeout=60, )  

# it retuires 2 times default 