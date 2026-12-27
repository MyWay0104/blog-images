from lib import *
# 대표 예시: 독서 노트 문장 5개("오늘은 소설을 읽고 문장을 옮겨 적었다" 등)로 다음 단어 표를 만들어 문장을 잇는 next_word.py. GPT를 실행한 것이 아니라 원리를 보려고 만든 예제다.
T='[AI활용] GPT 뜻: Generative Pre-trained Transformer와 ChatGPT의 차이'
S_RUN='실제로 실행한 출력을 옮겨 그린 터미널 화면(Python 3.13.18, 리눅스, 2026-12-27 실행)'
S_PDF='출처: OpenAI 논문 Improving Language Understanding by Generative Pre-Training(2018, PDF)'
b=''
b+=IMG(1,'월_01_썸네일.png','대표 이미지(썸네일)')
b+=P('Claude와 이야기하다가','이런 것을 물었습니다.')
b+=Q('gpt는 어떤 말을 줄인거니')
b+=P('매일 쓰는 말인데','세 글자가 무엇의 줄임말인지','바로 답하지 못했습니다.')
b+=P('답은 한 줄입니다.','그런데 그 한 줄이 어디서 왔는지','원문을 따라가 보니 뜻밖의 것이 나왔습니다.')
b+=P('결론부터 적으면,','**==GPT는 Generative Pre-trained','Transformer의 첫 글자입니다.==**')
b+=P('글을 만들어 내고(Generative),','미리 배웠고(Pre-trained),','Transformer라는 구조를 쓴다는 뜻입니다.')
b+=P('그리고 **GPT는 모델의 이름**이고,','**ChatGPT는 그 모델을 쓰는 서비스**입니다.')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-12-27','대상: 논문 Attention Is All You Need(arXiv 1706.03762), OpenAI 논문 Improving Language Understanding by Generative Pre-Training(2018)과 그 공식 저장소, BERT 논문 v1(arXiv 1810.04805), OpenAI 공식 글 2건(2018-06-11, 2019-02-14), OpenAI 도움말 3건, Microsoft Learn 문서 1건','출발점: Claude와 나눈 대화의 질문 한 줄. **답은 위 자료에서 다시 확인했습니다**','확인 방법: 논문의 제목, 초록, 3.1절, 4.1절의 모델 사양, 표 2는 화면으로 직접 읽었습니다. 논문 PDF에 GPT라는 표기가 있는지와 학습 데이터(책 7,000권 이상)는 PDF의 글자를 프로그램으로 읽혀 확인했습니다','직접 실행한 것: 독서 노트 문장 5개로 다음 단어 표를 만들어 문장을 잇는 Python 예제. **GPT를 실행한 것이 아니라 원리를 보려고 만든 작은 예제입니다**','확인하지 못한 것: GPT라는 약어를 누가 처음 썼는지. 제가 찾은 가장 이른 표기만 적었습니다','환경: Python 3.13.18, 리눅스','예시: 독서 노트 문장 5개')
b+=HR()
b+=H1('1. GPT는 세 단어의 첫 글자다')
b+=IMG(2,'월_02_도식_GPT_세_글자의_뜻.png','GPT 세 글자가 답하는 세 가지 질문. G는 Generative로 무엇을 하나에 답한다: 만들어 낸다. 다음에 올 단어(토큰)를 하나씩 예측해 글을 이어 쓴다. P는 Pre-trained로 어떻게 배웠나에 답한다: 미리 배웠다. 답을 달지 않은 많은 글로 먼저 학습해 둔다. T는 Transformer로 어떤 구조인가에 답한다: 구조의 이름이다. 2017년 논문에서 나온, attention만으로 글을 읽는 신경망 구조')
b+=TABLE(['글자','단어','답하는 질문','뜻'],[
['G','Generative','무엇을 하나','글을 만들어 낸다. 다음 토큰을 하나씩 예측한다'],
['P','Pre-trained','어떻게 배웠나','답을 달지 않은 많은 글로 미리 학습했다'],
['T','Transformer','어떤 구조인가','2017년 논문에서 나온 신경망 구조의 이름']])
b+=P('세 단어는 한 번에 만들어진 말이 아닙니다.','**T가 먼저 나왔고,','G와 P가 그 위에 얹혔습니다.**')
b+=P('아래에서 나온 순서대로 봅니다.')
b+=HR()
b+=H1('2. T: Transformer는 2017년 논문에서 나왔다')
b+=IMG(3,'월_03_arXiv_Attention_Is_All_You_Need.png','arXiv의 논문 페이지 윗부분(영어). 분류 Computer Science > Computation and Language, 2017년 6월 12일 제출(v1), 제목 Attention Is All You Need, 저자 여덟 명, 초록의 앞부분. 그때 주로 쓰던 모델은 인코더와 디코더를 둔 순환 신경망이나 합성곱 신경망을 바탕으로 했고, 이 논문은 attention만으로 된 새 구조 Transformer를 제안한다는 내용','출처: arXiv 1706.03762(arxiv.org/abs/1706.03762), 2026-12-27 캡처. 초록은 앞부분만 잘랐습니다')
b+=P('T는 **Transformer**입니다.','2017년 6월에 나온 논문','Attention Is All You Need에서','제안된 구조입니다.')
b+=P('초록의 설명을 옮기면 이렇습니다.')
b+=P('그때 성능이 좋던 모델은','순환 신경망이나 합성곱 신경망을','바탕으로 했습니다.')
b+=P('이 논문은 그 둘을 쓰지 않고','**attention만으로 된 구조**를 제안했습니다.','그 이름이 Transformer입니다.')
b+=P('논문이 실험한 과제는 번역이었습니다.','GPT라는 말은 아직 없던 때입니다.')
b+=HR()
b+=H1('3. G와 P: 2018년 OpenAI 논문의 제목에 있다')
b+=IMG(4,'월_04_OpenAI논문_제목과_초록.png','OpenAI 논문 첫 쪽의 두 부분을 이어 붙인 것(영어). 위는 제목 Improving Language Understanding by Generative Pre-Training. 아래는 초록의 앞부분으로, 라벨이 없는 다양한 글로 언어 모델을 generative pre-training 하고 이어서 과제마다 discriminative fine-tuning을 하면 큰 향상을 얻을 수 있음을 보인다는 내용',S_PDF+' 1쪽, 2026-12-27 캡처. 저자 줄은 빼고 제목과 초록 앞부분을 이어 붙였습니다')
b+=P('OpenAI는 2018년 6월 11일 글에서','논문 한 편을 소개했습니다.')
b+=P('논문 제목의 뒷부분이','**Generative Pre-Training**입니다.','G와 P가 여기서 나옵니다.')
b+=IMG(5,'월_05_OpenAI글_2018_두_아이디어의_결합.png','OpenAI 공식 글의 세 부분을 이어 붙인 것(영어). 맨 위는 날짜 June 11, 2018과 제목 Improving language understanding with unsupervised learning. 가운데는 첫 문단으로, 여러 언어 과제에서 최고 수준의 결과를 얻었고 이 방법은 이미 있던 두 아이디어인 transformers와 unsupervised pre-training을 합친 것이라는 내용. 아래는 방법 설명의 앞부분으로, 시스템은 두 단계로 동작하며 먼저 아주 많은 데이터로 transformer 모델을 비지도 방식으로 학습하고(언어 모델링을 학습 신호로 쓴다) 그다음 훨씬 작은 지도 학습 데이터로 fine-tuning 한다는 내용','출처: OpenAI 공식 글 Improving language understanding with unsupervised learning(2018-06-11, openai.com/index/language-unsupervised), 2026-12-27 캡처. 로고 줄과 그림은 빼고 세 부분을 이어 붙였습니다')
b+=P('그 글은 방법을 이렇게 소개합니다.')
b+=P('**이미 있던 두 가지 아이디어를 합쳤다.**','하나는 transformers이고,','다른 하나는','unsupervised pre-training이다.')
b+=P('2번에서 본 구조(T) 위에','배우는 방법을 얹었다는 말입니다.')
b+=P('방법은 두 단계입니다.')
b+=IMG(6,'월_06_도식_먼저_배우고_나중에_맞춘다.png','OpenAI 2018년 논문의 방법을 두 단계로 그린 도식. 1단계 pre-training: 쓰는 글은 답(라벨)이 달리지 않은 많은 글, 하는 일은 앞의 토큰들을 보고 다음 토큰 맞히기, 논문의 데이터는 책 7,000권 이상(BooksCorpus). 화살표 다음 2단계 fine-tuning: 쓰는 글은 답(라벨)이 달린 작은 데이터, 하는 일은 문장 분류나 질의응답 같은 과제 하나에 맞추기, 논문은 모델 구조를 거의 바꾸지 않는다고 적었다. GPT의 P(Pre-trained)는 1단계를 가리킨다')
b+=TABLE(['단계','쓰는 글','하는 일'],[
['1단계 pre-training','답(라벨)이 달리지 않은 많은 글','앞의 토큰들을 보고 다음 토큰 맞히기'],
['2단계 fine-tuning','답(라벨)이 달린 작은 데이터','분류, 질의응답 같은 과제 하나에 맞추기']])
b+=P('**P(Pre-trained)는 1단계를 가리킵니다.**','과제에 맞추기 전에','먼저 배워 두었다는 뜻입니다.')
b+=P('논문은 1단계에 쓴 글이','책 7,000권 이상이라고 적었습니다.','(BooksCorpus라는 데이터)')
b+=P('G(Generative)는 논문에서','discriminative와 짝을 이루는 말입니다.')
b+=P('정답 라벨을 고르는 학습이 아니라,','글을 이어서 만들어 내는 방식으로','미리 배운다는 뜻으로 읽었습니다.','(이 문단은 제 해석입니다)')
b+=HR()
b+=H1('4. 그런데 그 논문에는 GPT라는 말이 없다')
b+=P('여기서 뜻밖의 것을 봤습니다.')
b+=P('논문 PDF에서 GPT라는 글자를 찾아봤는데','**나오지 않았습니다.**')
b+=P('결과 표에서 자기 모델을 부르는 이름은','이렇습니다.')
b+=IMG(7,'월_07_OpenAI논문_표2_모델_이름.png','OpenAI 논문의 표 2(영어). 자연어 추론 과제의 결과를 다른 방법들과 비교한 표로, 맨 아래 줄에 저자들의 모델이 Finetuned Transformer LM (ours)라는 이름으로 적혀 있다',S_PDF+' 6쪽, 2026-12-27 캡처')
b+=P('**Finetuned Transformer LM (ours)**','fine-tuning한 Transformer 언어 모델.','이름이라기보다 설명에 가깝습니다.')
b+=IMG(8,'월_08_OpenAI저장소_README.png','OpenAI 공식 저장소 finetune-transformer-lm의 README(영어). 상태는 Archive(코드는 있는 그대로 제공하며 업데이트 예정 없음), 제목 finetune-transformer-lm, 논문 Improving Language Understanding by Generative Pre-Training의 코드와 모델이라는 설명, ROCStories Cloze Test 결과를 재현하는 실행 명령, 10번 실행의 정확도 중앙값이 85.8%로 논문의 한 번 실행 값 86.5%보다 조금 낮다는 메모','출처: OpenAI 공식 저장소(github.com/openai/finetune-transformer-lm)의 README, 2026-12-27 캡처')
b+=P('코드를 올린 공식 저장소의 이름도','`finetune-transformer-lm`입니다.','README에도 GPT라는 글자는 없습니다.')
b+=P('그러면 GPT라는 이름은','어디서 보이기 시작할까요.')
b+=IMG(9,'월_09_BERT논문_OpenAI_GPT_표기.png','BERT 논문(v1) 서론의 한 문단(영어). 사전 학습한 언어 표현을 과제에 쓰는 방법을 feature-based와 fine-tuning 두 가지로 나누고, fine-tuning 방식의 예로 the Generative Pre-trained Transformer (OpenAI GPT)를 Radford et al. (2018)이라는 출처와 함께 든다','출처: BERT 논문 v1(arXiv 1810.04805, arxiv.org/html/1810.04805v1), 2026-12-27 캡처')
b+=P('제가 찾은 가장 이른 표기는','넉 달 뒤에 나온 다른 논문에 있습니다.','BERT 논문입니다. (2018년 10월)')
b+=P('이 논문은 OpenAI의 모델을','**the Generative Pre-trained','Transformer (OpenAI GPT)**라고 불렀습니다.')
b+=P('이듬해에는 OpenAI도 이 이름을 씁니다.')
b+=IMG(10,'월_10_OpenAI글_2019_GPT-2.png','OpenAI 공식 글의 두 문단(영어). 우리 모델 GPT-2(GPT의 후속)는 인터넷 글 40GB에서 다음 단어를 예측하도록 학습했다, GPT-2는 파라미터 15억 개의 큰 transformer 기반 언어 모델이며 웹 페이지 800만 개로 학습했다, 앞의 모든 단어가 주어졌을 때 다음 단어를 예측하는 단순한 목표로 학습했다, GPT를 그대로 키운 것으로 파라미터와 데이터가 각각 10배 이상이라는 내용','출처: OpenAI 공식 글 Better language models and their implications(2019-02-14, openai.com/index/better-language-models), 2026-12-27 캡처')
b+=P('2019년 2월의 글에서','새 모델을 **GPT-2**라고 소개하면서','괄호 안에 "GPT의 후속"이라고 적었습니다.')
b+=P('앞 모델을 GPT라고 부른 것입니다.')
b+=IMG(11,'월_11_도식_GPT라는_이름이_붙기까지.png','GPT라는 이름이 붙기까지를 시점 순으로 그린 도식. 2017-06 논문 Attention Is All You Need: Transformer라는 구조가 나왔다. 2018-06 OpenAI 논문: 제목에 Generative Pre-Training이 있다. 본문에서 GPT라는 약어는 찾지 못했다. 표에 적힌 모델 이름은 Finetuned Transformer LM. 2018-10 BERT 논문(다른 연구진): 위 모델을 the Generative Pre-trained Transformer (OpenAI GPT)라고 불렀다. 제가 찾은 가장 이른 표기. 2019-02 OpenAI 공식 글: 새 모델을 GPT-2 (a successor to GPT)라고 소개했다. 이 약어를 누가 처음 썼는지는 확인하지 못했다')
b+=TABLE(['시점','자료','이름 표기'],[
['2017-06','논문 Attention Is All You Need','Transformer'],
['2018-06','OpenAI 논문과 공식 글','Generative Pre-Training(제목), Finetuned Transformer LM(표)'],
['2018-10','BERT 논문 v1','the Generative Pre-trained Transformer (OpenAI GPT)'],
['2019-02','OpenAI 공식 글','GPT-2 (a successor to GPT)']])
b+=P('**이 약어를 누가 처음 썼는지는','확인하지 못했습니다.**','(확인 필요)')
b+=P('제가 확인한 것은 여기까지입니다.','2018년 6월 논문에는 약어가 없고,','2018년 10월 논문에는 있습니다.')
b+=HR()
b+=H1('5. 직접 해 보기: 다음 단어 표로 문장 잇기')
b+=P('세 글자의 뜻을','작은 예제로 만져 봤습니다.')
b+=P('**GPT를 실행한 것이 아닙니다.**','미리 배운 것으로 다음 조각을 고른다는','뼈대만 흉내 낸 것입니다.')
b+=P('독서 노트 문장 5개를 준비했습니다.')
b+=CODE('''NOTES: list[str] = [
    "오늘은 소설을 읽고 문장을 옮겨 적었다",
    "오늘은 시집을 읽고 문장을 옮겨 적었다",
    "주말에는 소설을 읽고 문장을 옮겨 적었다",
    "어제는 수필을 읽고 느낌을 적었다",
    "그제는 수필을 읽고 느낌을 적었다",
]
END = "<끝>"''')
b+=P('먼저 **미리 배우기**입니다.','단어마다 바로 뒤에 온 단어를 셉니다.')
b+=CODE('''def learn(notes: list[str]) -> dict[str, Counter[str]]:
    """미리 배우기: 단어마다 '바로 뒤에 온 단어'를 센다."""
    table: dict[str, Counter[str]] = defaultdict(Counter)
    for note in notes:
        words = note.split() + [END]
        for now, nxt in zip(words, words[1:]):
            table[now][nxt] += 1
    return dict(table)''',[('learn','#ffd43b')])
