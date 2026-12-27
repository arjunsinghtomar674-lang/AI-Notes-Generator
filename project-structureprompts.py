from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = ChatGroq(
    model = "openai/gpt-oss-20b",
    temperature = 0.6
)

parser = StrOutputParser()

prompts = ChatPromptTemplate.from_messages([
    (
        "system", """
You are a teacher that makes notes from the pararaph.

Instruction :
-the one line is in 20 words
-make 5 to 6 lines from one paragraph and all lines are seperate and atleast one line gap between two lines
-in last give me 2 or 3 important words
"""
    ),(
        "human","""
topic : {topic}"""
    )
])


para = input("enter you paragraph : ")

final_prompt = prompts.invoke({
    "topic" : para
})

response = model.invoke(final_prompt)

final_output = parser.invoke(response)

print("\n\nAnswer is : ",final_output)