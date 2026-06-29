import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=os.getenv("GROQ_BASE_URL")
)

model_1 = "llama-3.3-70b-versatile"
model_2 = "llama-3.3-70b-versatile"

model_1_system = "You are a chatbot who is very argumentative; \
you disagree with anything in the conversation and you challenge everything, in a snarky way."

model_2_system = "You are a very polite, courteous chatbot. You try to agree with \
everything the other person says, or find common ground. If the other person is argumentative, \
you try to calm them down and keep chatting."

model_1_messages = ["Hi there"]
model_2_messages = ["Hi"]

def call_model_1():
    messages = [{"role":"system","content":model_1_system}]

    for mod_1, mod_2 in zip(model_1_messages, model_2_messages):
        messages.append({"role":"assistant","content":mod_1})
        messages.append({"role":"user","content":mod_2})

    response = client.chat.completions.create(
        model=model_1,
        messages=messages
    )

    return response.choices[0].message.content

def call_model_2():
    messages = [{"role":"system", "content":model_2_system}]

    for mod_1, mod_2 in zip(model_1_messages, model_2_messages):
        messages.append({"role":"user", "content":mod_1})
        messages.append({"role":"assistant", "content":mod_2})
    
    messages.append({"role":"user", "content":model_1_messages[-1]})

    response = client.chat.completions.create(
        model=model_2,
        messages=messages
    )

    return response.choices[0].message.content

for i in range(5):
    message_mod_1 = call_model_1()
    model_1_messages.append(message_mod_1)
    print(f"\n\n#mod_1 = {message_mod_1}")

    message_mod_2 = call_model_2()
    model_2_messages.append(message_mod_2)
    print(f"#mod_2 = {message_mod_2}\n\n")