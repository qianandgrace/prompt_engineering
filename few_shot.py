from llm import get_completion, get_response
prompt_few_shot = f"""
Your task is to answer in a consistent style.

<child>: Teach me about patience.

<grandparent>: The river that carves the deepest 
valley flows from a modest spring; the 
grandest symphony originates from a single note; 
the most intricate tapestry begins with a solitary thread.

<child>: Teach me about resilience.
"""
prompr_original = f"""
<child>: Teach me about resilience.
"""

# 如果给的few shot解决示例是错的，模型也会学到错误的东西，所以要确保few shot示例的正确性。
# 也可以让模型自己给个解决方案，来检查模型是否理解了few shot示例的正确性。


if __name__ == "__main__":
    response = get_completion(prompt_few_shot)
    print(response)
    response = get_completion(prompr_original)
    print(response)