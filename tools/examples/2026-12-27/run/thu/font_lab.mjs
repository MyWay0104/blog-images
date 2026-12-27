// @theme inline 안의 --font-sans 연결을 세 가지로 바꿔 가며 Tailwind가 만드는 CSS를 본다
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { createRequire } from "node:module";
import { compile } from "tailwindcss";

const require = createRequire(import.meta.url);

async function build(css, classes) {
  const compiler = await compile(css, {
    base: process.cwd(),
    loadStylesheet: async (id, base) => {
      const path = require.resolve(id === "tailwindcss" ? "tailwindcss/index.css" : id);
      return { path, base, content: await readFile(path, "utf8") };
    },
  });
  return compiler.build(classes);
}

function rule(css, selector) {
  const start = css.indexOf(selector + " {");
  if (start === -1) return "(없음)";
  return css.slice(start, css.indexOf("}", start) + 1).replace(/\s+/g, " ");
}

function declared(css, name) {
  const found = css.match(new RegExp(`${name}:[^;]+;`, "g"));
  return found ? [...new Set(found)].join(" ") : "(없음)";
}

// 글꼴 변수를 주는 클래스. Next.js의 next/font가 만들어 주는 클래스를 흉내 낸 것이다
const FONT_CLASS = ".font-vars { --font-lora: Lora, serif; }";
const CASES = [
  ["f1_root", ":root에 값이 있고 자기 이름으로 연결", ':root { --font-sans: Lora, serif; }\n@theme inline { --font-sans: var(--font-sans); }'],
  ["f2_self", "값은 다른 이름에 있는데 자기 이름으로 연결", "@theme inline { --font-sans: var(--font-sans); }"],
  ["f3_source", "값이 있는 원본 변수로 연결", "@theme inline { --font-sans: var(--font-lora); }"],
];

await mkdir("dist", { recursive: true });
const html = await readFile("title.html", "utf8");
for (const [file, label, theme] of CASES) {
  const css = await build(`@import "tailwindcss";\n${FONT_CLASS}\n${theme}\n`, ["font-sans", "text-3xl", "p-6", "mt-2"]);
  await writeFile(`dist/${file}.css`, css);
  await writeFile(`dist/${file}.html`, html.replace("STYLE.css", `${file}.css`));
  console.log(`[${label}]`);
  console.log("  .font-sans 규칙:", rule(css, ".font-sans"));
  console.log("  --font-sans 선언:", declared(css, "--font-sans"));
}