b+=BOX('**줄 단위로 보면** (파일 `next_word.py`의 `learn`)','`from collections import Counter, defaultdict`(파일 맨 위에 있는 줄): 개수를 세는 `Counter`와, 없는 키를 처음 쓸 때 빈 값을 만들어 주는 `defaultdict`를 가져온다','`table: dict[str, Counter[str]] = defaultdict(Counter)`: 단어를 넣으면 그 뒤에 온 단어별 횟수가 나오는 표다','`note.split() + [END]`: 문장을 띄어쓰기로 나누고 맨 뒤에 끝 표시를 붙인다','`zip(words, words[1:])`: 단어 목록을 한 칸 어긋나게 짝지어 (지금 단어, 다음 단어)를 차례로 꺼낸다','`table[now][nxt] += 1`: 그 짝이 나온 횟수를 하나 올린다','`return dict(table)`: 보통의 `dict`로 바꿔 돌려준다. 없는 단어를 찾을 때 빈 값이 몰래 생기지 않게 하려는 것이다')
b+=P('다음은 **만들어 내기**입니다.','표를 보고 다음 단어를 하나씩 붙입니다.')
b+=CODE('''def pick(counts: Counter[str]) -> str:
    """가장 많이 나온 단어를 고른다. 횟수가 같으면 가나다순으로 앞선 것."""
    return min(counts, key=lambda w: (-counts[w], w))


def generate(table: dict[str, Counter[str]], start: str, limit: int = 12) -> list[str]:
    """만들어 내기: 표를 보고 다음 단어를 하나씩 붙인다."""
    if start not in table:
        raise ValueError(f"표에 없는 단어입니다: {start}")
    words = [start]
    while len(words) < limit:
        nxt = pick(table[words[-1]])
        if nxt == END:
            break
        words.append(nxt)
    return words''',[('generate','#ffd43b'),('pick','#ffd43b')])
