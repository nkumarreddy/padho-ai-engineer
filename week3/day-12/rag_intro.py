
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API KEY NOT FOUND")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"


#step 1
knowledge_base={
    "age":"the age of Naveen is 22 years",
    "networth":"the net worth of Naveen id 2000"
}

#step 2 retreival
def retreive_info(question):
    question=question.lower()
    if "age" in question:
        return knowledge_base["age"]
    elif "networth" in question:
        return knowledge_base["networth"]
    else:
        return None



def ask_llm(question):
    context=retreive_info(question)
    sys_prompt = f"""answer in one line only. Answer only based on this context do not hallucinate.context:{context}"""

    system_message = {
        "role": "system",
        "content": sys_prompt
    }

    message = {
        "role": "user",
        "content": question
    }

    messages = [system_message, message]

    response = client.chat.completions.create(
        model=model,
        messages=messages
    )

    answer = response.choices[0].message.content

    return answer


question = "What is Navieen age"

print(ask_llm(question))
