import os
from flask import Flask, render_template, request
import google.generativeai as genai
from dotenv import load_dotenv

# 1. Load the secret key from the .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# 2. Configure the AI
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-2.5-flash')

app = Flask(__name__)

def enhance_logic(user_text):
    try:
        # This is the Prompt Engineering part
        # We tell the AI exactly how to behave
        # prompt = f"""
        # You are a professional Prompt Engineer. 
        # Take this simple idea: "{user_text}"
        
        # Rewrite it into a highly detailed, professional AI image generation prompt. 
        # Include details about lighting, style (e.g., cyberpunk, cinematic), camera angles, and mood.
        # """
        # This is the "Tuned" Prompt Engineering
        prompt = f"""
        Act as an expert Prompt Engineer. 
        Take this simple idea: "{user_text}"
        
        Rewrite it into a POTENT, CONCISE image generation prompt (max 3-4 sentences).
        Focus strictly on:
        1. Subject & Action
        2. Visual Style (e.g., Cyberpunk, Oil Painting)
        3. Key Lighting & Mood
        
        Do not add unnecessary fluff. Make every word count for the AI generator.
        """
        # Ask the AI
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error connecting to AI: {str(e)}"

@app.route('/', methods=['GET', 'POST'])
def home():
    enhanced_prompt = ""
    
    if request.method == 'POST':
        user_text = request.form.get('user_input')
        if user_text:
            enhanced_prompt = enhance_logic(user_text)
            
    return render_template('index.html', enhanced_prompt=enhanced_prompt)

if __name__ == '__main__':
    app.run(debug=True)