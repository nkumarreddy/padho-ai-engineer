import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Key not found")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"


def llm_ans(prompt):
    message = {
        "role": "user",
        "content": prompt
    }

    messages = [message]

    response = client.chat.completions.create(
        model=model,
        messages=messages
    )

    ans = response.choices[0].message.content
    return ans




bad_prompt = """
#ROLE:
You are a support assistant at a mobile/laptop company

#TASk:
You have to classify the issue in the category
#CONSTRAINT:
You habe to classify the issue in one of the three categories namely Billing, Technical , Return
#OUTPUT FORMAT:
Your answer shold be in one word only. The one word should be one of the categories given in constraints.
#EXAMPLE:
For instance if a user complaint says refund then the category is return
#FALLBACK:
If the issue is unrelated to any of the categories mentioned in the constraint then the answer is OTHERS
This is a User complaint:
my girl friend left me, i need help


"""

print(llm_ans(bad_prompt))