// @theme 이 있을 때와 없을 때, inline 이 있을 때와 없을 때 Tailwind가 만드는 CSS를 비교한다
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

// 만든 CSS에서 규칙 하나를 찾아 한 줄로 줄여 돌려준다
function rule(css, selector) {
  const start = css.indexOf(selector + " {");
  if (start === -1) return "(없음)";
  return css.slice(start, css.indexOf("}", start) + 1).replace(/\s+/g, " ");
}

// 만든 CSS에서 변수 선언을 찾아 돌려준다
function declared(css, name) {
  const found = css.match(new RegExp(`${name}:[^;]+;`, "g"));
  return found ? [...new Set(found)].join(" ") : "(없음)";
}

const TOKENS = `
:root { --primary: oklch(0.618 0.0778 65.5444); }
.dark { --primary: oklch(0.7264 0.0581 66.6967); }
`;
const CASES = [
  ["1_none", "연결 없음", ""],
  ["2_theme", "@theme", "@theme { --color-primary: var(--primary); }"],
  ["3_inline", "@theme inline", "@theme inline { --color-primary: var(--primary); }"],
];

await mkdir("dist", { recursive: true });
const html = await readFile("buttons.html", "utf8");
for (const [file, label, theme] of CASES) {
  const css = await build(`@import "tailwindcss";\n${TOKENS}${theme}\n`, ["bg-primary", "px-4", "py-2", "rounded-md", "text-white", "p-6", "mt-4", "flex", "gap-3"]);
  await writeFile(`dist/${file}.css`, css);
  await writeFile(`dist/${file}.html`, html.replace("STYLE.css", `${file}.css`));
  console.log(`[${label}]`);
  console.log("  .bg-primary 규칙:", rule(css, ".bg-primary"));
  console.log("  --color-primary 선언:", declared(css, "--color-primary"));
}
