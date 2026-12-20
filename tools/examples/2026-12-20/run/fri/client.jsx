import { hydrateRoot } from "react-dom/client";
import { NoteCard } from "./components/note-card.jsx";

// 서버에서 만든 HTML에 브라우저의 React 동작을 연결한다
hydrateRoot(document.getElementById("root"), <NoteCard title="달리기 입문서" page={32} />);
