import os
from dotenv import load_dotenv
import requests
from pprint import  pprint

load_dotenv()

# url = "https://api.openai.com/v1/responses"
# api_key = os.getenv("OPENAI_API_KEY")
# headers = {
#     "Authorization": f"Bearer {api_key}",
#     "Content-Type": "application/json"
# }

# data = {
#     "model": "gpt-4o-mini",
#     "input": "Tell me a three sentence bedtime story about a unicorn."
# }

# response = requests.post(url, headers=headers, json=data)

# # pprint(response.json())

# result = response.json()
# print(result['output'][0]['content'][0]['text'])

# ---------------------------------------------------------
# import requests
# from pprint import pprint

url = "https://api.openai.com/v1/conversations"
api_key = os.getenv("OPENAI_API_KEY")
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

create_data = {
    "metadata": {
        "topic": "demo chat"
    }
}

create_res = requests.post(url, headers=headers, json=create_data)
conv = create_res.json()

conv_id = conv["id"]
print("Conversation ID:", conv_id)

response=requests.post(
    url="https://api.openai.com/v1/responses",
    headers=headers,
    json={
        "model":"gpt-4o-mini",
        "input":"what is js in short answer?",
        "conversation":conv_id
    }
)

# pprint(response.json())
print(response.json()['output'][0]['content'][0]['text'])
print("--------------------------------------------------")
response2=requests.post(
    url="https://api.openai.com/v1/responses",
    headers=headers,
    json={
        "model":"gpt-4o-mini",
        "input":"ok ,give me an example?",
        "conversation":conv_id
    }
)


# pprint(response2.json())
print(response2.json()['output'][0]['content'][0]['text'])


# -------------------------------------------------------------------------
# import os
# import requests
# from pprint import pprint

# url = "https://api.openai.com/v1/conversations"
# api_key = os.getenv("OPENAI_API_KEY")
# headers = {
#     "Authorization": f"Bearer {api_key}",
#     "Content-Type": "application/json"
# }

# create_data = {
#     "metadata": {
#         "topic": "demo chat"
#     }
# }

# create_res = requests.post(url, headers=headers, json=create_data)
# conv = create_res.json()

# conv_id = conv["id"]
# print("Conversation ID:", conv_id)
# print("--------------------------------------------------")
# print("Type 'exit' to end the conversation.")

# while True:
#     user_input = input("You: ")
#     if user_input.lower() == "exit":
#         print("Ending the conversation. Goodbye!")
#         break
#     response=requests.post(
#         url="https://api.openai.com/v1/responses",
#         headers=headers,
#         json={
#             "model":"gpt-4o-mini",
#             "input":user_input,
#             "conversation":conv_id
#         }
#     )
#     print("AI:", response.json()['output'][0]['content'][0]['text'])
#     print("--------------------------------------------------")
