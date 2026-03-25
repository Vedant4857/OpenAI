from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI()

messages = [
  {"role":"system","content":"You are an AI assisstent and will only assist on coding realted question no other queries should be entertained"}
]

while True:
  user_input = input("Enter you coding doubt:")

  if user_input.lower() == "exit":
    break

  messages.append({"role":"user","content":user_input})

  response = client.chat.completions.create(
    model = "gpt-5-nano",
    messages = messages
  )

  reply = response.choices[0].message.content
  print("AI:",reply)

  messages.append({"role":"assistant","content":reply})
