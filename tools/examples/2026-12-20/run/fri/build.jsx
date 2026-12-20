// 독서 노트 카드 한 장을 네 단계로 만든다: React로 HTML → 클래스 이름 모으기 → Tailwind로 CSS → 파일 쓰기
import { readFile, writeFile } from "node:fs/promises";
import { createRequire } from "node:module";
import { renderToString } from "react-dom/server";
import { compile } from "tailwindcss";
import { NoteCard } from "./components/note-card.jsx";

const require = createRequire(import.meta.url);

// 1) React: 컴포넌트를 HTML 글자로 바꾼다
const html = renderToString(<NoteCard title="달리기 입문서" page={32} />);
console.log("[1] React가 만든 HTML:", html.length, "자");
console.log(html);

// 2) 소스 파일에서 className 안의 클래스 이름을 모은다 (Tailwind는 자체 스캐너가 이 일을 한다)
const files = ["components/note-card.jsx", "components/ui/button.jsx"];
const names = new Set();
for (const file of files) {
  const source = await readFile(file, "utf8");
  for (const match of source.matchAll(/className=[{`"]+([^`"}]+)/g)) {
    for (const name of match[1].split(/\s+/)) if (name && !name.includes("$")) names.add(name);
  }
}
console.log("[2] 소스에서 찾은 클래스 이름:", names.size, "개");

// 3) Tailwind CSS: 찾은 이름에 해당하는 CSS만 만든다
const compiler = await compile('@import "tailwindcss";', {
  base: process.cwd(),
  loadStylesheet: async (id, base) => {
    const path = require.resolve(id === "tailwindcss" ? "tailwindcss/index.css" : id);
    return { path, base, content: await readFile(path, "utf8") };
  },
});
const baseSize = compiler.build([]).length; // 클래스 이름을 하나도 주지 않았을 때의 기본 CSS
const css = compiler.build([...names]);
console.log("[3] Tailwind가 만든 CSS:", css.length, "자 (클래스가 없을 때의 기본 CSS", baseSize, "자)");
for (const name of ["rounded-2xl", "bg-sky-600", "bg-red-500"]) {
  console.log(`    .${name} 규칙이 있는가: ${css.includes("." + name + " {") ? "있다" : "없다"}`);
}

// 4) 파일로 쓴다: 꾸미지 않은 것, 꾸민 것, 동작까지 연결한 것
const page = (head, tail) =>
  `<!doctype html><html lang="ko"><head><meta charset="utf-8">${head}</head>` +
  `<body style="background:#e2e8f0;padding:40px"><div id="root">${html}</div>${tail}</body></html>`;
await writeFile("dist/style.css", css);
await writeFile("dist/1_react_only.html", page("", ""));
await writeFile("dist/2_with_css.html", page('<link rel="stylesheet" href="style.css">', ""));
await writeFile("dist/3_hydrated.html", page('<link rel="stylesheet" href="style.css">', '<script src="client.js"></script>'));
console.log("[4] dist 폴더에 HTML 3개와 style.css를 썼다");
