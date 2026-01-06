from dotenv import load_dotenv
import os

load_dotenv() # .env 파일의 변수들을 환경변수로 즉시 설정한다.
api_key = os.getenv("OPENAI_API_KEY") # 설정된 환경변수 중 OPENAI_API_KEY인 값을 불러온다.

#for k, v in sorted(os.environ.items()):
    #print(f"{k}={v}")

#keys = [
    #"OPENAI_API_KEY",
    #"PATH",
    #"HOME",
    #"JAVA_HOME",
#]
#
#for k in keys:
    #print(f"{k}: {os.getenv(k)}")

user_input = input("gpt에게 물어보기 : ")

import openai 
openai.api_key = api_key

client = openai.OpenAI(
    api_key=api_key
)

response = client.chat.completions.create(
    model = "gpt-3.5-turbo",
    messages = [
        {"role": "user", "content":user_input}
    ]
)

print(response)
reply = response.choices[0].message.content
print("GPT: ", reply)