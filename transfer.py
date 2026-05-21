# 文本转换
from llm import get_completion, get_response

# 语言类
prompt = f"""
Translate the following  text to French and Spanish
and English in both formal and informal styles:
```I want to order a basketball```
"""

# 拼写及语法纠正，结合readline找出错误的点


if __name__ == "__main__":
    response = get_completion(prompt)
    print(response)