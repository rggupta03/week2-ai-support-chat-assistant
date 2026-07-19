from dotenv import load_dotenv
import os

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

# Load environment variables
load_dotenv()

# Create OpenRouter LLM
llm = ChatOpenAI(
   model="openrouter/free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# Prompt Template
prompt = PromptTemplate(
    input_variables=["question"],
    template="""
You are a professional AI Customer Support Assistant.

Customer Question:
{question}

Provide a polite, helpful and accurate answer.
"""
)

question = "How can I reset my password?"

final_prompt = prompt.format(question=question)

response = llm.invoke(final_prompt)

print(response.content)