# 목차와 고정 헤더가 있는 독서 노트 페이지를 만든다. 문단은 같은 문장을 되풀이해 길이만 채운다
CHAPTERS = [("ch1", "1장 달리기"), ("ch2", "2장 여행"), ("ch3", "3장 요리")]
SENTENCE = "이 문단은 페이지를 길게 만들려고 넣은 독서 노트의 한 줄입니다."

parts = []
parts.append('<nav class="toc">')
for anchor, title in CHAPTERS:
    parts.append(f'  <a href="#{anchor}">{title}</a>')
parts.append("</nav>")
for anchor, title in CHAPTERS:
    parts.append(f'<h2 id="{anchor}" class="chapter">{title}</h2>')
    for _ in range(14):
        parts.append(f"<p>{SENTENCE}</p>")

HTML = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>독서 노트</title>
<link rel="stylesheet" href="base.css">
<link rel="stylesheet" href="scroll.css">
</head>
<body>
<header class="site-header">독서 노트</header>
<main class="prose">
{body}
</main>
</body>
</html>
"""
open("index.html", "w", encoding="utf-8").write(HTML.format(body="\n".join(parts)))
