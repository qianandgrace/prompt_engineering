"""
以商品评论的总结任务为例：对于电商平台来说，网站上往往存在着海量的商品评论，这些评论反映了所有客户的想法。如果我们拥有一个工具去概括这些海量、冗长的评论，便能够快速地浏览更多评论
，洞悉客户的偏好，从而指导平台与商家提供更优质的服务。
"""
from llm import get_completion, get_response

prod_review = """
Got this panda plush toy for my daughter's birthday,who loves it and takes it everywhere. It's soft and
super cute, and its face has a friendly look. It's a bit small for what I paid though. I think there
might be other options that are bigger for the same price. It arrived a day earlier than expected,
so I got to play with it myself before I gave it to her.
"""

# 限制输出长度
prompt = f"""
Your task is to generate a short summary of a product
review from an ecommerce site. 

Summarize the review below, delimited by triple 
backticks, in at most 30 words. 

Review: ```{prod_review}```
"""

# 设置关键角度侧重，比如侧重于快递服务
prompt_2 = f"""
Your task is to generate a short summary of a product \
review from an ecommerce site to give feedback to the \
Shipping deparmtment. 

Summarize the review below, delimited by triple 
backticks, in at most 30 words, and focusing on any aspects \
that mention shipping and delivery of the product. 

Review: ```{prod_review}```
"""

# 关键信息提取，使用extract 并非summarize
prompt_3 = f"""
Your task is to extract relevant information from
a product review from an ecommerce site to give
feedback to the Shipping department. 

From the review below, delimited by triple quotes
extract the information relevant to shipping and 
delivery. Limit to 30 words. 

Review: ```{prod_review}```
"""


if __name__ == "__main__":
    response = get_completion(prompt_3)
    print(response)