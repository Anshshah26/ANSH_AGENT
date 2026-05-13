from dotenv import load_dotenv
import os

from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7
)

# Prompt Template
prompt = PromptTemplate(
    input_variables=["topic", "target", "audience"],
    template="""
You are an AI assistant optimized to create professional and engaging LinkedIn posts.

Create a LinkedIn post on the topic: {topic}

Target:
{target}

Audience:
{audience}

The post should be:
- Professional
- Engaging
- Concise
- Easy to read
- Include a strong hook and conclusion
"""
)

# User Input
topic = input("Enter Topic: ")
target = input("Enter Target: ")
audience = input("Enter Audience: ")

# Create Final Prompt
final_prompt = prompt.format(
    topic=topic,
    target=target,
    audience=audience
)

print("\nFinal Prompt:\n")
print(final_prompt)

# Generate Response
response = llm.invoke(final_prompt)

# Print Output
print("\nGenerated LinkedIn Post:\n")
print(response.content)