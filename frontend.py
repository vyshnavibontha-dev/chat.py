import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI Code Explainer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Gemini client
client = genai.Client(api_key=os.getenv("AQ.Ab8RN6KnlzzaPxp4a6YmfbR6n5KTA87KLoYQY49CUB760wzplg"))


class CodeRequest(BaseModel):
    code: str
    language: str = "auto"


@app.get("/")
def home():
    return {"message": "AI Code Explainer Backend is Running!"}


@app.post("/explain")
def explain_code(request: CodeRequest):
    try:
        prompt = f"""
        You are an expert programming tutor.

        Explain the following {request.language} code in a simple,
        beginner-friendly way.

        Code:
        {request.code}

        Provide:
        1. Overall purpose of the code
        2. Step-by-step explanation
        3. Important functions or concepts used
        4. Expected output
        """

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return {
            "success": True,
            "language": request.language,
            "explanation": response.text
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))