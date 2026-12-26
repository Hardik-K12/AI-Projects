import os
import requests
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"
system_prompt = "You are a friendly study buddy for engineering students. Keep answers short and simple. If you are not sure, say so."
history = []

while True:
    question = input("You: ")
    if question == "quit":
        break
    if question.strip() == "":
        print("Please type something.")
        continue
    history.append({"role": "user", "parts": [{"text": question}]})
    body = {"system_instruction": {"parts": [{"text": system_prompt}]}, "contents": history}
    try:
        response = requests.post(url, headers={"x-goog-api-key": key}, json=body, timeout=30)
    except requests.exceptions.RequestException:
        print("Network problem. Check your internet and try again.")
        history.pop()
        continue
    if response.status_code in (400, 403):
        print("Request rejected. Most likely your API key is wrong. Check the .env file.")
        history.pop()
        continue
    if response.status_code != 200:
        print("Server problem:", response.status_code)
        print(response.text)
        history.pop()
        continue
    answer = response.json()["candidates"][0]["content"]["parts"][0]["text"]
    print("Bot:", answer)
    history.append({"role": "model", "parts": [{"text": answer}]})