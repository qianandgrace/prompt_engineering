from llm import get_completion, get_response  

# 编写清晰，具体的指令
## 使用分隔符清晰的表示输入的不同部分
text = f"""
You should express what you want a model to do by  
providing instructions that are as clear and  
specific as you can possibly make them.  
This will guide the model towards the desired output,  
and reduce the chances of receiving irrelevant  
or incorrect responses. Don't confuse writing a  
clear prompt with writing a short prompt.  
In many cases, longer prompts provide more clarity  
and context for the model, which can lead to  
more detailed and relevant outputs.
"""
cn_text =  f"""
您应该提供尽可能清晰、具体的指示，以表达您希望模型执行的任务。
这将引导模型朝向所需的输出，并降低收到无关或不正确响应的可能性。
不要将写清晰的提示词与写简短的提示词混淆。
在许多情况下，更长的提示词可以为模型提供更多的清晰度和上下文信息，从而导致更详细和相关的输出。
"""

prompt = f"""
Summarize the text delimited by triple backticks  
into a single sentence.
```{text}```
"""
cn_prompt = f"""
把用三个反引号括起来的文本总结成一句话。
```{cn_text}```
"""


if __name__ == "__main__":
    response = get_response(cn_prompt)
    print(response)