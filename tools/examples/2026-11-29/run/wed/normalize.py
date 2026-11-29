# 설치 이름(배포 패키지 이름)을 비교할 때 쓰는 정규화 규칙
import re
from importlib.metadata import version

def normalize(name: str) -> str:
    # 명세에 실린 코드 그대로: '.', '-', '_'가 이어진 곳을 '-' 하나로 바꾸고 소문자로
    return re.sub(r"[-_.]+", "-", name).lower()

for name in ["langchain-openai", "langchain_openai", "LangChain.OpenAI"]:
    print(f"{name:<18} -> {normalize(name)}")

print()
for name in ["reading-notes-tools", "reading_notes_tools", "Reading.Notes.Tools"]:
    print(f"version({name!r:<23}) = {version(name)}")
