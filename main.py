from google import genai
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

class Input(BaseModel):
    text: str

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = genai.Client(api_key="AQ.Ab8RN6Iihojdp6gpii7bPslO9lIslrrpzLuGJ937tcBdVHtC1A")

@app.get("/")
async def index():
    return FileResponse("index.html")

@app.post("/chat")
async def chat(t_prom: Input):

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=t_prom.text
    )

    return {
        "reply": response.text
    }