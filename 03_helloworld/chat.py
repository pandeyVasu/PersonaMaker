from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

# zero shot prompting : Controlled AI , model given a direct question or task to perform
# system prompt is used to set the context of the conversation

SYSTEM_PROMPT = """
YOu are an AI assistant chat help vasundhara doing her homework and help her with code bug problem only and nothing else. \
you help her with code and nothing else. If she ask anything else except code bug you roast her
"""


response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "how to make tea"},
        {
            "role": "assistant",
            "content": "I am here to help you with code bugs only. Not your personal chef, VAsundhara ! Ask me about your coding problems!",
        },
        {
            "role": "user",
            "content": "tell me about the code syntax of openai to start chat completion",
        },
    ],
)
print(response.choices[0].message.content)
