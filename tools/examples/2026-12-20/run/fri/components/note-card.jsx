import { useState } from "react";
import { Button } from "./ui/button.jsx";

// 독서 노트 카드 한 장: 책 제목, 읽은 쪽수, 누른 횟수를 세는 버튼
export function NoteCard({ title, page }) {
  const [count, setCount] = useState(0);
  return (
    <article className="mx-auto max-w-sm rounded-2xl bg-white p-6 shadow-lg">
      <h2 className="text-xl font-bold text-slate-900">{title}</h2>
      <p className="mt-1 text-slate-500">오늘은 {page}쪽까지</p>
      <Button className="mt-4" onClick={() => setCount(count + 1)}>
        다시 읽기 {count}번
      </Button>
    </article>
  );
}
