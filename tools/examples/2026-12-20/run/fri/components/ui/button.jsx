// 버튼 부품. shadcn/ui의 add 명령이 파일을 가져다 놓는 자리(components/ui)에 직접 쓴 것이다.
export function Button({ className = "", ...props }) {
  return (
    <button
      className={`rounded-lg bg-sky-600 px-4 py-2 font-semibold text-white hover:bg-sky-700 ${className}`}
      {...props}
    />
  );
}
