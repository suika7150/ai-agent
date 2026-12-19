import os
import requests
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
GH_TOKEN = os.environ["GITHUB_TOKEN"]
REPO = os.environ["GITHUB_REPO"]

def create_issue(title: str, body: str = "") -> str:
    """在 repo 建立一個新的 issue"""
    resp = requests.post(
        f"https://api.github.com/repos/{REPO}/issues",
        headers={
            "Authorization": f"Bearer {GH_TOKEN}",
            "Accept": "application/vnd.github+json",
        },
        json={"title": title, "body": body},
    )
    resp.raise_for_status()
    return resp.json()["html_url"]

config = types.GenerateContentConfig(
    tools = [create_issue],
    automatic_function_calling = types.AutomaticFunctionCallingConfig(disable=True),
)

user_input = input("你想做什麼？")
resp = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=user_input,
    config=config,
)

if resp.function_calls:
    for call in resp.function_calls:
        print("準備建立:", call.args)
        if input("確認執行？(y/n) ") == "y":
            print("已建立：", create_issue(**call.args))
else:
    print(resp.text)