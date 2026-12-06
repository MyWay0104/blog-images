// 요청을 뒤쪽 서버들에 번갈아(round robin) 넘겨주는 가장 작은 프록시. 표준 라이브러리만 쓴다.
// 사용: lb <듣는 포트> <뒤쪽 주소1> <뒤쪽 주소2> ...
package main

import (
	"fmt"
	"net/http"
	"net/http/httputil"
	"net/url"
	"os"
	"sync/atomic"
)

func main() {
	port := os.Args[1]
	var proxies []*httputil.ReverseProxy
	for _, raw := range os.Args[2:] {
		u, err := url.Parse(raw)
		if err != nil {
			panic(err)
		}
		proxies = append(proxies, httputil.NewSingleHostReverseProxy(u))
	}
	var next uint64
	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		i := atomic.AddUint64(&next, 1) - 1 // 요청이 올 때마다 1씩 늘어나는 번호
		proxies[i%uint64(len(proxies))].ServeHTTP(w, r) // 번호를 뒤쪽 서버 수로 나눈 나머지로 고른다
	})
	fmt.Println("lb listening on 127.0.0.1:" + port + ", backends:", os.Args[2:])
	http.ListenAndServe("127.0.0.1:"+port, nil)
}
