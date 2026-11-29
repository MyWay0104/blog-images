from lib import *
# 대표 예시: 테스트 서버 fake_api.py(127.0.0.1:8529)와 요청 스크립트 retry_demo.py, 요청 문장은 "독서 노트를 세 줄로 요약해 줘"
T='[AI활용] Claude 529 Overloaded 오류 해결: 내 코드 문제가 아닐 때 확인 순서'
S_API='출처: Claude API 공식 문서 "Claude API errors"(platform.claude.com/docs/en/api/errors), 2026-11-29 캡처'
S_IANA='출처: IANA "HTTP Status Code Registry"(iana.org/assignments/http-status-codes), 2026-11-29 캡처. Note와 표의 제목 줄, 428~599 구간을 따로 찍어 이어 붙였습니다'
S_CC='출처: Claude Code 공식 문서 "Error reference"(code.claude.com/docs/en/errors), 2026-11-29 캡처'
S_ST='출처: Claude Status(status.claude.com), 2026-11-29 캡처. 제품별 상태와 11월 23일 기록을 따로 찍어 이어 붙였습니다'
S_CC2='출처: Claude Code 공식 문서 "Error reference"(code.claude.com/docs/en/errors), 2026-11-29 캡처. Automatic retries와 What you see while Claude Code retries or waits의 앞부분을 따로 찍어 이어 붙였습니다'
S_GH='출처: GitHub anthropics/anthropic-sdk-python 저장소의 src/anthropic/_base_client.py(버전 2.14.0, 커밋 f1edcd7), 2026-11-29 캡처. 파일 경로 줄과 913~937번 줄을 따로 찍어 이어 붙였습니다'
S_X='샌드박스(리눅스, Python 3.13.18, requests 2.34.2)에서 실제로 실행한 출력을 옮긴 화면. 진짜 Claude API가 아니라 529를 흉내 내는 로컬 테스트 서버에 보낸 요청입니다. 서버와 요청을 한 셸에서 차례로 실행했고 화면에는 터미널 두 개로 나눠 적었으며, Traceback의 가운데 줄은 줄였습니다'
OR='#ffc078'
b=''
b+=IMG(1,'목_01_썸네일.png','대표 이미지(썸네일)')
b+=P('`529 Overloaded`.','Claude를 쓰다가 이 숫자가 뜨면','먼저 내 코드부터 의심하게 됩니다.')
b+=P('8월에 개인 블로그를 만들면서','배포와 운영에서 배운 점을 노트에 정리했는데,','거기에 이 오류가 한 칸 들어 있습니다.')
b+=Q('보통 요청을 받은 API 제공자의 서버 용량이 일시적으로 부족하다는 뜻이다.','내 코드가 반드시 잘못됐다는 의미는 아니다.')
b+=P('그 아래에는 대응 순서도 여섯 줄 적어 뒀습니다.')
b+=TABLE(['순서','8월 노트에 적어 둔 대응'],[
['1','API 상태 페이지 확인'],
['2','잠시 후 재시도'],
['3','지수 백오프와 무작위 지연 적용'],
['4','동시 요청 수 축소'],
['5','요청 크기와 빈도 확인'],
['6','계속되면 계정 한도와 제공자 지원 확인']])
b+=P('다만 이 노트에는','`needs-review`(검토 필요) 표시가 붙어 있습니다.','공식 문서와 맞는지 확인하지 않은 채였습니다.')
b+=P('이번에 여섯 줄을','Claude 공식 문서와 한 줄씩 맞춰 봤습니다.')
b+=P('결론부터 적으면,','**==529는 Claude API 전체가 잠시 붐빈다는 응답입니다. 내 사용량 한도(429)와는 다른 번호입니다. 공식 문서가 적어 둔 순서는 상태 페이지 확인, 몇 분 뒤 다시 시도, 그리고 Claude Code라면 /model로 모델 바꾸기입니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-11-29','대상: Claude Code와 Claude API. 529는 표준에 이름이 없는 번호라서, 다른 서비스의 529는 뜻이 다를 수 있습니다','근거: Claude Code 공식 문서(Error reference), Claude API 공식 문서(Claude API errors), Claude Status, IANA 상태 코드 등록부, anthropic Python SDK 저장소(2.14.0), LangChain 레퍼런스, AWS Builders\' Library','제 기록은 8월 노트의 뜻 두 문장과 대응 순서 여섯 줄입니다. 언제 어떤 화면에서 529를 봤는지는 노트에 적혀 있지 않습니다. 그래서 이 글은 겪은 일을 적은 글이 아니라, 적어 둔 순서를 공식 문서와 맞춰 본 글입니다','실행 화면은 진짜 Claude API가 아니라 529를 흉내 내는 로컬 테스트 서버로 만든 것입니다. anthropic SDK는 설치돼 있지 않은 환경이라, SDK의 동작은 문서와 소스 코드로만 확인했습니다')
b+=HR()
b+=H1('1. 어떤 메시지인가')
b+=P('보는 곳에 따라 모양이 조금 다릅니다.')
b+=P('**Claude Code에서는 이렇게 나옵니다.**','공식 문서에 실린 문구입니다.')
b+=CODE('''API Error: Repeated 529 Overloaded errors.
The API is at capacity — this is usually temporary.
Try again in a moment.
If it persists, check https://status.claude.com.''',[('529 Overloaded',OR)])
b+=BOX('문서에는 한 줄로 이어져 있는 문구를 읽기 쉽게 줄만 나눴습니다','마지막 문장은 Claude에 연결한 경로(제공자)에 따라 달라진다고 문서에 적혀 있습니다')
b+=P('**API를 직접 호출하는 코드에서는**','상태 코드 529와 함께','이런 모양의 JSON이 돌아옵니다.')
b+=CODE('''{
  "type": "error",
  "error": {
    "type": "overloaded_error",
    "message": "..."
  },
  "request_id": "req_..."
}''',[('"overloaded_error"',OR)])
b+=BOX('문서에 실린 오류 응답 예시는 `not_found_error`입니다. 위 상자는 같은 틀에 529의 `error.type`인 `overloaded_error`를 넣어 적은 것입니다','`message`의 실제 문구는 확인하지 못해 비워 뒀습니다')
b+=TABLE(['보는 곳','모양'],[
['Claude Code','`API Error: Repeated 529 Overloaded errors`로 시작하는 문장'],
['API 응답','상태 코드 `529`, `error.type`은 `overloaded_error`'],
['Python SDK','`anthropic.OverloadedError` 예외']])
b+=HR()
b+=H1('2. 529는 누구의 문제인가')
b+=IMG(2,'목_02_도식_429와_529.png','429와 529 비교: 429 rate_limit_error는 내 조직이 한도에 닿은 것, 529 overloaded_error는 전체 사용자의 트래픽이 몰려 API가 잠시 붐비는 것. 4xx는 요청 쪽, 5xx는 서버 쪽 문제를 뜻하는 번호대')
b+=P('Claude API 공식 문서의 오류 목록에','529는 이렇게 적혀 있습니다.')
b+=IMG(3,'목_03_공식문서_API_오류_목록.png','Claude API 공식 문서 HTTP errors 목록의 429, 500, 504, 529 항목. 529 - overloaded_error: The API is temporarily overloaded. 아래 상자: A 529 error can occur when the API experiences high traffic across all users',S_API)
b+=P('"**529 - overloaded_error: API가 일시적으로 과부하 상태다.**"','바로 아래 상자에는 한 줄이 더 있습니다.','"**529는 전체 사용자에 걸쳐 트래픽이 많을 때 생길 수 있다.**"')
b+=P('눈여겨볼 말은 **전체 사용자**입니다.','나 혼자 많이 써서 생기는 일이 아니라는 뜻입니다.')
b+=P('같은 목록의 429와 나란히 놓으면','차이가 보입니다.')
b+=TABLE(['','429','529'],[
['`error.type`','`rate_limit_error`','`overloaded_error`'],
['문서의 설명','내 조직이 rate limit이나 지출 상한에 닿았다','API가 일시적으로 과부하 상태다'],
['원인이 있는 곳','내 조직의 사용량','전체 사용자의 트래픽'],
['내 한도와의 관계','한도에 닿았다는 뜻','한도가 아니다. 할당량에서 빠지지도 않는다']])
b+=P('마지막 칸은 Claude Code 문서의 문장입니다.','"**529는 사용량 한도가 아니며, 할당량에 잡히지 않는다.**"')
b+=H2('529는 표준에 있는 번호일까')
b+=IMG(4,'목_04_IANA_상태코드_등록부.png','IANA HTTP 상태 코드 등록부: Note에 4xx는 Client Error, 5xx는 Server Error - The server failed to fulfill an apparently valid request. 표에는 429 Too Many Requests, 503 Service Unavailable이 있고 512-599는 Unassigned',S_IANA)
b+=P('상태 코드 번호를 관리하는 IANA 등록부를 보면','**512~599는 Unassigned(배정되지 않음)**입니다.','529는 표준에 이름이 올라 있는 번호가 아닙니다.')
b+=P('대신 번호대의 뜻은 정해져 있습니다.','등록부의 Note는 5xx를 이렇게 설명합니다.','"**서버가, 겉보기에 유효한 요청을 처리하지 못했다.**"')
b+=P('노트에 적어 둔 문장과 같은 이야기입니다.','**5로 시작하면 일단 서버 쪽 사정입니다.**')
b+=BOX('**사실과 추론을 나눠 적습니다**','사실(IANA): 512~599는 배정되지 않은 번호다. 5xx는 서버 오류 번호대다','사실(Claude API 문서): Claude API는 529를 `overloaded_error`로 쓴다','추론: Claude API가 5xx 번호대 안에서 과부하를 가리키려고 529를 골라 쓰는 것으로 보입니다. 다른 서비스가 529를 같은 뜻으로 쓰는지는 확인하지 않았습니다')
b+=HR()
b+=H1('3. Claude Code에서 봤을 때')
b+=IMG(5,'목_05_공식문서_ClaudeCode_529.png','Claude Code 공식 문서 Error reference의 "API Error: Repeated 529 Overloaded errors" 절: The API is temporarily at capacity across all users. Claude Code has already retried several times before showing this message. A 529 is not your usage limit and doesn\'t count against your quota. What to do: Check status.claude.com, Try again in a few minutes, Run /model and switch to a different model',S_CC)
b+=P('Claude Code 문서에는 이 오류의 절이 따로 있습니다.','할 일은 세 가지로 적혀 있습니다.')
b+=TABLE(['순서','문서의 내용','메모'],[
['1','status.claude.com에서 용량 관련 공지를 확인한다','메시지에 다른 상태 페이지가 적혀 있으면 그곳을 본다'],
['2','몇 분 뒤에 다시 시도한다','메시지에도 "대개 일시적"이라고 적혀 있다'],
['3','`/model`로 다른 모델로 바꿔 작업을 이어 간다','용량은 모델별로 따로 본다']])
b+=P('세 번째는 노트에 없던 내용입니다.','**붐비는 것은 모델 하나일 수 있습니다.**')
b+=P('문서에 따르면 특정 모델에 부하가 몰릴 때','Claude Code가 먼저 이렇게 안내합니다.')
b+=CODE('''Opus is experiencing high load, please use /model to switch to Sonnet''',[('/model',OR)])
b+=H2('3-1. 상태 페이지 보는 법')
b+=IMG(6,'목_06_Claude_상태페이지.png','Claude Status 화면: 위는 제품별 상태(claude.ai는 Degraded Performance, Claude Console·Claude API·Claude Code 등은 Operational), 아래는 11월 23일의 "Elevated errors for multiple models" 기록이 Investigating, Identified, Monitoring, Resolved 순서로 남아 있는 모습',S_ST)
b+=P('status.claude.com을 열면','제품별 상태가 한 줄씩 보입니다.')
b+=TABLE(['보이는 것','뜻'],[
['Operational','정상'],
['Degraded Performance','성능 저하'],
['Past Incidents','날짜별로 남은 지난 기록']])
b+=P('캡처한 날에는 claude.ai 한 줄만','Degraded Performance였고,','Claude API와 Claude Code는','Operational이었습니다.')
b+=P('아래쪽 Past Incidents에는','지난 일이 시간 순서로 남습니다.','11월 23일 기록은 네 단계로 적혀 있습니다.')
b+=TABLE(['단계','뜻','적힌 시각(UTC)'],[
['Investigating','조사 중','09:49'],
['Identified','원인 확인','09:56'],
['Monitoring','조치하고 지켜보는 중','10:07'],
['Resolved','해결','11:07']])
b+=P('**내가 오류를 본 시각이 이런 기록과 겹치면,','내 코드를 뒤지기 전에 기다려 볼 근거가 됩니다.**')
b+=BOX('상태 페이지의 기록은 "오류가 늘었다"는 공지입니다. 그 시간대의 오류가 529였다고 적혀 있는 것은 아닙니다','공지가 없을 때 529가 어떻게 보이는지는 문서에 따로 적혀 있지 않습니다. 문서의 다음 순서는 몇 분 뒤 다시 시도하는 것입니다')
b+=H2('3-2. 이미 재시도한 뒤에 뜨는 메시지')
b+=IMG(7,'목_07_공식문서_자동_재시도.png','Claude Code 공식 문서 Error reference의 Automatic retries와 What you see while Claude Code retries or waits: 일시적인 실패는 지수 백오프로 최대 10번까지 재시도한 뒤에 오류를 보여 준다. 재시도 중에는 Retrying in Ns · attempt x/y 카운트다운이 보이고, 529 과부하이면 그 아래 줄에 status.claude.com이 안내된다',S_CC2)
b+=P('이 메시지가 뜨기 전에','Claude Code는 이미 혼자서 다시 시도해 봅니다.')
b+=TABLE(['항목','문서의 내용'],[
['재시도 횟수','일시적인 실패는 최대 10번까지'],
['간격','지수 백오프. 갈수록 길어진다'],
['재시도 중 화면','`Retrying in Ns · attempt x/y` 카운트다운'],
['529일 때','카운트다운 아래 줄에 상태를 확인할 곳(status.claude.com)이 함께 나온다'],
['횟수 바꾸기','환경 변수 `CLAUDE_CODE_MAX_RETRIES`. 기본 10, 최대 15']])
b+=P('그러니까 화면에서','`Repeated 529 Overloaded errors`를 봤다면','**이미 여러 번 해 보고도 안 된 상태**입니다.')
b+=P('곧바로 다시 보내기보다','상태 페이지를 한 번 보는 편이 순서에 맞습니다.')
b+=BOX('재시도 화면과 `/model` 전환은 이번에 직접 본 것이 아니라 문서에 적힌 내용입니다','재시도 중에 보이는 문구는 버전에 따라 다르다고 문서에 적혀 있습니다')
b+=HR()
b+=H1('4. API를 호출하는 코드에서 봤을 때')
b+=P('내가 짠 코드가 Claude API를 호출하다가','529를 받는 경우입니다.','**무엇으로 호출하느냐에 따라 할 일이 다릅니다.**')
b+=TABLE(['호출 방법','재시도','근거'],[
['공식 SDK','자동. 기본 2번 재시도(모두 3번 시도). `max_retries`로 바꾼다','Claude API 문서'],
['LangChain의 `ChatAnthropic`','`max_retries` 기본값 2','LangChain 레퍼런스'],
['SDK 없이 직접 호출','자동 재시도가 없다. 직접 넣어야 한다','Claude API 문서']])
b+=IMG(8,'목_08_공식문서_SDK_재시도.png','Claude API 공식 문서 Retries: SDK는 기본으로 실패한 요청을 두 번까지 재시도한다(모두 세 번 시도). max_retries로 바꾸고 0이면 끈다. x-should-retry 헤더가 있으면 따르고, 없으면 연결 오류·시간 초과·408·409·429·500 이상을 재시도한다. retry-after 헤더가 있으면 그만큼, 없으면 0.5~8초 지수 백오프로 기다린다. SDK 없이는 x-should-retry와 retry-after를 직접 따르고 백오프와 재시도 한도를 둔다',S_API)
b+=P('문서의 Retries 절을 표로 옮기면 이렇습니다.')
b+=TABLE(['SDK가 정하는 것','문서의 내용'],[
['다시 보낼지','응답에 `x-should-retry` 헤더가 있으면 그대로 따른다. 없으면 연결 오류, 시간 초과, 408·409·429, 500 이상을 다시 보낸다'],
['얼마나 기다릴지','`retry-after` 헤더가 있으면 그 시간만큼. 없으면 0.5초에서 8초까지 지수 백오프'],
['몇 번','기본 2번. `max_retries`로 바꾸고, 0이면 끈다']])
b+=P('529는 "500 이상"에 들어갑니다.','**SDK를 쓰고 있다면 529는','이미 두 번 더 시도한 뒤에 올라온 예외입니다.**')
b+=P('횟수를 늘리고 싶으면','클라이언트를 만들 때 정합니다.')
b+=CODE('''import anthropic

client = anthropic.Anthropic(max_retries=5)''',[('max_retries=5',OR)])
b+=BOX('**줄 단위로 보면**','`import anthropic`: 공식 Python SDK를 불러온다','`anthropic.Anthropic(...)`: API를 호출할 클라이언트를 만든다','`max_retries=5`: 실패했을 때 다시 보내는 횟수. 기본값 2를 5로 바꿨다','문서의 설명대로 적은 예시입니다. 이 환경에는 SDK가 없어 실행해 보지는 않았습니다')
b+=H2('4-1. 지수 백오프와 무작위 지연')
b+=P('노트의 세 번째 줄이','"지수 백오프와 무작위 지연 적용"이었습니다.','말은 어렵지만 계산은 세 줄입니다.')
b+=IMG(9,'목_09_SDK_소스_대기시간_계산.png','anthropic Python SDK 소스 _base_client.py의 _calculate_retry_timeout 함수(913~937번 줄): retry-after가 있으면 그 값을 쓰고, 없으면 sleep_seconds = min(INITIAL_RETRY_DELAY * pow(2.0, nb_retries), MAX_RETRY_DELAY), jitter = 1 - 0.25 * random(), timeout = sleep_seconds * jitter',S_GH)
b+=P('공식 Python SDK의 소스에서','기다릴 시간을 계산하는 부분입니다.','아래쪽 세 줄(932, 935, 936번)이 핵심입니다.')
b+=BOX('**줄 단위로 보면**','`INITIAL_RETRY_DELAY`는 0.5, `MAX_RETRY_DELAY`는 8.0이다 (같은 저장소의 `_constants.py`)','`pow(2.0, nb_retries)`: 2를 재시도 횟수만큼 거듭 곱한다. 그래서 0.5, 1, 2, 4, 8로 늘어난다','`min(..., MAX_RETRY_DELAY)`: 8초를 넘지 않게 자른다. 여기까지가 **지수 백오프**','`jitter = 1 - 0.25 * random()`: 0.75와 1 사이의 수를 무작위로 하나 뽑는다','`timeout = sleep_seconds * jitter`: 기다릴 시간에 그 수를 곱한다. 이것이 **무작위 지연**','캡처의 주석에는 "0.5초 안팎"이라고 적혀 있지만, 식은 0~25%를 줄이는 계산입니다. 이 글은 식을 기준으로 적었습니다')
b+=IMG(10,'목_10_도식_지수_백오프와_무작위_지연.png','지수 백오프와 무작위 지연: 재시도마다 기준 대기 시간이 0.5초, 1초, 2초, 4초로 두 배씩 늘고 8초에서 멈춘다. 실제 대기 시간은 기준의 75~100% 사이에서 무작위로 정해진다. 이번 실행에서 나온 값은 0.42초, 0.96초, 1.61초, 3.76초')
b+=P('**왜 간격을 늘릴까요.**','AWS의 Builders\' Library는','재시도를 "이기적인" 행동이라고 부릅니다.','내 요청을 한 번 더 처리해 달라고','서버에 일을 더 얹는 것이기 때문입니다.')
b+=P('그래서 시도할 때마다 대기 시간을 늘립니다.','이것이 백오프이고,','두 배씩 늘리면 지수 백오프입니다.')
b+=P('**왜 무작위로 흔들까요.**','실패한 요청들이 모두 똑같이 1초 뒤에 다시 오면','1초 뒤에 또 한꺼번에 몰립니다.')
b+=P('같은 글은 백오프에 무작위성을 조금 섞어','재시도를 시간상으로 흩어 놓으라고 설명합니다.','이것을 지터(jitter)라고 부릅니다.')
b+=H2('4-2. SDK 없이 직접 호출할 때')
b+=P('문서의 Retries 절은 이 문장으로 끝납니다.','"**SDK 없이 호출한다면 x-should-retry와 retry-after를 직접 따르고, 백오프와 재시도 한도를 둬라.**"')
b+=P('원리를 보려고 그대로 짜 봤습니다.','진짜 Claude API에 보내는 코드가 아니라','**529를 흉내 내는 테스트 서버**에 보내는 연습용입니다.')
b+=TABLE(['파일','하는 일'],[
['`fake_api.py`','내 PC 안에서 도는 테스트 서버. 처음 몇 번은 529를, 그 뒤로는 200을 돌려준다'],
['`retry_demo.py`','"독서 노트를 세 줄로 요약해 줘"라는 요청을 보내고, 529를 받으면 기다렸다가 다시 보낸다']])
b+=P('먼저 `retry_demo.py`의 설정과 판단 부분입니다.')
b+=CODE('''import random
import time

import requests

URL = "http://127.0.0.1:8529/v1/messages"  # 로컬 테스트 서버 (fake_api.py)
MAX_RETRIES = 4       # 재시도 한도: 처음 1번 + 재시도 4번 = 최대 5번
INITIAL_DELAY = 0.5   # 첫 대기 시간(초)
MAX_DELAY = 8.0       # 대기 시간 상한(초)
rng = random.Random(529)  # 글에 실을 결과가 매번 같도록 씨앗을 고정했다


def should_retry(resp: requests.Response) -> bool:
    """다시 보내도 되는 응답인지 판단한다."""
    flag = resp.headers.get("x-should-retry")
    if flag == "true":
        return True
    if flag == "false":
        return False
    return resp.status_code in (408, 409, 429) or resp.status_code >= 500''',[('MAX_RETRIES = 4',OR),('"x-should-retry"',OR)])
