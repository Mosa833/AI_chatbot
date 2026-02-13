import os
from fastapi import FastAPI
from  pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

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
        response =client.chat.completions.create(
            model= "gpt-5.2",
            messages=[
                {"role":"system", "content":"You are a QA Automation expert. Reply in code blocks if neccessary, If you been ask about questions that are harmful or that can cause any harm reply with I  CAN'T HELP YOU"},
                {"role":"user", "content":query.message}
                ]

        )
        return {"response":response.choices[0].message.content}
    except Exception as e:
        return{
            "error": str(e)
        }

app.mount("/", StaticFiles(directory="static", html=True), name="static")