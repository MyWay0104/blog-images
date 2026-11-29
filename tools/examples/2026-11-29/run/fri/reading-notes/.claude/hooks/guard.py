# Claude Code PreToolUse 훅: 파일을 고치기 전에 프로젝트 규칙을 검사한다
# 통과면 종료 코드 0, 막을 때는 이유를 stderr에 쓰고 종료 코드 2
import json
import sys


def find_problem(tool_input: dict) -> str | None:
    """막아야 하면 이유를, 괜찮으면 None을 돌려준다."""
    path = str(tool_input.get("file_path", "")).replace("\\", "/")  # Windows의 역슬래시를 슬래시로
    name = path.rsplit("/", 1)[-1]  # 경로의 마지막 조각 = 파일 이름
    # 새로 들어갈 내용: Write는 content, Edit는 new_string에 담겨 온다
    new_text = str(tool_input.get("content") or tool_input.get("new_string") or "")

    if "/components/ui/" in path:
        return "components/ui/는 직접 고치지 않습니다. components/common/에 새로 만드세요."
    if name == "middleware.ts":
        return "middleware.ts는 만들지 않습니다. proxy.ts를 쓰세요."
    if name.endswith(".tsx") and "asChild" in new_text:
        return "Button에 asChild는 없습니다. render 속성을 쓰세요."
    return None


def main() -> int:
    sys.stderr.reconfigure(encoding="utf-8")  # 한글 이유가 깨지지 않도록 출력 인코딩을 고정
    try:
        event = json.loads(sys.stdin.buffer.read().decode("utf-8"))
        problem = find_problem(event["tool_input"])
    except Exception as exc:  # 입력을 읽지 못하면 통과시키지 않고 막는다
        print(f"guard.py가 입력을 읽지 못했습니다 ({type(exc).__name__})", file=sys.stderr)
        return 2
    if problem is None:
        return 0
    print(f"막음: {problem}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
