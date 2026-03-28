#install gradio: command: pip install gradio it supports python versions 3.7 - 3.12
#instal google: pip install google-generativeai

# create UI with gradio
import gradio as gr
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()# load .env file

#print(os.getenv("GEMINI_API_KEY"))# to check if the key is loaded correctly

# get form google ai studio
genai.configure(api_key=os.getenv("GIMINI_API_KEY"))# by creating api key from google ai studio
model = genai.GenerativeModel("gemini-2.5-flash")# choose model

conversation_history = []# to store conversation history

def chat(message, history):# required function for chat interface,need to have 2 parameters: message and history
    conversation_history.append({"role": "user", "parts": [message]})# append user message to history
    try:
        respone = model.generate_content(conversation_history)# generate response from model
        conversation_history.append({"role": "model", "parts": [respone.text]})# append model response to history
    #we can replace paths to content, but paths is more general
        return respone.text# return the text response
    except Exception as e:
        return f"Error: {str(e)}"
demo = gr.ChatInterface(
    fn = chat,
    title="MeehHOUT AI Chatbot",
    description="ask anything you want!",
    examples=["Hello!", "What are wonderful things in combodia?","Tell me a joke!","How's the weather today in phnom penh?"],
    theme="ocean",
    type="messages"
)
demo.launch(share=True)# to run the app
#vedio53:00
