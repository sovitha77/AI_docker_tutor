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

topic = input("Enter the topic you would like to use: ")

response = client.models.generate_content(
    model = "gemini-2.5-flash",
    contents= f"write a professional email about {topic}. Return only 6 lines.")

print ("*********Email******** : ")
print(response.text)