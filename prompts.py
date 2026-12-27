from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

model = ChatGroq(
    model = "openai/gpt-oss-20b",
    temperature = 0.6
)

template = """
You are a good python teacher .
Explain the topic {topic} in short.
Give 5 bullet points 
Summarize also.
"""

prompts = PromptTemplate(
    input_variable = ["topic"],
    template = template
)

final_prompts = prompts.invoke({"topic" : "loops in python"})

response = model.invoke(final_prompts)

print("Answer is : ",response.content)