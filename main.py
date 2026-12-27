from fastapi import FastAPI
from langchain_groq import ChatGroq
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

class ChatRequest(BaseModel):
    prompt: str


model = ChatGroq(model="openai/gpt-oss-120b")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/chat")
async def chat(chat_request: ChatRequest):
    response = model.invoke(chat_request.prompt)
    return {"response": response.content}