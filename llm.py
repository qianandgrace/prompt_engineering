import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv() # 从 .env 文件加载环境变量
client = OpenAI(
    api_key=os.getenv("LAOZHANG_API_KEY"), # 从环境变量获取 API 密钥
    base_url=os.getenv("LAOZHANG_BASE_URL")
)

# 一个封装 OpenAI Chat 接口的函数，参数为 Prompt，返回对应结果
def get_completion(prompt, model="deepseek-v4-flash"):
    '''
    prompt: 对应的提示词
    model: 调用的模型，默认为 gpt-5.4-nano，也可以选择最新的 gpt-5.4
    '''
    messages = [{"role": "user", "content": prompt}]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0, # 模型输出的温度系数，控制输出的随机程度
    )
    # 调用 OpenAI 的 Chat Completion 接口
    return response.choices[0].message.content


# 一个封装 OpenAI Responses 接口的函数，参数为 Prompt，返回对应结果
def get_response(prompt, model="gpt-5-mini"):
    '''
    prompt: 对应的提示词
    model: 调用的模型，默认为 gpt-5.4-nano，也可以选择最新的 gpt-5.4
    '''
    response = client.responses.create(
        model=model,
        input=prompt,
    )
    # 调用 OpenAI 的 Responses 接口
    return response.output_text

def get_completion_from_messages(messages, model="deepseek-v4-flash", temperature=0):
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature, # 控制模型输出的随机程度
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    # response = client.responses.create(
    # model="gpt-5-mini",
    # input="Hello! How can you help me today?"
    # )
    # print(response.output_text)
    response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": "Hello!"}
    ]
)

    print(response.choices[0].message.content)