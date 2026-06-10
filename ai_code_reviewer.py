from openai import OpenAI
from google import genai
from dotenv import load_dotenv
import os

#load env
load_dotenv(verbose=True)
#read api key
api_key = os.getenv("API_KEY")
#create openai client
client = genai.Client(api_key= api_key)

code = input("paste code here ")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f" review this code and suggest improvement{code}.")
print("suggestion and review of the code : ")
print(response.text)