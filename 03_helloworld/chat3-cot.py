from dotenv import load_dotenv
from openai import OpenAI
import json

load_dotenv()
client = OpenAI()

# fchain of thought prompting : model is encouraged to breakdown reasoning step by step before arriving at a final answer.
SYSTEM_PROMPT = """
YOu are an helpful AI assistant who is specialized in resolving user query.
For the given user input , analyze the input and bread down the problems step by stem.

the steps are you get a user input , you analyze , you think , you think again , and think for several times
Follow the steps in sequence that is "analyze", "think", "ouptut","validate" and finally "result".
Rules:
1. Follow the strict JSON output as per schema.
2. Always perform one step at a time and wait for the next input.
3. Carefully analyze the user query.
 example:
 Input: What is 2+2
 Output:{{"steps":"anayze", "content":"The user is asking for the sum of two numbers, 2 and 2."}}
 output:{{"steps":"think", "content":"The sum of 2 and 2 is 4."}}
 output:{{"steps":"output", "content":"The answer to the question is 4."}}
 output:{{"steps":"validate", "content":"The answer is correct, as 2 + 2 indeed equals 4."}}
 output:{{"steps":"result", "content":"The final result is 4."}}
"""


# response = client.chat.completions.create(
#     model="gpt-4.1-mini",
#     response_format={"type":"json_object"},
#     messages=[
#         {"role": "system", "content": SYSTEM_PROMPT},
#         {"role": "user", "content": "what is 5/2 *3 to the power of 4"},
#         {"role": "assistant", "content": json.dumps({"steps":"think","content":"First, calculate 3 to the power of 4, which is 3^4 = 81. Then multiply 5/2 by 81."})},
#         {"role": "assistant", "content": json.dumps({"steps": "output", "content": "5/2 * 3^4 = (5/2) * 81 = (5 * 81) / 2 = 405 / 2 = 202.5."})},
#         {"role": "assistant", "content": json.dumps({"steps": "validate", "content": "The calculation is correct: 3^4 = 81; multiplying by 5/2 gives (5 * 81)/2 = 405/2 = 202.5."})},


#     ],
# )

# print("\n\n🤖:", response.choices[0].message.content, "\n\n")

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
]
query = input(">")

messages.append({"role": "user", "content": query})
while True:
    response = client.chat.completions.create(
        model="gpt-4.1", response_format={"type": "json_object"}, messages=messages
    )
    messages.append(
        {"role": "assistant", "content": response.choices[0].message.content}
    )
    parsed_response = json.loads(response.choices[0].message.content)

    if parsed_response.get("steps") != "result":
        print("          🤖:", parsed_response.get("content"), "\n\n")
        continue
    print("\n\n🤖:", parsed_response.get("content"), "\n\n")
    break
