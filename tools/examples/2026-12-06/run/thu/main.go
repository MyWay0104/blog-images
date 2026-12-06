// 독서 노트 서버 2판: 복제본(replica) 실험용. 표준 라이브러리만 쓴다.
//   /who    이 요청을 처리한 컨테이너의 이름을 돌려준다
//   /slow   1초 기다린 뒤 /who와 같은 내용을 돌려준다 (동시에 여러 요청을 받을 수 있는지 보기 위한 것)
//   /visit  방문 횟수를 1 올리고 돌려준다. STORE_URL이 없으면 자기 메모리에, 있으면 바깥 저장소에 센다
//   /incr   (저장소 역할로 띄웠을 때) 공용 방문 횟수를 1 올리고 돌려준다
//   fetch <주소>  서버를 켜지 않고, 주소에 요청을 한 번 보내 결과를 출력한다 (같은 네트워크를 쓰는지 보기 위한 것)
package main

import (
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"os"
	"sync"
	"time"
)

var (
	mu    sync.Mutex
	count int // 이 프로세스의 메모리에만 있는 방문 횟수
)

func writeJSON(w http.ResponseWriter, v any) {
	w.Header().Set("Content-Type", "application/json; charset=utf-8")
	json.NewEncoder(w).Encode(v)
}

func main() {
	name, _ := os.Hostname()
	// fetch 모드: 요청 한 번 보내고 끝낸다
	if len(os.Args) >= 3 && os.Args[1] == "fetch" {
		client := &http.Client{Timeout: 3 * time.Second}
		res, err := client.Get(os.Args[2])
		if err != nil {
			fmt.Printf("요청한 쪽 이름: %s\n요청 실패: %v\n", name, err)
			os.Exit(1)
		}
		defer res.Body.Close()
		body, _ := io.ReadAll(res.Body)
		fmt.Printf("요청한 쪽 이름: %s\n응답: %s", name, string(body))
		return
	}
	host := os.Getenv("HOST")
	if host == "" {
		host = "0.0.0.0"
	}
	store := os.Getenv("STORE_URL")
	http.HandleFunc("/who", func(w http.ResponseWriter, r *http.Request) {
		writeJSON(w, map[string]any{"served_by": name})
	})
	http.HandleFunc("/slow", func(w http.ResponseWriter, r *http.Request) {
		time.Sleep(1 * time.Second)
		writeJSON(w, map[string]any{"served_by": name})
	})
	http.HandleFunc("/incr", func(w http.ResponseWriter, r *http.Request) {
		mu.Lock()
		count++
		n := count
		mu.Unlock()
		writeJSON(w, map[string]any{"count": n})
	})
	http.HandleFunc("/visit", func(w http.ResponseWriter, r *http.Request) {
		if store == "" {
			mu.Lock()
			count++
			n := count
			mu.Unlock()
			writeJSON(w, map[string]any{"served_by": name, "count": n, "kept_in": "내 메모리"})
			return
		}
		res, err := http.Get(store + "/incr")
		if err != nil {
			http.Error(w, err.Error(), 502)
			return
		}
		defer res.Body.Close()
		var got struct {
			Count int `json:"count"`
		}
		json.NewDecoder(res.Body).Decode(&got)
		writeJSON(w, map[string]any{"served_by": name, "count": got.Count, "kept_in": "바깥 저장소"})
	})
	addr := host + ":8000"
	fmt.Println("replica " + name + " listening on " + addr)
	if err := http.ListenAndServe(addr, nil); err != nil {
		fmt.Println(err)
		os.Exit(1)
	}
}
