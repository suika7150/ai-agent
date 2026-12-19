import time
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

for model in ["gemini-3.5-flash-lite", "gemini-3.6-flash", "gemini-3.8-flash"]:    
    start = time.time()
    try:
        resp = client.models.generate_content(
            model=model,
            contents="用一句話自我介紹",
        )
        print(f"{model}：{time.time() - start:.1f} 秒")
        print(resp.text)
    except Exception as e:
        print(f"{model} 失敗：{e}")
print("-" * 20)
