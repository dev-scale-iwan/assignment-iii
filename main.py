from openai import OpenAI
from dotenv import load_dotenv
import os


load_dotenv()


client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"), base_url="https://openrouter.ai/api/v1")

res = client.chat.completions.create(
    model="google/gemini-3-flash-preview",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
)


result = res.choices[0].message.content
print(result)
# def main():
#     print("Hello from learn-ai!")


# if __name__ == "__main__":
#     main()
