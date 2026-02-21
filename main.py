from openai import OpenAI
from dotenv import load_dotenv
import os


load_dotenv()


client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"), base_url="https://openrouter.ai/api/v1")

res = client.chat.completions.create(
    model="qwen/qwen3-vl-30b-a3b-thinking",
    messages=[
        {"role": "system", "content": "Always answer by trending stocks in IDX"},
        {"role": "user", "content": "Give me 3 stocks IDX with potential growth in the next 6 months"},
    ],
    extra_body={"reasoning": {"enabled": True}}
)


result = res.choices[0].message.content
print(result)
# def main():
#     print("Hello from learn-ai!")


# if __name__ == "__main__":
#     main()