b+=BOX('**줄 단위로 보면**','`URL`: 요청을 보낼 주소. 127.0.0.1은 내 PC 자신이다','`MAX_RETRIES = 4`: 처음 한 번에 재시도 네 번을 더해 최대 다섯 번 보낸다. 한도가 없으면 장애 내내 서버를 두드리게 된다','`INITIAL_DELAY`, `MAX_DELAY`: SDK와 같은 0.5초와 8초로 맞췄다','`random.Random(529)`: 무작위 값의 씨앗을 고정했다. 글에 실은 결과가 다시 실행해도 같게 나오도록 한 것이다. 실제로 쓸 때 고정하면 모두 같은 값이 나와 흩어 놓는 의미가 없어진다','`should_retry`: 서버가 `x-should-retry` 헤더로 알려 주면 그대로 따른다. 없으면 408·409·429와 500 이상만 다시 보낸다','400이나 401처럼 내 요청이 틀린 경우는 다시 보내도 결과가 같으므로 다시 보내지 않는다')
b+=P('다음은 기다릴 시간을 정하는 함수입니다.')
b+=CODE('''def wait_seconds(retry_no: int, retry_after: str | None) -> tuple[float, str]:
    """몇 초 기다릴지 정한다. 서버가 알려 주면 그대로, 아니면 지수 백오프와 무작위 지연."""
    if retry_after is not None:
        return float(retry_after), "서버가 알려 준 시간"
    base = min(INITIAL_DELAY * pow(2.0, retry_no), MAX_DELAY)  # 0.5 → 1 → 2 → 4 → 8
    return base * (1 - 0.25 * rng.random()), f"기준 {base:g}초"''',[('pow(2.0, retry_no)',OR),('(1 - 0.25 * rng.random())',OR)])
