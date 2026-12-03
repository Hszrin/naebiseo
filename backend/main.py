import re

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173", "http://localhost:5173"],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)

PLANETS = {
    "수성": "1번째",
    "금성": "2번째",
    "지구": "3번째",
    "화성": "4번째",
    "목성": "5번째",
    "토성": "6번째",
    "천왕성": "7번째",
    "해왕성": "8번째",
}

# '한국 수도는 어디야?'와 같은 짧은 질문 형식만 받습니다.
PLANET_QUESTION = re.compile(
    r"(수성|금성|지구|화성|목성|토성|천왕성|해왕성)(?:\s*[은는])"
)


class Question(BaseModel):
    question: str


@app.post("/chat")
def chat(data: Question):
    match = PLANET_QUESTION.fullmatch(data.question.strip())
    if match:
        country = match.group(1)
        return {"answer": f"{PLANETS[country]}입니다."}

    return {"answer": "해당 정보가 없습니다."}