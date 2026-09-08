import os
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Point the OpenAI client to Google's OpenAI-compatible endpoint
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"]
)

class Query(BaseModel):
    message: str

@app.post("/ask")
async def ask(query: Query):
    try:
        print("Received", query.message)
        response = client.chat.completions.create(
            # Change "gemini-2.5-flash" to "gemini-3.8-flash"
            model="gemini-3.8-flash", 
            messages=[
                {"role": "system", "content": "You are a QA Automation expert. Reply in code blocks if necessary. Be 100 percent accurate, safe, and professional."},
                {"role": "user", "content": query.message}
            ]
        )
        return {"response": response.choices[0].message.content}
    except Exception as e:
        return {"error": str(e)}

app.mount("/", StaticFiles(directory="static", html=True), name="static")