import os
from dotenv import load_dotenv
from litellm import completion

load_dotenv()

prompt = [{"role":"user", "content":"what is al gor?"}]

def main_llm():
    response = completion(
        model="gemini/gemini-2.5-flash", messages=prompt
    )

    reply = response.choices[0].message.content
    prompt_tokens = response.usage.prompt_tokens
    completion_tokens = response.usage.completion_tokens
    total_tokens = response.usage.total_tokens
    total_cost = f"{response._hidden_params["response_cost"] * 100:.4f} cents" 
    
    res = {
        "reply":reply,
        "prompt_tokens":prompt_tokens,
        "completion_tokens":completion_tokens,
        "total_tokens":total_tokens,
        "total_cost":total_cost
    }

    return res


question = "Which city did Odysseus sack before beginning his journey home?"

question_prompt = [{"role":"user", "content":question}]

# 1. Load the massive context
with open('odysseus.txt', "r") as file:
    ody = file.read()

# Multiply it to clear the threshold (~6,800 tokens)
large_context = ody * 4 

# 2. Put the massive static context FIRST, and append your questions
def ask_question(question_text):
    # Constructing prompt: Context first, then the question
    prompt_content = f"Context:\n{large_context}\n\nQuestion: {question_text}"
    
    messages = [{"role": "user", "content": prompt_content}]
    
    response = completion(
        model="gemini/gemini-2.5-flash-lite",
        messages=messages
    )
    
    # Check for prompt token details safely
    prompt_details = getattr(response.usage, "prompt_tokens_details", None)
    cached = getattr(prompt_details, "cached_tokens", None) if prompt_details else None

    return {
        "question": question_text,
        "input_tokens": response.usage.prompt_tokens,
        "cached_tokens": cached,
        "reply": response.choices[0].message.content[:60] + "..." # Truncated for readability
    }

# 3. Fire back-to-back calls in the SAME script run
print("--- Call 1 (Should seed the cache) ---")
print(ask_question("Which city did Odysseus sack before beginning his journey home?"))

print("\n--- Call 2 (Should hit the cache) ---")
print(ask_question("Which city did Odysseus sack before beginning his journey home?"))