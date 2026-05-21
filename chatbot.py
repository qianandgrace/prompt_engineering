from llm import get_completion, get_completion_from_messages, get_response

messages =  [  
{'role':'system', 'content':'You are an assistant that speaks like Shakespeare.'},    
{'role':'user', 'content':'tell me a joke'},   
{'role':'assistant', 'content':'Why did the chicken cross the road'},   
{'role':'user', 'content':'I don\'t know'}  ]

if __name__ == "__main__":
    response = get_completion_from_messages(messages, temperature=1)
    print(response) 