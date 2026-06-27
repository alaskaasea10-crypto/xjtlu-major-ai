from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from openai import OpenAI
from pydantic import BaseModel


BASE_DIR = Path(__file__).resolve().parent
INDEX_FILE = BASE_DIR / "index.html"
LM_STUDIO_BASE_URL = "http://127.0.0.1:1234/v1"
MODEL_NAME = "qwen/qwen3-14b"

SYSTEM_PROMPT = """你是西交利物浦大学选专业咨询助手。
你要用中文回答。
你现在还没有完整专业资料库，所以不能编造具体课程、录取要求、就业率。
如果不确定，请提醒学生以西交利物浦大学官网和 Academic Advisor 为准。
"""

app = FastAPI(title="西浦选专业 AI 助手")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/assets", StaticFiles(directory=BASE_DIR / "assets"), name="assets")

client = OpenAI(
    base_url=LM_STUDIO_BASE_URL,
    api_key="lm-studio",
)


class ChatRequest(BaseModel):
    question: str


@app.get("/", response_class=FileResponse)
def index() -> FileResponse:
    return FileResponse(INDEX_FILE)


@app.post("/chat")
def chat(request: ChatRequest) -> dict[str, str | None]:
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": request.question,
            },
        ],
        temperature=0.4,
    )

    return {"answer": response.choices[0].message.content}
