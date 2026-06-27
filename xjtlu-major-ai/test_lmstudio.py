from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio"
)

response = client.chat.completions.create(
    model="qwen/qwen3-14b",
    messages=[
        {"role": "system", "content": "你是一个中文助手。"},
        {"role": "user", "content": "你好，请用一句话说明你已经可以正常工作。"}
    ],
    temperature=0.7
)

print(response.choices[0].message.content)


