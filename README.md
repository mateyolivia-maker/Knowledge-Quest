# 🎓 Knowledge Quest

A simple quiz generation web app that creates questions on any subject and topic using AI.
Built with FastAPI and powered by Groq.

---
## Project Overview
The goal of this project is to help students create practice questions without having to write them manually.

Users can:
- Choose a subject
- Enter a topic
- Select the number of questions
- Choose the question type
- Generate questions

This makes the app useful for studying, revision, and testing understanding of different topics.
---
## Steps / Approach

1. Created the basic webpage using HTML and CSS.
2. Designed a simple form where users can enter their subject, topic, number of questions, and question type.
3. Built the backend using FastAPI.
4. Connected the app to the Groq API to generate questions.
5. Displayed the generated questions on the webpage.
6. Added styling, images, and a logo to make the page look more attractive.

---

## Getting Started

1. **Open your terminal** and navigate to the project folder
2. **Activate your Python environment**:
   - Windows: `.venv\Scripts\activate`
   - Linux/Mac: `source .venv/bin/activate`
3. **Install dependencies** (first time only):
```bash
   pip install fastapi uvicorn requests
```
4. **Start the app**:
```bash
   uvicorn main:app --reload --port 3003
```
5. **Open your browser** and go to: `http://localhost:3003`

---

## How to Use

1. Select a **Subject** from the dropdown
2. Enter a specific **Topic** (e.g. Algebra, Photosynthesis)
3. Choose the **Number of Questions**
4. Select a **Question Type** — Objectives, Fill in the Blank, or Question and Answer
5. Click **Generate Questions**
---

## Project Structure

- `main.py` — backend logic and API integration
- `static/index.html` — the webpage interface
- `static/style.css` — styling and layout

---
## Future Improvements

In the future, I would like to add more features to make Knowledge Quest more useful for learners.

Some planned improvements include:

* A button that shows the answers after the questions are generated.
* An option to upload an image, so the system can mark it and give recommendations.
* A level option for beginners, intermediate learners, and experienced learners, so the questions can match the user’s level.
* Recommended books based on the user’s interests, subjects, or topics.
* A better results section with clearer formatting and feedback.


**Author**
Built with 💜 by Olivia Matey