import json
import requests
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
##
import os
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def build_page(results_html=""):
    with open("static/Index.html", "r", encoding="utf-8") as file:
        html = file.read()
    file.close()

    ## put the result where the placeholder is
    html = html.replace("<!-- RESULTS -->", results_html)

    return html

@app.get("/")
def home():
    return HTMLResponse(build_page())

@app.post("/generate")
def generate(subject: str = Form(), topic: str = Form(), num_questions: int = Form(), question_type: str = Form()):
    instructions = (
        f"Generate exactly {num_questions} {question_type} questions about the topic"
        f'"{topic}" in the subject "{subject}".'
        f"Return ONLY a JSON array of strings, no other text. "
        f'Example: ["Question 1", "Question 2"]'
    )

    #GROK
    response = requests.post(
        GROQ_API_URL,
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.3-70b-versatile",
            "messages": [{"role": "user", "content": instructions}]}, timeout=30 )

    data = response.json()
    print(data)

    answers = data["choices"][0]["message"]["content"]

    try:
        questions = json.loads(answers)
    except:
        questions = answers.split("\n")

    ## build the results list
    questions_html = ""
    for question in questions:
        question = question.strip()
        if question:
            questions_html = questions_html + f"<li>{question}</li>"

    results_html = f"""
       <div class="results">
          <h2>{subject} - {topic}</h2>
          <ol>{questions_html}</ol>
       </div>
       """

    return HTMLResponse(build_page(results_html))






