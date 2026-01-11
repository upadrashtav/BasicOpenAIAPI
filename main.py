from openai import OpenAI
import os
import json

key_location = "C:\\users\\vmram\\OpenAIApiKey.txt"

with open(key_location,"r") as key_file:
    api_key = key_file.read().strip()

client = OpenAI(api_key=api_key)

# Example #1 - Basic chat completion with gpt-3.5-turbo model

# Set Parameters
model = "gpt-3.5-turbo"
prompt = [
    {"role":"system",
     "content":"You are a Machine Learning Expert.  But, you need to explain the concepts to a fresher"},
     {"role":"user",
      "content":"Can you explain the concept of embeddings including token and positional"}
]

# Create Chat Completion and Invoke API
try:
    print (f'===Example Basic Chat with gpt-3.5-turbo ===')
    response=client.chat.completions.create(
        model=model,
        messages=prompt,
        temperature=0.7,
        max_tokens=200
    )
    print("Model: ",response.model)
    print("Response: ",response)
    print(json.dumps(response.to_dict(), indent=2))
    print("Response", response.choices[0].message)
    print("Response Content: ",response.choices[0].message.content)

except Exception as e:
    print(f"Error: {e}")

