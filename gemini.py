"""this a mini project uses gemini
 API to give responses to user questions"""
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("API_KEY")
#if not API_KEY:
    #API_KEY = input("Enter your Google API key (or set GOOGLE_API_KEY env var): ").strip()

# Set your API key from Google AI Studio
genai.configure(api_key=API_KEY)

# Use Gemini 2.5 Flash for free tier efficiency
model = genai.GenerativeModel('gemini-2.5-flash')
chat_with_the_chatbot = True
while chat_with_the_chatbot:
    user_question = str(input('Chat with me : '))
    if user_question.lower() in ['exit', 'quit', 'q']:
        print("Exiting the chatbot. Goodbye!")
        break
    response = model.generate_content(user_question)
    print(response.text)
