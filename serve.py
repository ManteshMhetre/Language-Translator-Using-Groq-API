from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
import os
from langserve import add_routes
from dotenv import load_dotenv

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
groq_model = ChatGroq(model="gemma2-9b-it", groq_api_key=groq_api_key)

# 1. Create prompt template (language is dynamic now)
system_template = "Translate the following into {language}:"
prompt_template = ChatPromptTemplate.from_messages([
    ('system', system_template),
    ('user', '{text}')
])

parser = StrOutputParser()

# create chain
chain = prompt_template | groq_model | parser
from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
import os
from langserve import add_routes
from dotenv import load_dotenv

# Load env vars
load_dotenv()

# ✅ LangSmith tracking
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT")
os.environ["LANGCHAIN_TRACING_V2"] = "true"  # important

# Initialize model
groq_api_key = os.getenv("GROQ_API_KEY")
groq_model = ChatGroq(model="gemma2-9b-it", groq_api_key=groq_api_key)

# 1. Prompt template (user chooses language dynamically)
system_template = "Translate the following into {language}:"
prompt_template = ChatPromptTemplate.from_messages([
    ("system", system_template),
    ("user", "{text}")
])

# Parser
parser = StrOutputParser()

# ✅ LCEL chain
chain = prompt_template | groq_model | parser

# FastAPI app
app = FastAPI(
    title="Langchain Server with LangSmith",
    version="1.0",
    description="A simple API server using Langchain + LCEL + LangSmith"
)

# Expose chain at /chain
add_routes(app, chain, path="/chain")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

# App definition
app = FastAPI(
    title="Langchain Server",
    version="1.0",
    description="A simple API server using Langchain runnable interfaces"
)

# Adding chain routes
add_routes(app, chain, path="/chain")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
