// CSS 파일 하나를 Tailwind로 컴파일해 dist/<이름>.css 와 dist/<이름>.html 을 만든다
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { createRequire } from "node:module";
import { compile } from "tailwindcss";

const require = createRequire(import.meta.url);
const [cssFile, name] = process.argv.slice(2);
if (!cssFile || !name) {
  console.error("사용법: node build.mjs <css 파일> <이름>");
  process.exit(1);
}

// note.html 에서 class 안의 이름을 모은다 (Tailwind는 자체 스캐너가 이 일을 한다)
const html = await readFile("note.html", "utf8");
const names = new Set();
for (const match of html.matchAll(/class="([^"]+)"/g)) {
  for (const n of match[1].split(/\s+/)) names.add(n);
}

const source = await readFile(cssFile, "utf8");
const compiler = await compile(source, {
  base: process.cwd(),
  loadStylesheet: async (id, base) => {
    const path = require.resolve(id === "tailwindcss" ? "tailwindcss/index.css" : id);
    return { path, base, content: await readFile(path, "utf8") };
  },
});
const css = compiler.build([...names]);
await mkdir("dist", { recursive: true });
await writeFile(`dist/${name}.css`, css);
await writeFile(`dist/${name}.html`, html.replace("STYLE.css", `${name}.css`));
console.log(`${cssFile} -> dist/${name}.css (${css.length}자, 클래스 이름 ${names.size}개)`);