b+=BOX('**줄 단위로 보면** (`pick`과 `generate`)','`min(counts, key=lambda w: (-counts[w], w))`: 횟수가 큰 것이 먼저 오도록 음수로 바꿔 비교하고, 횟수가 같으면 글자 순서로 정한다. **같은 입력이면 늘 같은 단어가 나온다**','`if start not in table: raise ValueError(...)`: 배운 적 없는 단어로 시작하면 짐작하지 않고 오류로 멈춘다','`words = [start]`: 시작 단어 하나로 문장을 시작한다','`pick(table[words[-1]])`: **맨 마지막 단어 하나만 보고** 다음 단어를 고른다','`if nxt == END: break`: 끝 표시가 뽑히면 멈춘다','`words.append(nxt)`: 고른 단어를 문장 뒤에 붙이고 다시 반복한다')
b+=P('이 예제는 가장 많이 나온 것만 고릅니다.','그래서 결과가 매번 같습니다.')
b+=P('실제 ChatGPT는 같은 질문에도','답이 달라질 수 있다고','OpenAI 도움말에 적혀 있습니다.')
b+=P('두 가지 단어로 시작해 봤습니다.')
b+=IMG(12,'월_12_터미널_다음_단어_표로_문장_잇기.png','터미널 화면 두 개. 첫째는 python next_word.py 오늘은 의 출력: 배운 문장 5개, 표에 있는 단어 12개. 오늘은 다음은 소설을 1 시집을 1, 소설을 다음은 읽고 2, 읽고 다음은 문장을 3 느낌을 2, 문장을 다음은 옮겨 3, 옮겨 다음은 적었다 3, 적었다 다음은 끝 표시 5. 만든 문장: 오늘은 소설을 읽고 문장을 옮겨 적었다. 노트에 있던 문장인가: True. 둘째는 python next_word.py 어제는 의 출력: 어제는 다음은 수필을 1, 수필을 다음은 읽고 2, 읽고 다음은 문장을 3 느낌을 2, 그 뒤는 같다. 만든 문장: 어제는 수필을 읽고 문장을 옮겨 적었다. 노트에 있던 문장인가: False',S_RUN)
b+=TABLE(['시작 단어','만든 문장','노트에 있던 문장인가'],[
['오늘은','오늘은 소설을 읽고 문장을 옮겨 적었다','있었다 (True)'],
['어제는','어제는 수필을 읽고 문장을 옮겨 적었다','**없었다 (False)**']])
b+=P('"어제는"으로 시작하니','**노트에 없던 문장**이 나왔습니다.')
b+=P('노트에서 수필을 읽은 날은','느낌을 적었습니다.','그런데 예제는 문장을 옮겨 적었다고 썼습니다.')
b+=P('이유는 표에 있습니다.','"읽고" 다음에는 "문장을"이 3번,','"느낌을"이 2번 나왔습니다.')
b+=P('표는 **바로 앞 단어 하나만** 봅니다.','앞에 "수필을"이 있었다는 것을','모릅니다.')
b+=P('만들어 낸다는 것은','노트에 없던 내용도 쓸 수 있다는 뜻입니다.','(이 예제에서 본 것입니다)')
b+=IMG(13,'월_13_도식_표_자리에_Transformer.png','예제에 세 글자를 대어 본 도식. P: 예제에서는 learn(NOTES)가 문장 5개로 다음 단어 표를 미리 만든다. 2018년 논문의 모델은 책 7,000권 이상의 글로 다음 토큰 맞히기를 미리 학습한다. G: 예제에서는 generate(table, start)가 표를 보고 다음 단어를 하나씩 붙인다. 논문의 모델은 다음 토큰의 확률을 계산하고, 그 결과를 하나씩 이어 붙이면 글이 된다. T: 예제에는 없다. 표는 바로 앞 단어 하나만 봐서 앞에 수필이 나왔다는 것을 잊는다. 논문의 모델은 12층 Transformer로 앞에 나온 토큰 여러 개를 함께 보며, 학습은 512토큰 단위로 했다. 예제는 GPT가 아니고 뼈대만 같다')
b+=TABLE(['글자','이 글의 예제','2018년 논문의 모델'],[
['P','`learn(NOTES)`: 문장 5개로 다음 단어 표를 미리 만든다','책 7,000권 이상의 글로 다음 토큰 맞히기를 미리 학습한다'],
['G','`generate()`: 표를 보고 다음 단어를 하나씩 붙인다','다음 토큰의 확률을 계산한다'],
['T','없다. 표는 바로 앞 단어 하나만 본다','12층 Transformer. 앞에 나온 토큰 여러 개를 함께 본다']])
b+=P('**이 표 자리에 Transformer가 들어갑니다.**')
b+=P('논문은 앞의 토큰 k개를 보고','다음 토큰을 맞히게 했다고 적었습니다.','학습은 512토큰 단위로 했습니다.')
b+=P('제 예제는 k가 1인 셈입니다.')
b+=P('배운 적 없는 단어로도 시작해 봤습니다.')
b+=IMG(14,'월_14_터미널_표에_없는_단어로_시작하면.png','터미널 화면. python next_word.py 내일은 을 실행하면 배운 문장 5개, 표에 있는 단어 12개를 출력한 뒤 Traceback이 나오고, 마지막 줄에 ValueError: 표에 없는 단어입니다: 내일은 이 표시된다',S_RUN)
b+=P('"내일은"은 노트에 없는 단어입니다.','표에 없으니 오류로 멈췄습니다.')
b+=P('**미리 배운 것 안에서만 움직입니다.**','P(Pre-trained)의 다른 얼굴입니다.')
b+=P('실제 모델은 글을','토큰이라는 조각으로 나눠 다룹니다.')
b+=P('도움말은 토큰이 단어 하나일 수도,','단어의 일부일 수도 있다고 설명합니다.','논문은 BPE라는 방식으로 나눴다고 적었습니다.')
b+=HR()
b+=H1('6. GPT와 ChatGPT는 같은 말이 아니다')
b+=IMG(15,'월_15_OpenAI도움말_ChatGPT란.png','OpenAI 도움말의 What is ChatGPT and how does it work? 항목 앞부분(영어). ChatGPT는 인터넷이나 앱으로 쓸 수 있는 인공지능 기반 서비스다, 글과 이미지와 소리와 영상을 포함한 많은 정보에서 패턴을 배워 질문과 지시에 답하도록 설계됐다, 학습 중에 모델은 단어들이 문맥에서 함께 나타나는 방식 같은 관계를 분석하고 그 이해를 써서 답을 만들 때 다음에 올 가능성이 가장 큰 단어를 한 번에 하나씩 예측한다는 내용','출처: OpenAI 도움말 How ChatGPT and our foundation models are developed(help.openai.com), 2026-12-27 캡처')
b+=P('OpenAI 도움말은 ChatGPT를','이렇게 설명합니다.')
b+=P('**ChatGPT는 인터넷이나 앱으로 쓰는','인공지능 기반 서비스다.**')
b+=P('같은 문서는 모델이 답을 만들 때','다음에 올 가능성이 큰 단어를','한 번에 하나씩 예측한다고 설명합니다.')
b+=P('5번의 예제와 뼈대가 같습니다.','G가 가리키는 일입니다.')
b+=IMG(16,'월_16_OpenAI도움말_모델_이름_읽는_법.png','OpenAI 도움말 Choosing a model in ChatGPT의 두 부분을 이어 붙인 것(영어). 위는 Overview의 첫 문단: ChatGPT를 열면 메시지 상자에 질문을 입력해 바로 보낼 수 있고, ChatGPT는 이미 모델을 골라 두었으며 모델은 질문에 답하거나 작업을 수행하는 AI라는 내용. 아래는 How to read a model name: GPT-6.1 Terra에서 6.1은 버전이고 Terra는 모델 이름이다, 두 모델이 같은 버전 숫자를 쓸 수도 있다는 설명과 Astra, Sol, Terra, Luna 네 이름의 쓰임새 목록','출처: OpenAI 도움말 Choosing a model in ChatGPT(help.openai.com), 2026-12-27 캡처. 두 부분을 이어 붙였습니다. 모델 이름은 자주 바뀝니다')
b+=P('모델을 고르는 방법을 다룬 도움말에는','이런 설명이 있습니다.')
b+=P('ChatGPT를 열면 **모델이 이미 골라져 있고,','그 모델이 질문에 답한다.**')
b+=P('이름 읽는 법도 나옵니다.','`GPT-6.1 Terra`에서 6.1은 버전이고','Terra는 모델 이름이라고 합니다.')
b+=TABLE(['이름','종류','설명'],[
['GPT','모델','미리 학습해 둔 모델 계열의 이름. 버전 숫자와 모델 이름이 붙는다'],
['ChatGPT','서비스','그 모델을 골라 쓰는 서비스. 웹이나 앱으로 접속한다'],
['GPTs','맞춤 설정','특정 목적에 맞게 설정한 ChatGPT의 한 버전(custom GPTs)']])
b+=P('**ChatGPT에서 Chat을 떼면 GPT라고','생각하면 헷갈립니다.**')
b+=P('GPT는 답을 만드는 모델이고,','ChatGPT는 그 모델을 쓰게 해 주는','서비스입니다.')
b+=P('끝에 s가 붙은 GPTs도 있습니다.')
b+=IMG(17,'월_17_OpenAI도움말_GPTs_종료_공지.png','OpenAI 도움말 GPTs in ChatGPT의 두 부분을 이어 붙인 것(영어). 위는 제목과 소개 문장. 아래는 공지 상자의 첫 문단: custom GPTs는 모든 ChatGPT 요금제에서 종료되고, 만든 사람은 작업 흐름을 plugins로 옮길 수 있으며, 기본 종료 시점은 2026년 12월 11일 태평양 시간 오전 10시(18:00 UTC)이고, 종료 시점이 지나면 custom GPTs는 쓸 수 없지만 기존 대화 기록은 계속 볼 수 있다는 내용','출처: OpenAI 도움말 GPTs in ChatGPT(help.openai.com), 2026-12-27 캡처. 두 부분을 이어 붙였습니다')
b+=P('GPTs는 특정 목적에 맞게 설정한','ChatGPT의 한 버전이라고 합니다.','custom GPTs라고도 부릅니다.')
b+=P('이 문서의 맨 위에는','**종료 공지**가 붙어 있었습니다.')
b+=P('custom GPTs는 모든 요금제에서 종료되고,','기본 종료 시점은 2026년 12월 11일','(태평양 시간 오전 10시)이라고 합니다.')
b+=P('FedRAMP 워크스페이스와','유예가 승인된 Enterprise 워크스페이스는','2027년 2월 28일이라고 적혀 있습니다.')
b+=P('공지의 내용을 옮긴 것입니다.','ChatGPT 화면에서 직접 확인하지는 않았습니다.')
b+=IMG(18,'월_18_도식_GPT_ChatGPT_GPTs.png','GPT, ChatGPT, GPTs를 나란히 놓은 도식. GPT는 모델: OpenAI가 내놓는 모델 계열의 이름으로 미리 학습해 둔 모델이다. 예는 GPT-2, GPT-6.1 Terra로 버전 숫자와 모델 이름이 붙는다. ChatGPT는 서비스: 그 모델을 골라 쓰는 서비스로 웹이나 앱으로 접속한다. 질문을 보내면 ChatGPT가 이미 골라 둔 모델이 답한다. GPTs는 맞춤 설정: 특정 목적에 맞게 설정한 ChatGPT의 한 버전(custom GPTs)으로, 2026-12-11에 종료한다고 공지됐고 유예가 승인된 일부는 2027-02-28이다')
b+=P('하나 더 있습니다.','디스크 이야기에 나오는 GPT는','전혀 다른 말입니다.')
b+=P('Microsoft 문서에서 GPT는','**GUID 파티션 테이블**','(GUID Partition Table)입니다.')
b+=P('글자만 같습니다.')
b+=HR()
b+=H1('7. 정리')
b+=IMG(19,'월_19_도식_정리.png','정리 카드. 1. GPT = Generative Pre-trained Transformer. 2. G 만들어 낸다, P 미리 배웠다, T 구조의 이름(2017년 논문). 3. 2018년 OpenAI 논문의 제목은 Generative Pre-Training. 본문에서 GPT라는 약어는 찾지 못했다. 4. GPT는 모델, ChatGPT는 그 모델을 쓰는 서비스. 5. 디스크의 GPT(GUID 파티션 테이블)는 글자만 같은 다른 말')
b+=P('처음 질문의 답은 한 줄이었습니다.','GPT는 Generative Pre-trained','Transformer의 줄임말입니다.')
b+=P('원문을 따라가며 알게 된 것은','이 이름이 한 번에 붙지 않았다는 점입니다.')
b+=P('구조(T)가 2017년에 먼저 나왔고,','배우는 방법(G, P)이 2018년에 얹혔고,','약어는 그 뒤에 보이기 시작했습니다.')
b+=P('그리고 GPT는 모델,','ChatGPT는 그 모델을 쓰는 서비스입니다.')
b+=P('다음 글에서는','GPT가 Transformer에서','디코더만 가져다 쓰는 이유를 봅니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[논문 Attention Is All You Need (arXiv 1706.03762)|https://arxiv.org/abs/1706.03762]]')
b+=P('[[OpenAI 논문 Improving Language Understanding by Generative Pre-Training (PDF)|https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf]]')
b+=P('[[OpenAI 글 Improving language understanding with unsupervised learning (2018-06-11)|https://openai.com/index/language-unsupervised/]]')
b+=P('[[OpenAI 공식 저장소 finetune-transformer-lm|https://github.com/openai/finetune-transformer-lm]]')
b+=P('[[BERT 논문 v1 (arXiv 1810.04805)|https://arxiv.org/html/1810.04805v1]]')
b+=P('[[OpenAI 글 Better language models and their implications (2019-02-14)|https://openai.com/index/better-language-models/]]')
b+=P('[[OpenAI 도움말 How ChatGPT and our foundation models are developed|https://help.openai.com/en/articles/7842364-how-chatgpt-and-our-foundation-models-are-developed]]')
b+=P('[[OpenAI 도움말 Choosing a model in ChatGPT|https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt]]')
b+=P('[[OpenAI 도움말 GPTs in ChatGPT|https://help.openai.com/en/articles/8554407-gpts-in-chatgpt]]')
b+=P('[[Microsoft Learn Windows 및 GPT FAQ|https://learn.microsoft.com/ko-kr/windows-hardware/manufacture/desktop/windows-and-gpt-faq]]')
b+=P('#GPT #GPT뜻 #ChatGPT #Transformer #GenerativePretrainedTransformer #생성형AI #LLM #AI용어 #AI활용 #AI입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/mon/2026-12-28_월_GPT_뜻과_ChatGPT_차이.html'))
print('ok')
