"""this a mini project uses gemini
 API to give responses to user questions"""
import google.generativeai as genai
API_KEY = " AIzaSyCYh5cEXZQevz0qotahOS2som-2LtJiiCw "

# Set your API key from Google AI Studio
genai.configure(api_key=API_KEY)

# Use Gemini 2.5 Flash for free tier efficiency
model = genai.GenerativeModel('gemini-2.5-flash')
chat_with_the_chatbot = True
while chat_with_the_chatbot:
    user_question = str(input(' Chart with me : '))
    if user_question.lower() in ['exit', 'quit', 'q']:
        print("Exiting the chatbot. Goodbye!")
        break
    response = model.generate_content(user_question)
    print(response.text)
