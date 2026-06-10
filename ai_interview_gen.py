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

#topic openai by asking question
response = client.models.generate_content(model="gemini-2.5-flash",  contents=f"Generate 5 interview questions")

print("interview questions : ")
print(response.text)