b+=BOX('**줄 단위로 보면**','`retry_after`가 있으면 계산하지 않고 그 값을 쓴다. 서버가 알려 준 시간이 먼저다','`pow(2.0, retry_no)`: 재시도 번호(0부터)만큼 2를 거듭 곱한다','`min(..., MAX_DELAY)`: 8초에서 멈춘다','`1 - 0.25 * rng.random()`: 0.75와 1 사이의 수를 뽑아 곱한다','돌려주는 값은 두 개다. 기다릴 초와, 화면에 찍을 설명 글자. `tuple[float, str]`이 그 뜻이다')
b+=P('마지막으로 요청을 보내는 부분입니다.')
b+=CODE('''def ask(payload: dict) -> dict:
    start = time.monotonic()
    for retry_no in range(MAX_RETRIES + 1):
        resp = requests.post(URL, json=payload, timeout=10)
        t = time.monotonic() - start
        if resp.status_code == 200:
            print(f"[{t:5.2f}s] 시도 {retry_no + 1}: 200 성공")
            return resp.json()
        err = resp.json()
        what = f"{resp.status_code} {err['error']['type']} ({err['request_id']})"
        print(f"[{t:5.2f}s] 시도 {retry_no + 1}: {what}")
        if not should_retry(resp):
            raise RuntimeError(f"다시 보내지 않는 오류입니다: {what}")
        if retry_no == MAX_RETRIES:
            raise RuntimeError(f"재시도 {MAX_RETRIES}번을 모두 썼습니다: {what}")
        sec, why = wait_seconds(retry_no, resp.headers.get("retry-after"))
        print(f"          {sec:.2f}초 기다립니다 ({why})")
        time.sleep(sec)
    raise AssertionError("여기까지 오지 않는다")


result = ask({
    "model": "test",
    "max_tokens": 100,
    "messages": [{"role": "user", "content": "독서 노트를 세 줄로 요약해 줘"}],
})
print(result["content"][0]["text"])''',[('raise RuntimeError',OR),('time.sleep(sec)',OR)])
b+=BOX('**줄 단위로 보면**','`time.monotonic()`: 경과 시간을 재는 시계. 시작 시각을 적어 두고 뺄셈으로 몇 초 지났는지 구한다','`for retry_no in range(MAX_RETRIES + 1)`: 0부터 4까지 다섯 번 돈다','`requests.post(..., timeout=10)`: 요청을 보낸다. 10초 안에 응답이 없으면 예외가 난다','200이면 결과를 돌려주고 끝낸다','아니면 오류 JSON에서 `error.type`과 `request_id`를 꺼내 한 줄로 남긴다. 문의할 때 필요한 것이 이 request ID다','`should_retry`가 False면 바로 멈춘다','한도를 다 썼으면 `RuntimeError`로 멈춘다. 조용히 넘어가지 않고 어떤 오류였는지 남긴다','그 밖에는 `wait_seconds`가 정한 만큼 쉬고 다시 돈다')
b+=P('테스트 서버 `fake_api.py`는','파이썬 표준 라이브러리만으로 만들었습니다.','따라 해 볼 분을 위해 전체를 싣습니다.')
b+=CODE('''import argparse
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

parser = argparse.ArgumentParser()
parser.add_argument("--fail", type=int, default=3)
parser.add_argument("--retry-after", type=int, default=None)
parser.add_argument("--no-retry", action="store_true")
parser.add_argument("--port", type=int, default=8529)
args = parser.parse_args()

count = 0  # 지금까지 받은 요청 수


class Handler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        global count
        count += 1
        self.rfile.read(int(self.headers.get("content-length", 0)))  # 요청 본문은 읽고 버린다
        if count <= args.fail:
            # Claude API 오류 응답과 같은 모양: type / error.type / error.message / request_id
            body = {
                "type": "error",
                "error": {"type": "overloaded_error", "message": "(local test) overloaded"},
                "request_id": f"req_test_{count:04d}",
            }
            self.send_response(529)
            if args.retry_after is not None:
                self.send_header("retry-after", str(args.retry_after))
            if args.no_retry:
                self.send_header("x-should-retry", "false")
        else:
            body = {
                "type": "message",
                "content": [{"type": "text", "text": "(local test) 요약 결과가 들어오는 자리"}],
            }
            self.send_response(200)
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *a) -> None:  # 서버 쪽 접속 로그는 끈다
        pass


HTTPServer(("127.0.0.1", args.port), Handler).serve_forever()''',[('self.send_response(529)',OR),('"overloaded_error"',OR)])
b+=TABLE(['옵션','하는 일'],[
['`--fail 3`','처음 3번은 529, 그 뒤로는 200을 돌려준다'],
['`--retry-after 2`','529 응답에 `retry-after: 2` 헤더를 붙인다'],
['`--no-retry`','529 응답에 `x-should-retry: false` 헤더를 붙인다'],
['`--port 8529`','서버가 쓸 포트 번호']])
b+=BOX('오류 본문의 틀(`type`, `error.type`, `error.message`, `request_id`)은 문서의 오류 응답 예시를 따랐습니다','`message`의 `(local test) overloaded`와 `req_test_0001` 같은 값은 제가 테스트용으로 넣은 글자입니다. 진짜 API의 문구가 아닙니다')
b+=H2('4-3. 실행해 본 결과')
b+=IMG(11,'목_11_실행결과_529_재시도.png','retry_demo.py 실행 결과 두 가지: ① 테스트 서버가 처음 3번만 529를 낼 때 — 0.42초, 0.96초, 1.61초를 기다리며 다시 보내 네 번째에 200 성공 ② 계속 529를 낼 때 — 3.76초까지 기다린 뒤 다섯 번째에도 529여서 RuntimeError: 재시도 4번을 모두 썼습니다',S_X)
b+=P('①에서는 네 번째 시도에 성공했습니다.','기다린 시간은 0.42초, 0.96초, 1.61초.','기준(0.5, 1, 2)보다 조금씩 짧습니다.')
b+=P('②에서는 한도인 네 번을 다 쓰고 멈췄습니다.','**끝없이 다시 보내지 않고,','어떤 오류로 멈췄는지 남기고 끝납니다.**')
b+=P('서버가 헤더로 알려 주는 경우도 해 봤습니다.')
b+=CODE('''$ python fake_api.py --fail 1 --retry-after 2
$ python retry_demo.py
[ 0.00s] 시도 1: 529 overloaded_error (req_test_0001)
          2.00초 기다립니다 (서버가 알려 준 시간)
[ 2.00s] 시도 2: 200 성공
(local test) 요약 결과가 들어오는 자리''',[('2.00초 기다립니다',OR)])
b+=CODE('''$ python fake_api.py --fail 99 --no-retry
$ python retry_demo.py
[ 0.00s] 시도 1: 529 overloaded_error (req_test_0001)
Traceback (most recent call last):
  ...
RuntimeError: 다시 보내지 않는 오류입니다: 529 overloaded_error (req_test_0001)''',[('RuntimeError',OR)])
b+=TABLE(['서버가 붙인 헤더','코드가 한 일'],[
['`retry-after: 2`','계산한 값 대신 2초를 기다렸다'],
['`x-should-retry: false`','기다리지 않고 바로 멈췄다']])
b+=BOX('위 두 상자도 실제로 실행한 출력입니다. 서버는 다른 터미널에 켜 두고 실행하며, Traceback의 가운데 줄은 줄였습니다','두 헤더는 제 테스트 서버가 붙인 것입니다. 진짜 Claude API가 529 응답에 이 헤더를 붙이는지는 확인하지 못했습니다. 문서에는 "헤더가 있으면 따른다"고만 적혀 있습니다')
b+=HR()
b+=H1('5. 다시 보내도 되는 일인가')
b+=P('노트의 529 칸은 이 문장으로 끝납니다.')
b+=Q('자동화에서는 실패를 0으로 만들려고 하기보다,','일시적 실패가 생겨도 안전하게 재시도되고','중복 실행되지 않게 만드는 것이 중요하다.')
b+=P('재시도는 같은 요청을 한 번 더 보내는 일입니다.','그래서 **한 번 더 보내도 괜찮은 요청인지**를','먼저 봐야 합니다.')
b+=TABLE(['요청의 종류','한 번 더 보내면','예'],[
['결과만 받아 오는 요청','결과를 한 번 더 받을 뿐이다','독서 노트 요약 받기'],
['바깥에 흔적을 남기는 요청','같은 일이 두 번 일어날 수 있다','글 발행, 메일 발송, 결제']])
b+=P('AWS의 같은 글도 이 점을 짚습니다.','실패나 시간 초과가 났다고 해서','그 일이 일어나지 않았다는 뜻은 아니라는 것입니다.','응답만 못 받았을 수도 있습니다.')
b+=BOX('**제안 (공식 문서의 문장이 아니라 제 정리입니다)**','요약을 받아 오는 호출은 다시 보내도 결과를 한 번 더 받을 뿐입니다','그 결과로 발행이나 발송을 하는 단계는, 다시 보내기 전에 이미 됐는지부터 확인합니다','재시도를 여러 층에 겹쳐 넣지 않습니다. SDK가 3번 시도하는데 그 바깥에서 내 코드가 또 5번 시도하면, 최악의 경우 호출은 3×5=15번이 됩니다')
b+=HR()
b+=H1('6. 장애 중에 하지 않을 일')
b+=P('같은 노트의 바로 위 칸에는','사례가 하나 적혀 있습니다.')
b+=Q('Vercel의 "Continue with GitHub"가 무한 로딩되었을 때','프로젝트 코드나 환경변수 문제라고 단정하면 안 된다.','당시 GitHub Web/API, Git Operations, Webhooks 등이','동시에 장애 상태였고 Vercel 쪽도 성능 저하가 있었다.')
b+=P('529는 아니었지만 교훈은 같습니다.','그때 적어 둔 원칙 네 가지입니다.')
b+=TABLE(['순서','노트에 적어 둔 원칙'],[
['1','먼저 공식 Status 페이지를 확인한다'],
['2','장애 중에는 앱 연결 해제, 토큰 초기화, 저장소 공개 전환 같은 큰 조치를 하지 않는다'],
['3','장애가 해결된 뒤 잠시 기다리고 새 탭에서 다시 시도한다'],
['4','그 뒤에도 계속되면 시크릿 창, 확장 프로그램, 팝업·쿠키, 설치된 앱 권한을 확인한다']])
b+=P('노트에는 이렇게도 적혀 있습니다.','"**성급한 조치가 가장 위험하다.**"')
b+=P('원인이 바깥에 있는데 내 설정을 뜯어고치면','장애가 끝난 뒤에 되돌릴 것이 더 늘어납니다.','**529를 봤을 때도 마찬가지입니다.**','API 키를 다시 만들거나 코드를 갈아엎기 전에','상태 페이지를 먼저 봅니다.')
b+=HR()
b+=H1('7. 노트의 여섯 줄을 다시 보면')
b+=IMG(12,'목_12_정리카드.png','정리 카드: 8월 노트의 대응 순서 여섯 줄과 공식 문서 대조. 1 상태 페이지 확인, 2 잠시 후 재시도, 3 지수 백오프와 무작위 지연은 529에 맞음. 4 동시 요청 수 축소와 5 요청 크기·빈도 확인은 429·413 쪽. 6 계정 한도는 529와 무관하고 문의할 때는 request ID를 함께. 새로 안 것: Claude Code에서는 /model로 모델을 바꿀 수 있다')
b+=TABLE(['노트의 순서','공식 문서와 맞춰 본 결과'],[
['1. API 상태 페이지 확인','맞음. Claude Code 문서의 첫 번째 대응이 status.claude.com 확인이다'],
['2. 잠시 후 재시도','맞음. 몇 분 뒤 다시 시도한다. Claude Code는 이미 자동으로 재시도한 뒤에 메시지를 띄운다'],
['3. 지수 백오프와 무작위 지연','맞음. 공식 SDK가 0.5~8초 지수 백오프로 재시도한다. SDK 없이 호출하면 직접 넣어야 한다'],
['4. 동시 요청 수 축소','529 항목에는 없다. 사용량이 급격히 늘면 429가 날 수 있다는 설명이 따로 있다'],
['5. 요청 크기와 빈도 확인','529 항목에는 없다. 크기 초과는 413, 빈도 한도는 429로 번호가 다르다'],
['6. 계정 한도와 제공자 지원 확인','529는 사용량 한도가 아니라고 적혀 있다. 문의할 때는 request ID를 함께 보낸다'],
['(노트에 없던 것)','Claude Code에서는 `/model`로 다른 모델로 바꿔 계속 작업할 수 있다']])
b+=P('틀린 줄은 없었습니다.','다만 **4~6번은 529보다는','429(내 한도)를 만났을 때 볼 항목**에 가깝습니다.')
b+=BOX('**확인된 것과 확인되지 않은 것**','확인됨(공식 문서): 529의 뜻(전체 사용자의 트래픽), 529는 사용량 한도가 아니라는 문장, Claude Code의 대응 세 가지와 자동 재시도(최대 10번), SDK의 기본 재시도 2번과 0.5~8초 백오프, 512~599가 배정되지 않은 번호라는 것','확인됨(소스 코드): SDK의 대기 시간 계산식, 529에 해당하는 `OverloadedError`','확인됨(실행): 테스트 서버를 상대로 한 재시도 코드의 동작 네 가지','제 기록: 8월 노트의 뜻 두 문장, 대응 순서 여섯 줄, 로그인 무한 로딩 사례','추론: Claude API가 529라는 번호를 쓰는 이유, 5번 절의 제안','확인하지 못함: 진짜 529를 받은 화면, Claude Code의 재시도 표시와 `/model` 전환 화면, 529 응답의 실제 `message` 문구와 헤더, SDK를 설치해 실행한 결과')
b+=HR()
b+=H1('알게 된 것')
b+=P('**529는 고칠 것이 아니라 기다릴 것이었습니다.**','번호가 5로 시작하면 서버 쪽 사정이고,','그중에서도 529는 모두가 함께 겪는 혼잡입니다.')
b+=P('**429와 529를 나누면 할 일이 갈립니다.**','429는 내 사용량을 보고,','529는 상태 페이지를 봅니다.')
b+=P('**재시도에는 한도를 둡니다.**','끝없이 두드리지 않고,','다시 보내도 되는 일인지부터 봅니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[Claude Code 공식 문서 - Error reference (API Error: Repeated 529 Overloaded errors)|https://code.claude.com/docs/en/errors#api-error-repeated-529-overloaded-errors]]')
b+=P('[[Claude Code 공식 문서 - Error reference (Automatic retries)|https://code.claude.com/docs/en/errors#automatic-retries]]')
b+=P('[[Claude API 공식 문서 - Claude API errors|https://platform.claude.com/docs/en/api/errors]]')
b+=P('[[Claude Status|https://status.claude.com/]]')
b+=P('[[IANA - HTTP Status Code Registry|https://www.iana.org/assignments/http-status-codes/http-status-codes.xhtml]]')
b+=P('[[GitHub - anthropics/anthropic-sdk-python (_base_client.py 913~937번 줄)|https://github.com/anthropics/anthropic-sdk-python/blob/f1edcd7d751a4cd6d72cf8b6454930d8aab2c97c/src/anthropic/_base_client.py#L913-L937]]')
b+=P('[[LangChain 레퍼런스 - ChatAnthropic max_retries|https://reference.langchain.com/python/langchain-anthropic/chat_models/ChatAnthropic/max_retries]]')
b+=P('[[AWS Builders\' Library - 시간 제한, 재시도 및 지터를 사용한 백오프|https://aws.amazon.com/ko/builders-library/timeouts-retries-and-backoff-with-jitter/]]')
b+=P('#Claude #ClaudeCode #클로드코드 #529오류 #Overloaded #overloaded_error #API오류 #지수백오프 #재시도 #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/thu/2026-12-03_목_Claude_529_Overloaded_오류_해결.html'))
print('ok')
