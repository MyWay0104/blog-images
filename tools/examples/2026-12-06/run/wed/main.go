// 독서 노트 서버: 표준 라이브러리만 쓴 가장 작은 HTTP 서버 (컨테이너 실험용)
package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"os"
	"strconv"
)

func main() {
	// HOST 환경 변수가 없으면 모든 주소(0.0.0.0)에서 기다린다
	host := os.Getenv("HOST")
	if host == "" {
		host = "0.0.0.0"
	}
	// /notes: 책 목록을 JSON으로 돌려준다
	http.HandleFunc("/notes", func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json; charset=utf-8")
		w.Write([]byte(`[{"title": "달리기를 다룬 에세이"}, {"title": "파이썬 입문서"}]` + "\n"))
	})
	// /whoami: 이 프로그램이 보는 세상(프로세스 번호, 호스트 이름, 최상위 폴더, 보이는 프로세스)을 돌려준다
	http.HandleFunc("/whoami", func(w http.ResponseWriter, r *http.Request) {
		name, _ := os.Hostname()
		root := []string{}
		if entries, err := os.ReadDir("/"); err == nil {
			for _, e := range entries {
				root = append(root, e.Name())
			}
		}
		procs := []int{}
		if entries, err := os.ReadDir("/proc"); err == nil {
			for _, e := range entries {
				if n, err := strconv.Atoi(e.Name()); err == nil {
					procs = append(procs, n)
				}
			}
		}
		w.Header().Set("Content-Type", "application/json; charset=utf-8")
		json.NewEncoder(w).Encode(map[string]any{"pid": os.Getpid(), "hostname": name, "root": root, "processes": procs})
	})
	addr := host + ":8000"
	fmt.Println("notes-server listening on " + addr)
	if err := http.ListenAndServe(addr, nil); err != nil {
		fmt.Println(err)
		os.Exit(1)
	}
}
