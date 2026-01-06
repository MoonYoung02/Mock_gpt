from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from openai import BaseModel, OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
openAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(
    api_key=openAI_API_KEY
)

app = FastAPI()

# CORS 설정: HTML 파일에서 JS 요청 허용
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 실제 배포시에는 여기에 도메인 지정
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 요청 받을 구조 정의
class Message(BaseModel):
    message: str
# 이건 json 구조를 정의하는 것이다. 
# {
#   "message": "str"
# }

@app.post("/chat")
async def chat(request: Message): 
    # 미리 정의한 형식의(Message) json이 오면 FastAPI가 자동으로 파싱해서 request라는 변수로 저장하겠다 라는 의미다.
    user_message = request.message

    # GPT에게 요청 보내기
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": user_message}]
    )

    reply = response.choices[0].message.content
    return {"reply": reply}