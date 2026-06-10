from openai import OpenAI
from dotenv import load_dotenv
import os
#load env
load_dotenv(verbose=True)
#read api key
api_key = os.getenv("API_KEY")
# print("Type 'exit' to quit.\n")
# while True:
#     question = input("ASK AI: ")
#
#     if question.lower() == "exit":
#         print("Goodbye!")
#         break
#create openai client
client = OpenAI(api_key= api_key)
#try openai by asking questions
question = input("ASK AI : ")
#send request to openai
response = client.responses.create(model="gpt-5",input=question)

print("answer is : ")
print(response.output_text)


