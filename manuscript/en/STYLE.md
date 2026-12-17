# 영문판 번역 기준 (초안 v0)

2026-12-14 작성. 『딥러닝의 이론적 배경』 영문판을 옮길 때 지킬 기준이다. 결정이 확정되면 이 문서를 고치고, 영문 TeX 트리를 만들 때 저장소(`TB-of-DL/en/`)에도 같은 내용을 둔다.

- 기준 원고: `sswu-prism-lab/TB-of-DL` main `d44eeea` (2026-12-14, #16 머지 직후)
- 함께 쓰는 파일: `glossary.tsv` (이 폴더; 프로젝트 문서 `claude/영문판_용어집.tsv`는 같은 내용의 요약판)

---

## 0. 결정 사항 (2026-12-14 확정)

| # | 항목 | 결정 |
|---|---|---|
| D1 | 책 제목 | *Theoretical Foundations of Deep Learning* |
| D2 | 소속 | Department of AI Convergence, Sungshin Women's University |
| D3 | 철자 | 미국식 (normalization, behavior, modeling) |
| D4 | 라이선스 | CC BY-NC-ND 4.0 International |
| D5 | 독자 지칭 | the reader (한국어판이 "여러분"을 "독자"로 바꾼 방침과 같게) |
| D6 | 한국어 예문 | 한국어를 그대로 두고 로마자와 뜻을 붙임 (6절) |
| D7 | 5권 부제 | Trustworthiness and Scope ("범위" = scope) |

부·장 제목의 영문안은 7절에 있다.

---

## 1. 원칙

1. **원문이 기준이다.** 영문은 기록해 둔 한국어 커밋에서 옮기고, 장마다 그 커밋을 파일 머리에 적는다. 한국어판이 바뀌면 `git diff 기준커밋..HEAD -- chapters/CHxx.tex`로 바뀐 문단만 다시 옮긴다.
2. **문단을 맞춘다.** 한국어 문단 하나를 영어 문단 하나로 옮기고 순서를 바꾸지 않는다. 문단 안에서 문장을 나누거나 합치는 것은 괜찮다. 이렇게 해야 diff가 영문 위치로 그대로 이어진다.
3. **수식은 건드리지 않는다.** 수식 원문은 한 글자도 바꾸지 않는다. 예외는 수식 안의 한글(`\text{학습}` 등, 52개 파일 393곳)뿐이며 영어로 옮긴다. 번역 중 수식 오류를 발견하면 고치지 말고 따로 적어 두었다가 한국어판에서 먼저 고친 뒤 옮긴다.
4. **라벨과 구조는 그대로 둔다.** `\labsec`·`\labeq` 등 모든 라벨, 파일명, 그림 파일명, 장·절·항 구성을 바꾸지 않는다. 그래야 번호와 참조가 한국어판과 같다.
5. **더하지도 빼지도 않는다.** 설명을 보태거나 줄이지 않는다. 영어 독자를 위해 꼭 필요한 조정(6절)만 한다.
6. **확신의 강도를 그대로 옮긴다.** 이 책은 단정의 세기를 정밀하게 고른다. "우리가 아는 한 없다"는 *to our knowledge, none exists*이지 *none exists*가 아니다. "시사한다"(*suggests*)와 "보인다"(*shows*), "보장한다"(*guarantees*)를 섞지 않는다. 수치·단위·유효숫자는 원문 그대로 둔다.
7. **정리의 가정과 증명 수준을 지킨다.** 진술의 가정, 양화사(모든·어떤·거의 모든), 부등호 방향, 증명 수준 표지를 그대로 옮긴다.
8. **기술 서술과 규범 판단을 섞지 않는다.** 특히 8–9부에서 원문이 둘을 나눈 자리는 영문에서도 나눈다. 원문에 없는 규범 어휘(should, must 등)를 더하지 않는다.
9. **영어 원문이 있는 인용은 원문으로 되돌린다.** 번역 인용을 다시 영어로 옮기지 말고 원문을 찾아 확인한 뒤 짧게 싣는다. 출처 표기도 함께 확인한다(10절 1번).
10. **인용·각주·그림·정리류의 순서를 바꾸지 않는다.** 웹판과 PDF의 번호(참고문헌 번호 포함)를 한국어판의 조판 결과에서 그대로 가져오기 때문이다. 문장을 고쳐 쓰더라도 한 문단 안의 `\sidecite` 순서를 원문과 같게 둔다.
11. **일부러 남기는 한국어는 `\korean{…}`로 감싼다.** 검사 도구가 그 밖의 한글을 모두 오류로 잡는다.
12. **파일 첫 줄에 기준을 적는다:** `% translated-from: <커밋> chapters/CHxx.tex`.

---

## 2. 문체

- **목소리:** 저자는 *we*, 독자는 *the reader*(D5). "…하라"는 명령형(*Show that …*, *Report …*). 축약형(*don't*)은 쓰지 않는다.
- **시제:** 서술은 현재형. 역사 일화는 과거형.
- **"이 장/절/항":** *this chapter / this section*. 항(N.M.K)도 보통 *this section*이라 하고, 바로 위 절과 견줄 때만 *this subsection*을 쓴다.
- **"첫째, 둘째":** *First, … Second, …*
- **따옴표:** TeX의 ``…''(겹), `…'(홑). 마침표와 쉼표는 닫는 따옴표 안에 둔다(미국식). 한국어판이 홑따옴표로 적은 논문·책 제목은 원제를 겹따옴표로 싣는다.
- **제목:** 장·절·항 제목과 그림·표의 짧은 캡션(목차용)은 제목식 대문자(Title Case), 상자 제목은 첫 낱말만 대문자.
- **가운뎃점:** 한국어판이 낱말 사이에 넣은 `$\cdot$`(초기화$\cdot$정규화)는 수식이 아니라 가운뎃점이다. 영어에서는 쉼표, *and*, 슬래시로 옮긴다(검사 도구도 이 꼴은 대조에서 뺀다). 수식 안의 `\cdot`은 그대로 둔다.
- **%p:** 본문과 캡션은 *percentage points*, 그림 속 짧은 라벨은 *pp*.
- **대시:** 범위와 두 이름·두 개념의 짝은 `--`(5--9, Gauss--Newton, bias--variance), 삽입구는 공백 없는 `---`(미국식). 한국어판의 띄어 쓴 `---`는 붙인다. 복합 수식어는 하이픈(Hessian-vector product, K-FAC, multiply-accumulate).
- **수:** 본문은 세 자리마다 쉼표(10,000). 수식 안의 수는 원문 그대로 둔다.
- **한국식 큰 수:** 만·억을 서양 단위로 바꾼다(20곳 안팎). 19만 걸음 → 190,000 steps, 70억 → 7 billion, 300만 차원 → 3 million dimensions. "0만 쓴다"처럼 "만"이 '~만'(only)인 곳과 헷갈리지 않게 본다.
- **날짜:** 2026년 12월 5일 → December 5, 2026. "1892년의 논문" → *the 1892 paper*.
- **나이:** 한국어판은 이미 만 나이를 쓴다. 그대로 *at 23*.
- **사람 이름:** 한글 음차를 원어 표기로 되돌린다(체비셰프 → Chebyshev, 옌센 → Jensen, 숄데초바 → Chouldechova). `\mycmt{}`에 원어가 있으면 그것을 따른다. 한국인 이름은 본인이 논문에 쓰는 로마자 표기를 따른다.
- **강조:** 원문의 `\textbf`(원리 문장·핵심 용어)와 `\emph`를 그대로 둔다.
- **드롭캡:** 한국어판은 첫 음절을 키운다(`\lettrine{역}{전파}`). 영문은 첫 글자와 첫 낱말의 나머지(`\lettrine{B}{ackpropagation}`).
- **데이터:** 단수 취급 질량 명사(*the training data is*).

---

## 3. 고정 문구

여러 번 되풀이되는 문장은 한 가지로만 옮긴다.

| 한국어 (횟수) | 영어 |
|---|---|
| 이 절을 읽고 나면, 독자들은 아래와 같은 세/네/두 가지 질문에 답할 수 있어야 한다. (393) | After reading this section, the reader should be able to answer the following three/four/two questions. |
| 연습문제를 직접 풀어보며 확인하자. (127) | Work through the exercises to confirm this. |
| 결과 그림은 \reffig{…}에 있다. (61) | The results are shown in Figure~…. |
| 순서는 이렇다. (21) | The steps are as follows. |
| 정리하면 이렇다. (10) | In summary: |
| 구성은 다음과 같다. (8) | The setup is as follows. |
| 예제를 통해 확인해보자/확인하자. (14) | Let us check this with an example. |
| 숫자를 넣어 보자. (5) | Let us put in numbers. |
| 이 항의 실습은 … | The experiment in this subsection … |
| 이 실습에서는 … / 이 실습 / 위 실습 | In this experiment … / this experiment / the experiment above (실습은 experiment, exercise는 연습문제에만) |
| 실험 코드는 \url{…}에 공개되어 있다. | The experiment code is available at \url{…}. |
| 기제는 단순하다. (5) | The mechanism is simple. |
| 주의할 점이 하나/둘 있다. (7) | One caveat: / Two caveats: |
| 이 마무리는 여섯 부분이다. (4) | This closing has six parts. |
| 흔한 오해를 먼저 적고, 왜 틀렸는지를 말한 다음, 본문의 어느 자리가 그 답인지 가리킨다. | Each entry states a common misconception, explains why it is wrong, and points to where the text answers it. |
| 각 문항 끝의 참조가 답이 있는 자리다. | The reference at the end of each question points to its answer. |
| 여기까지가 N부다. | This concludes Part N. |
| 나머지는 건너뛰어도 이 다섯은 아니다. | Skip the rest if you must, but not these five. |

---

## 4. 장치 대응

### 4.1 조판 이름 (`main.tex`, `kaotheorems.sty`, `kaorefs.sty`)

| 한국어 | 영어 | 비고 |
|---|---|---|
| 그림 / 표 / 장 / 리스팅 / 알고리즘 | Figure / Table / Chapter / Listing / Algorithm | |
| 입력 / 출력 / 하이퍼파라미터 | Input / Output / Hyperparameters | algorithm2e |
| 증명 | Proof | |
| 목차 / 그림 목차 / 표 목차 / 리스팅 목차 / 알고리즘 목차 | Contents / List of Figures / List of Tables / List of Listings / List of Algorithms | |
| 색인 / 참고문헌 | Index / References | bibnote: "The complete list of references follows." |
| 정리 / 명제 / 보조정리 / 따름정리 / 정의 / 가정 / 비고 / 예제 / 연습 | Theorem / Proposition / Lemma / Corollary / Definition / Assumption / Remark / Example / Exercise | |
| 연습문제 (절 제목) | Exercises | |
| 주석 (kaobox) | Note | |
| 주의 (dlcaution) / 집필 규약 (dlconvention) / dlnote | Caution / Convention / Note | |

### 4.2 참조 매크로

| 매크로 | 한국어 출력 | 영어 출력 |
|---|---|---|
| `\refch` | N장 | Chapter~N |
| `\refsec` | N.M절 | Section~N.M |
| `\refsubsec` | N.M.K항 | Section~N.M.K (깊이는 번호가 말해 준다) |
| `\refeq` | 식~(N) | Eq.~(N); 문장 첫머리는 Equation~(N) (`\Refeq` 추가) |
| `\refthm` 등 | 정리~N … | Theorem~N, Proposition~N, Lemma~N, Definition~N, Remark~N, Exercise~N |
| `\refapx` | 부록~X | Appendix~X |
| `\refalg` | 알고리즘~N | Algorithm~N |
| (본문에 글자로 적은 참조) | 35장, 정리 35.2.1 | Chapter 35, Theorem 35.2.1 — 웹판 자동 링크 규칙도 영어 꼴로 바꾼다 (본문의 맨 "N장" 94곳) |

한국어판은 조사 때문에 참조를 괄호 안에 넣거나 조사가 바뀌지 않는 꼴로 문장을 짰다. 영어에서는 그 제약이 없으니 자연스러운 어순으로 쓴다.

### 4.3 표지(標識)

| 한국어 | 영어 | 쓰임 |
|---|---|---|
| [완전 증명] / [증명 스케치] / [문헌 이관] | [Complete proof] / [Proof sketch] / [Proof in the literature] | 증명 수준 (68/16/17회) |
| [동일] / [유도] / [유비] | [Identical] / [Derived] / [Analogy] | 물리 유비 등급 (각 7–9회). 7부 장마다 `\gsame`·`\gderiv`·`\ganal`로 정의. 뒤에 낱말이 오면 `\gderiv{} or`처럼 빈 괄호를 붙인다(한국어판 42장 418행·7부 마무리 131행은 공백이 먹힘). 문단을 여는 "\gsame 등급이다."는 "The grade is \gsame." |
| [명세] / [개입] / [대조군] | [Specification] / [Intervention] / [Control] | 실험 서술 (각 8회) |
| 함정 | Pitfall | 굵은 표지·비고 제목 |
| 어디서 쓰이는가 | Where it is used | 비고 제목 (8회) |

### 4.4 되풀이되는 상자 제목

| 한국어 | 영어 |
|---|---|
| 이 절이 세우는 규범 N (20) | Norm N set by this section |
| 서술의 규율 (15) | Reporting discipline |
| (N)가 이 연습의 목적이다 | (N) is the purpose of this exercise (둘이면 "(3) and (6) are the purpose of this exercise". 7부에서 굳은 표기. 처음 표의 "The point of this exercise is (N)"은 쓰이지 않았다) |
| (N)의 답 | Answer to (N) |
| 이 장을 관통하는 문장 | The sentence that runs through this chapter |
| N장의 결론 | Conclusion of Chapter N |
| 이 장이 남기는 것 / 이 절이 남기는 것 / N부가 남기는 것 | What this chapter leaves behind / What this section leaves behind / What Part~N leaves behind (7부에서 굳은 표기) |
| 한 문장으로 | In one sentence |
| 여기서 자주 막힌다 | Where readers often get stuck |
| N부를 닫는 문장 | The sentence that closes Part N |

제목이 저마다 다른 상자(인물·역사 일화 등 134개)는 장을 옮길 때 함께 옮긴다.

### 4.5 부 마무리

| 한국어 | 영어 |
|---|---|
| N부 마무리 | Part N Closing |
| 오개념 사전 다섯/8선 | Five Misconceptions / Eight Misconceptions (한국어판의 "다섯"·"8선" 혼용은 영어에서 하나로 맞춘다) |
| 자기 점검 N문항 | N Self-Check Questions |
| 아직 풀리지 않은 문제 / 미해결 목록 | Open Problems |
| 추정 과제 | Estimation Exercise |
| N부를 관통하는 네 원리 | Four Principles Running Through Part N |
| 연결 지도 | Connection Map |
| 이 부가 요구하는 대조군 | Controls This Part Demands |
| 이 부의 계산 다섯 | Five Computations of This Part |
| 대응 등급표 / 보고 규약표 / 대리 지표 지도 | Correspondence Grading Table / Reporting Protocol Table / Map of Proxy Metrics |

### 4.6 그 밖의 요소

- `\mycmt{원어}` (939곳): 영문판에서는 지운다. 원어가 곧 본문 낱말이 된다. 약어를 함께 단 것(neural tangent kernel; NTK)은 첫 등장에서 *neural tangent kernel (NTK)*로 쓴다.
- `\index{}` (738곳): 용어집으로 옮긴다. 영어가 수식으로 시작하면 정렬 키를 단다(`\index{L-smoothness@$L$-smoothness}`).
- TikZ (266개 중 253개에 한글): 본문을 옮길 때 그림 속 글자도 함께 옮긴다. `\footnotesize` 고정과 scale 금지 규약은 그대로이며, 글이 길어져 넘치면 줄을 나눈다.
- 노트북 그림: 노트북 378개 모두 `lab(ko, en)`(`return ko if KO_FONT else en`)이 있다(2026-12-14 전수 확인). 다만 영어 쪽은 `'step'`, `'(a) staircase'` 같은 자리표시 수준이라, 장을 옮길 때 그 장 노트북의 영어 라벨을 한국어 라벨의 번역으로 고친다(한국어 출력은 그대로; 6장에서 한국어 재실행 결과의 글자와 출력이 고치기 전과 같음을 확인했다). 영문 그림은 `tools/make_en_figs.py`로 만든다. 노트북을 바꾸지 않고 `KO_FONT = None`, `SAVE_PDF = True`, 한국어 그림과 같은 글꼴(NanumGothic)과 크기(580.9×364.9 pt)로 실행해 같은 파일 이름으로 `en/images/`에 둔다. 영문 빌드와 웹 변환기는 그것을 먼저 쓰고 없으면 한국어 그림을 쓰며, 남은 한국어 그림은 빌드 보고서가 목록으로 낸다. 실행은 `requirements.txt`의 버전으로 한다.
- **영문 그림의 라벨:** 한국어 라벨을 옮기되 첫 글자는 소문자(축 이름·범례), 패널 제목은 `(a) 주제: 요지` 꼴로 쓰고 길면 `\n`으로 두 줄로 나눈다. 라벨 속 수식은 한국어 라벨의 것을 그대로 쓴다. 영어가 길어 축 이름이 그림 밖으로 나가거나 눈금 글자가 서로 닿으면 두 줄로 나누거나 줄인다(`tools/check_en_figs.py`가 가장자리에서 잘린 글자, 빈 상자 글리프, 남은 한글을 잡는다). 노트북의 코드는 바꾸지 않는다: 바꾸는 것은 `lab()`의 영어 인자와 영어 이름 사전뿐이다. 예외가 하나 있다. 라벨이 `lab()`을 거치지 않아 영문 그림에 한글이 나오는 자리(한국어 사전 키를 눈금으로 쓰는 경우, 한국어 설정 이름을 그대로 쓰는 경우)와 영어 눈금 글자가 서로 닿는 자리는 그 식만 `lab(원래 식, 영어 식)`으로 감싼다(`5_5_5`, `5_8_5`, `7_4_4`, `8_2_5`, `10_8_4`). 한국어 쪽 인자가 원래 식 그대로이므로 한국어 출력은 바뀌지 않는다. `patch_labels.py`는 원래의 한국어 인자가 순서대로 모두 남았는지, 새로 생긴 `lab()`의 한국어 인자가 미리 적어 둔 것(`NEW_KO`)뿐인지 검사한다.
- **마이너스 글리프:** koreanize-matplotlib의 NanumGothic에는 U+2212가 없어 로그 눈금의 마이너스가 빈 상자(`¤`)로 찍힌다. `make_en_figs.py`는 DejaVu Sans의 마이너스를 더한 글꼴 사본을 쓴다(6장 영문 그림도 이 수정 뒤에 다시 만들었다).
- **그림 수치 대조:** 만든 영문 그림은 한국어 그림과 견주어 곡선과 수치가 같은지 본다. 현재 노트북이 본문·한국어 그림의 수치를 재현하지 못하면 영문 그림을 만들지 않고 한국어 그림을 둔 채 기록한다(6장의 6.4.4가 그렇다). 한국어판 그림 파일(`images/`)은 건드리지 않는다. 기준은 본문이다. 실행 기록의 수치가 본문과 맞는데 한국어판 그림만 다르면(이전 실행의 그림으로 보이면) 영문 그림을 쓰고 한국어판 쪽을 기록한다(2부의 `8_1_4`, `8_2_5`, `8_5_5`, `8_6_3`, `9_1_4`, `9_3_3`, `9_5_4`). 벽시계 시간처럼 기계마다 다른 값은 대조에서 빼되, 다른 작업과 겹쳐 돌리면 시간 곡선이 흔들리므로 시간을 재는 노트북은 기계가 한가할 때 따로 돌린다.
- **조판 폭 조정(줄 맞춤의 예외):** 한글이 없는 줄은 원문을 그대로 두는 것이 원칙이지만, 영어 셀이 길어 넘치는 표의 열 지정(`tabular`의 둘째 인자)과 TikZ 상자의 `text width`·`minimum width`는 고칠 수 있다. 줄바꿈되는 왼쪽 맞춤 열은 `L{폭}`, 가운데 맞춤 열은 `C{폭}`(둘 다 `en/main.tex`에 정의, 웹 변환기도 각각 왼쪽·가운데 맞춤 열로 읽는다)으로 쓴다. 수식·라벨·내용은 바꾸지 않는다. 영어 낱말은 한글 음절처럼 아무 데서나 끊을 수 없어 문단이 넘치기 쉬우므로 `en/main.tex`에 `\emergencystretch=1.5em`을 두었다(2부부터; 줄 간격 조정 여유만 늘 뿐 글은 그대로다). 끊을 수 없는 긴 인라인 수식(쉼표로 이은 수치 목록 등) 때문에 그래도 넘치는 문단 하나는 그 문단만 `{\emergencystretch=4em …\par}`로 감싼다(35장 359행). 수식은 나누지 않는다(수식 목록이 한국어판과 같아야 한다).
- **표 머리줄:** 머리줄 칸(`\bfseries …`)은 첫 글자를 대문자로 쓴다(`\bfseries Method`). 본문 칸은 문장 조각이면 소문자로 시작해도 된다(3부부터 통일).
- **기계마다 달라지는 실험:** BLAS 커널에 따라 결과가 갈리는 실험(3부의 `12_4_5`, `12_5_5`)은 이 VM의 기본 커널 결과로 영문 그림을 만들고 기록한다. 벽시계 그림이 본문의 정성적 진술(순서, 단조성, 모양)과 어긋나면, 영문 본문·캡션·패널 제목을 두 환경 모두에서 참인 문장으로 고쳐 쓰고 고친 자리를 기록한다(3부의 `17_6_5`: 한국어판 그림 2.0배·역U자, 영문판 재측정 4.0배·단조). 정량 차이(약 80배 대 82배 등)는 본문을 그대로 두고 기록만 한다.
- **실행마다 흔들리는 실험(4부):** 같은 코드·시드에서도 실행 환경에 따라 수치가 흔들리는 학습 실험(4부의 `21_4_5`, `21_5_5`, `21_8_5`, `22_6_4`, `22_7_5`)은 VM 재실행으로 영문 그림을 만든다. 정량 차이는 본문을 그대로 두고 기록하며, 영문 그림이 본문의 정성적 진술과 어긋나면 그 문장에 "그림의 실행에서는 …" 단서를 붙이고 기록한다(`22_6_4`). 수식 안의 수치가 실행 기록과 다를 때도 수식은 고치지 않고 기록만 한다(24장 705행 FGT).
- **영문 그림의 범례·여백:** 범례가 막대·곡선을 가리거나 막대 위 글자가 축 테두리에 걸리면, 영문 쪽에서만 범례 위치와 세로축 범위를 옮긴다(`a.legend(..., **({} if KO_FONT else {'loc': ...}))`, `if not KO_FONT: a.set_ylim(...)`). 한국어 출력은 그대로다(`21_8_5`, `22_1_4`, `22_2_5`, `22_7_5`, `24_3_4`).
- **선택 의존성:** 노트북의 선택 의존성(`requirements.txt`의 `ripser==0.6.12`)도 설치한 뒤 그림을 만든다. `23_5_4`는 ripser가 없으면 오류 없이 대체 경로로 돌아 $H_1$이 모두 0인 그림이 나온다.
- **떠다니는 개체의 자리(조판 폭 조정과 같은 예외):** 영어가 길어 쪽 나눔이 달라지면 여백 그림이 쪽 아래로 밀려 잘리거나(쪽을 넘기면 반대쪽 여백에 놓여 거의 다 잘린다) `[!htbp]` 그림이 같은 쪽 아래의 알고리즘 뒤에 'h'로 놓여 쪽 밖으로 사라진다. 오류도 경고도 남지 않으므로 빌드 뒤 `tools/floatcheck.py PDF 단위…`로 모든 그림·표·알고리즘·리스팅의 캡션 번호가 PDF 글에 있는지 확인한다. 고칠 때는 `\begin{marginfigure}[오프셋]`의 세로 오프셋을 주거나 그 그림의 위치 인자에서 `h`를 뺀다(19장: 그림 19.1 `[-9cm]`, 19.5 `[-4cm]`, 19.3 `[!tbp]`). 내용은 바꾸지 않는다.
- **여백 주석 위치 기록의 충돌(빌드 도구, 5부에서 찾음):** marginnote 패키지는 여백 주석마다 `\newmarginnote{note.<절대 쪽>.<순번>}{{쪽}{x}}`를 `.aux`에 적고, 다음 실행에서 그 기록으로 어느 쪽 여백에 놓을지와 가로 위치를 정한다. 초안 빌드는 번역하지 않은 장의 한국어 `.aux`를 복사해 쓰는데, 그 안의 기록은 한국어판 쪽 번호로 적혀 있어 같은 번호의 영문 기록을 덮어쓴다(장 `.aux`는 책 순서대로 읽히므로 뒤의 한국어 기록이 이긴다). 그러면 영문의 리스팅 캡션·여백 그림·상자 안 `\sidecite`가 본문 안이나 쪽 밖으로 밀린다(5부 리스팅 25.3·25.4·26.2, 명제 31.3.2의 여백 인용). `build-en.sh`는 한국어 `.aux`를 복사할 때 이 줄을 뺀다. 4부에서 고친 리스팅 24.1과 정리 23.1.1에도 이 충돌이 섞였을 수 있다(둘 다 한국어판 빌드에도 비슷한 겹침이 있어 아래 규칙은 그대로 둔다).
- **글자 겹침(조판 폭 조정과 같은 예외):** 영어가 길면 그림 속 라벨이 선·상자·다른 라벨에 닿고, 여백 주석끼리 또는 여백 주석과 본문이 겹친다. 이것도 오류나 경고를 남기지 않으므로 빌드 뒤 `tools/textcross.py PDF 첫쪽 끝쪽 --png 폴더`로 찾는다. 글자를 지운 PDF를 따로 그려 낱말의 가운데 띠를 지나는 선을 찾고(`line`), 크기가 같은 두 낱말의 띠가 겹치는 곳을 찾는다(`text`). 수식의 분수선·근호와 막대 위 값처럼 일부러 선 위에 둔 라벨도 보고되므로 잘라 낸 그림을 눈으로 보고 가른다. 고치는 방법은 영어 때문에 생긴 것만: TikZ 라벨은 두 줄로 나누거나(`align=center`) 좌표를 옮기고, 노트북 라벨은 영어 쪽을 두 줄로(`'dz/dx finite\ndifference'`) 하거나 영문 전용 범례 위치(`loc=… if KO_FONT else …`)를 준다. 한국어 그림에도 똑같이 있는 겹침(점 이름표가 몰린 산점도, 자료 위에 놓인 범례)은 한국어판 쪽으로 기록하고 영문은 한국어판과 같게 둔다. 여백 주석이 서로 겹치면 오프셋을 다시 고른다(2장 `\marginnote[-3cm]`). 정리 상자 안의 `\sidecite`가 짝수 쪽에서 상자 글 위에 놓이면 `\cite`로 바꾼다(23장 정리 23.1.1). `\clearpage` 바로 뒤의 리스팅은 캡션이 본문 위에 놓이므로 영문판은 그 `\clearpage`를 `\relax`로 바꾼다(24장 리스팅 24.1; 문단 수를 맞추려고 줄은 남긴다).
- **7부에서 더한 것(조판 폭 조정과 같은 예외):** TikZ 그림에서 한국어판에도 있는 겹침이라도 이름표의 좌표·기준점·줄바꿈만 바꿔 풀리면 영문에서 고치고 기록한다(그림 40.7·42.9·43.1·44.12·45.1 등). 선이나 상자를 고쳐야 풀리는 겹침은 그대로 두고 기록한다(그림 42.15, 7부 연결 지도). 웹판 TikZ는 변환기가 XeLaTeX와 TeX Gyre Pagella로 microtype 없이 따로 조판하므로 `text width`를 준 노드에서 PDF보다 줄이 하나 더 생길 수 있다. 웹 그림도 한데 모아 보고, 두 판 모두에서 맞도록 글 폭이나 노드 위치를 고른다(그림 45.3·45.9). 표 칸의 첫 낱말은 TeX이 하이픈으로 끊지 않으므로 열 폭을 먼저 고치고, 열 폭으로 안 되면 낱말에 `\-`로 끊을 자리를 준다(42장 `pseudo\-likelihood`; 웹 변환기는 `\-`를 지운다). 열 사이 간격을 조금 줄여야 맞는 표는 열 지정에 `@{\hspace{…}}`를 쓴다(표 41.1). TikZ `font` 키에 길이 대입(`\hyphenpenalty=…`)을 넣으면 값이 글자로 찍히므로 가운데 맞춤 줄바꿈은 `align=flush center`로 한다.
- **9부에서 더한 것(조판 폭 조정과 같은 예외):** 영어가 길어 넘치는 표 머리는 `\bfseries\shortstack[r]{Proxy\\reward}`처럼 두 줄로 쌓는다(웹 변환기는 두 줄을 한 줄로 잇는다). 두 줄 이름표가 들어가지 않는 TikZ 상자는 `\draw`의 좌표(상자 크기·위치)도 바꿀 수 있다(그림 56.7의 세 겹 상자; 선과 상자의 짜임은 그대로). **표 안의 `\sidecite`:** kao.sty의 `\IfInFloatingEnvir`는 tcolorbox·minipage 안에서만 참이어서, `table` 개체의 칸 안 `\sidecite`는 `\marginpar`가 되고 개체 상자에 갇혀 출력 루틴의 대기열 머리에 남는다. 그러면 그 뒤의 여백 인용·개체가 모두 한 칸씩 늦게 처리되어 인용한 쪽이 아닌 다음 쪽 여백에 찍히고, 장 끝에서 "Float(s) lost"가 난다(한국어판 55장과 8부의 49·51·52장). 영문판은 표 칸의 인용에 오프셋을 준다(`\sidecite[0cm]{…}`: 오프셋이 있으면 marginnote가 되어 표와 함께 움직인다; 55장 표 55.29). 쪽의 첫 줄에 있는 `\sidecite`가 반대쪽 여백(쪽 밖)에 찍히는 것(LaTeX marginpar의 알려진 문제)도 `\sidecite[0cm]`으로 푼다(54장 Medusa 인용). 빌드 뒤 여백 인용이 인용한 쪽에 있는지 본다(`[N]:` 주석과 본문 `[N]`의 쪽 대조). **벽시계 그림의 영문판:** 이 VM의 재측정이 본문의 현상을 재현하지 못하면 한국어판 그림의 글자만 옮기고(`tools/pdftr.py`, fig_54_7_5·fig_54_8_5), 영문 실행 그림에서 점 이름표가 겹치면 이름표 자리만 옮긴다(`tools/pdfmove.py`, fig_53_3_5 (a)). 이 셋은 다시 만들면 새 측정으로 덮이므로 `make_en_figs.py`가 건너뛴다(`KEEP`; `--only`로 이름을 대야 다시 만든다).
- 알고리즘(143)·코드 리스팅(85): 키워드와 한글 주석을 옮긴다. 코드는 바꾸지 않는다.
- 참고문헌: `main.bib` 1,054항목이 모두 영어다(한글은 주석에만 있음). 영문판도 같은 파일을 쓴다.
- 앞붙이: 일러두기 → About This Book, 저작권 → Copyright, 제작 방식 → How This Book Was Made, 버전 → Versions. 저작권 문구는 D4에 맞춘다.

---

## 5. 문맥에 따라 갈리는 낱말

한 한국어 낱말이 영어로는 둘 이상으로 갈리는 경우다. 용어집에는 `contested`로 표시했다.

### 5.1 학습 (3,755회)

한국어판이 "훈련"을 "학습"으로 통일했으므로 영어에서는 다시 갈라야 한다.

- **training:** 모델에 가하는 과정. 학습 데이터/손실/정확도/집합/분포/모드, 학습 중·후, 학습 비용/시간/궤적, 대규모 학습(large-scale training), 분산 학습(distributed training), 양자화 인식 학습(quantization-aware training).
- **learning:** 능력·분야·패러다임. 기계학습, 표현·대조·메타·지도·자기지도·강화·연속·특징·지름길·문맥 내 학습, 학습 이론, 학습 알고리즘, 학습 곡선, 학습 신호, 학습 가능한(learnable).
- **동사:** 주어가 모델이면 *learn*(모델이 특징을 학습한다), 우리가 모델에 하면 *train*(모델을 학습시킨다/학습한다).
- **학습된:** + 모델·망은 *trained*, + 표현·특징·가중치·함수는 *learned*.
- **고정:** 학습률 learning rate, 사전학습 pretraining, 재학습 retraining, 유효 학습률 effective learning rate, 학습 표본 training example.
- **게으른 학습(35장):** *lazy training*. *lazy learning*(사례 기반 학습)과 다른 개념이다.
- **적대적 학습:** 48장(강건성)은 *adversarial training*, 28장(GAN)은 *adversarial learning*. 28장 제목은 *Adversarial Learning*으로 둔다(5부 "생성 모델" 안이라 뜻이 갈리지 않는다).
- **학습 동역학(6부 제목 포함):** 이론적 분석은 *learning dynamics*, 특정 실행을 묘사할 때는 *training dynamics*.

### 5.2 그 밖의 갈림

| 한국어 | 기본 | 예외 |
|---|---|---|
| 계수 | rank (행렬의 계수, 저계수, 계수 붕괴, 유효 계수) | coefficient (이차항의 계수, 상관계수, 감쇠·확산·정칙화·변동계수, 용량 계수 capacity factor) |
| 유도 | derivation (유도하다) | induction (유도 헤드·회로·점수), guided (유도 역전파), induced (유도 노름) |
| 안내 | guidance (분류기 안내) | |
| 표현 | representation (군 표현 포함) | express (표현할 수 있다), expressivity (표현력) |
| 정렬 | alignment (AI 정렬, 정렬 행렬, 정렬과 균일성, 순열 정렬) | sort ("…순으로 정렬"일 때만) |
| 추론 | inference (추론 비용·모드·시간, 변분 추론) | reasoning (LLM의 추론일 때만) |
| 흐름 | flow (정규화·정류·기울기·확률 흐름, 흐름 정합) | |
| 변화 | shift (분포·공변량·레이블·과제·개념 변화) | change (일반적 뜻) |
| 이동 | translation (평행이동) | moving (이동 평균), shift (이동량, 상대 이동), transport (최적 수송 문맥) |
| 일반화 | generalization | generalized (일반화 가우스–뉴턴, 클라크 일반화 기울기) |
| 조기 종료 | early stopping (10·16장) | early exit (17장 조건부 계산) |
| 지표 | metric | character (18장 군 표현론), index |
| 기준점 | baseline (46장 귀속) | anchor (대조·삼중항 손실) |
| 조대화 | coarse-graining (7부) | coarsening (15장 그래프) |
| 지지집합 | support (분포) | support set (24장 메타 학습) |
| 보존 | preservation (분산 보존 VP) | retention (14장) |
| 분산 | variance | distributed (분산 학습·통신) |
| 영역 | regime (게으른·풍부한 영역) | region (선형 영역), domain |
| 대리 | proxy (대리 지표·보상) | surrogate (대리 목적함수, 대체 손실) |
| 상 | phase (상전이, 질서 상) | image (함수의 상) |
| 능력 | capability (56장 능력/성향) | ability (창발 능력 emergent abilities) |
| 정규화 / 정칙화 | normalization / regularization | 한국어판이 이미 둘을 나눈다. 규제는 legal regulation |
| 주의 / 어텐션 | caution / attention | 주의는 attention으로 옮기지 않는다 |
| 편향 | bias (통계적 편향, 편향 항, 귀납 편향, 51장의 사회적 편향) | |
| 심판 | judge (심판 모델 judge model) | |

---

## 6. 한국어 특유 서술

조사해 보니 영어로 옮길 때 손볼 곳은 적다. 키워드 검사에 걸린 280줄 대부분은 "규칙으로 옮긴다", "실무 문장으로 번역하면" 같은 비유적 쓰임이었다.

- **12.6.4항 정렬 행렬 예제:** 영어–한국어 번역 "the cat sat" → "고양이가 앉았다". 어순 차이가 요점이므로 한국어를 그대로 두고 로마자(*goyangi-ga anjatda*)와 낱말 대응을 붙인다(D6).
- **32장 연습문제(220행):** "짧은 한글 문장과 같은 뜻의 영어 문장을 토크나이저로 분절해 비교하라" → *a short sentence in Korean (or another non-English language) and an English sentence with the same meaning*.
- **32장 160행(영어 위주 토크나이저의 압축률 불균형):** 그대로 옮긴다.
- **한국어 용어 선택을 설명하는 문장:** 이번 조사에서는 찾지 못했다. 장을 옮기다 나오면 지우고 기록한다.

---

## 7. 제목 영문안

### 7.1 책·권

- 책 제목: D1
- 옛 부제(들어가며 본문과 표지에 남아 있음): 어떻게 만드는가 · 왜 작동하는가 · 믿을 수 있는가 → *How It Is Built · Why It Works · Whether It Can Be Trusted*

| 권 | 한국어 부제 | 영어 |
|---|---|---|
| 1 | 학습의 정식화와 최적화 | Formalizing Learning and Optimization |
| 2 | 뉴럴 네트워크 구조와 귀납 편향 | Network Architectures and Inductive Bias |
| 3 | 표현과 생성 | Representation and Generation |
| 4 | 일반화와 물리적 접근 | Generalization and Perspectives from Physics |
| 5 | 신뢰성과 범위 | Trustworthiness and Scope |

### 7.2 부

| 부 | 한국어 | 영어 |
|---|---|---|
| 1 | 학습이라는 문제 | The Problem of Learning |
| 2 | 신호는 어떻게 흐르는가 | How Signals Flow |
| 3 | 구조가 만드는 귀납 편향 | Inductive Biases from Architecture |
| 4 | 표현 | Representation |
| 5 | 생성 모델 | Generative Models |
| 6 | 일반화와 학습 동역학 | Generalization and Learning Dynamics |
| 7 | 통계물리의 렌즈 | The Lens of Statistical Physics |
| 8 | 믿을 수 있는가 | Can We Trust It? |
| 9 | 규모, 시스템, 정렬 | Scale, Systems, and Alignment |
| 부록 | 부록 | Appendices |

### 7.3 장

| 장 | 한국어 | 영어 |
|---|---|---|
| 00 | 들어가며 | Preface |
| 1 | 학습의 정식화와 함수 근사 | Formalizing Learning and Function Approximation |
| 2 | 손실 함수는 어디서 오는가 | Where Loss Functions Come From |
| 3 | 경사 기반 최적화 | Gradient-Based Optimization |
| 4 | 최적화의 지형과 진단 | The Optimization Landscape and Diagnostics |
| 5 | 순전파와 역전파 | Forward and Backward Propagation |
| 6 | 활성 함수와 비선형성 | Activation Functions and Nonlinearity |
| 7 | 초기화와 신호 전파 | Initialization and Signal Propagation |
| 8 | 정규화 층 | Normalization Layers |
| 9 | 잔차와 깊이 | Residuals and Depth |
| 10 | 정칙화 | Regularization |
| 11 | 합성곱 | Convolution |
| 12 | 순환과 상태 | Recurrence and State |
| 13 | 어텐션과 트랜스포머 | Attention and Transformers |
| 14 | 상태공간 모델 | State Space Models |
| 15 | 그래프 | Graphs |
| 16 | 좌표 기반 표현과 스펙트럼 편향 | Coordinate-Based Representations and Spectral Bias |
| 17 | 조건부 계산 | Conditional Computation |
| 18 | 대칭과 등변 신경망 | Symmetry and Equivariant Networks |
| 19 | 표현 학습이란 무엇인가 | What Is Representation Learning? |
| 20 | 임베딩과 거리 | Embeddings and Distances |
| 21 | 자기지도 학습 | Self-Supervised Learning |
| 22 | 멀티모달 | Multimodality |
| 23 | 표현의 기하 | The Geometry of Representations |
| 24 | 전이·연속·메타 학습 | Transfer, Continual, and Meta-Learning |
| 25 | 생성 모델의 지형도 | A Map of Generative Models |
| 26 | 잠재변수와 변분 추론 | Latent Variables and Variational Inference |
| 27 | 정규화 흐름 | Normalizing Flows |
| 28 | 적대적 학습 | Adversarial Learning |
| 29 | 점수 기반 모델과 확산의 원리 | Score-Based Models and the Principles of Diffusion |
| 30 | 확산 표본화와 조건부 생성 | Diffusion Sampling and Conditional Generation |
| 31 | 흐름 정합과 정류 흐름 | Flow Matching and Rectified Flow |
| 32 | 자기회귀 생성 | Autoregressive Generation |
| 33 | 고전 이론이 설명하지 못하는 것 | What Classical Theory Cannot Explain |
| 34 | 암묵적 정칙화 | Implicit Regularization |
| 35 | 게으른 학습과 특징 학습 | Lazy Training and Feature Learning |
| 36 | 학습의 상전이 | Phase Transitions in Learning |
| 37 | 정보 관점 | The Information Perspective |
| 38 | 스케일링 | Scaling |
| 39 | 기억과 데이터 기여도 | Memorization and Data Attribution |
| 40 | 앙상블과 자유 에너지 | Ensembles and Free Energy |
| 41 | 최대엔트로피 | Maximum Entropy |
| 42 | 이징 모델과 스핀 유리 | The Ising Model and Spin Glasses |
| 43 | 평균장과 임계성 | Mean Field and Criticality |
| 44 | 무작위 행렬 | Random Matrices |
| 45 | 확률 과정 | Stochastic Processes |
| 46 | 귀속과 설명 | Attribution and Explanation |
| 47 | 기계적 해석가능성 | Mechanistic Interpretability |
| 48 | 적대적 강건성 | Adversarial Robustness |
| 49 | 분포 변화와 일반화 실패 | Distribution Shift and Generalization Failure |
| 50 | 불확실성 | Uncertainty |
| 51 | 공정성과 편향 | Fairness and Bias |
| 52 | 프라이버시와 기억 | Privacy and Memorization |
| 53 | 대규모 학습의 공학 | The Engineering of Large-Scale Training |
| 54 | 효율 | Efficiency |
| 55 | 적응과 정렬 | Adaptation and Alignment |
| 56 | 평가 | Evaluation |
| 57 | 배포·위험·문서화 | Deployment, Risk, and Documentation |
| A | 선형대수 | Linear Algebra |
| B | 확률과 정보이론 | Probability and Information Theory |
| C | 최적화 | Optimization |
| D | 미분 | Differentiation |
| E | 확률 부등식 | Probability Inequalities |
| F | 자주 쓰는 폐형식 | Frequently Used Closed Forms |
| G | 재현성 사례집 | Reproducibility Casebook |
| H | 멱법칙 적합·검증 절차 | Power-Law Fitting and Validation Procedures |
| I | 표기 규약 | Notation |
| 99 | 맺으며 | Epilogue |

절(521)·항(2,780) 제목은 각 부를 옮길 때 함께 옮긴다.

---

## 8. 용어집 (`claude/영문판_용어집.tsv`)

열: `ko`, `en`, `kind`, `st`(상태), `note`. 모두 1,370행이다.

| kind | 행 수 | 내용 |
|---|---:|---|
| ui | 83 | 4절의 조판 이름·표지·상자 제목 (상태 F, 고정) |
| rule | 74 | 5절의 문맥 규칙, 한 뜻에 한 행 (상태 C) |
| (빈칸) | 1,210 | 용어 |
| abbr | 3 | 굵은 용어 뒤에 약어만 붙은 것 |

용어의 출처와 상태:

- **A, 저자 원어 (708):** 원고의 `\mycmt{}`와 굵은 용어 뒤 괄호에서 자동으로 뽑은 저자의 원어다. 한국어 쪽 경계는 기계로 잡았고, 전체를 한 번 훑어 앞말이 붙거나 잘린 행 약 90개를 고치거나 뺐다. 그래도 남은 것은 장을 옮기며 바로잡는다. 영국식 철자(memorisation, dequantisation 등)와 대시 표기는 2절 기준으로 정리했다.
- **P, 제안 (493):** 색인어 709개에 붙인 영어 가운데 저자 원어와 겹치지 않는 것이다. 겹치는 것은 A로 합쳤다.
- **C, 갈림 (86):** 5절의 갈리는 낱말.

같은 한국어 키에 영어가 여럿이던 46건을 정리했다. 대부분은 기계 추출이 앞말을 잘라 생긴 것이라 하나로 합쳤고, 뜻이 실제로 갈리는 7건(학습, 계수, 기준점, 조기 종료, 지표, 조대화, 지지집합)은 `contested`로 남겼다. 원칙은 저자의 원어를 우선하되 표준 용어와 다르면 표준을 따른 것이다(예: 모수족 → *parametric family*. 저자 원어는 *parameter family*였다).

장을 옮길 때는 그 장에 나오는 용어만 뽑아 쓰고, 옮긴 뒤 각 문단에서 용어집과 다른 영어를 썼는지 기계로 검사한다.

---

## 9. 장마다 하는 일

1. 기준 커밋 기록, 그 장의 용어집 부분 추출
2. 문단 단위 번역(수식 무변경, 라벨 무변경, `\mycmt` 제거, `\index`·TikZ·수식 속 한글 번역)
3. 기계 검사
   - 구조 대조: 절·항·식·그림·표·알고리즘·정리류·증명·각주·인용·색인·라벨·참조 개수가 한국어판과 같은지
   - 수식 대조: 수식 원문이 같은지(`\text{}` 속 한글 자리만 예외)
   - 한글 잔존 0(허용 목록 제외)
   - 용어 검사, 컴파일(미정의 참조·인용 0)
4. 의미 대조: 정리의 진술·가정, 확신의 강도, 수치를 원문과 견준다
5. PR, 보고서에 판단한 곳 목록

---

## 10. 한국어판에서 확인할 것 (이번에 찾음)

1. **책머리 제사의 출처(`main.tex` 259행):** 튜링의 "고립된 인간은 어떤 지적 능력도 발전시키지 못한다…"를 『계산 기계와 지성』(1950)에서 왔다고 적었다. 그런데 이 대목은 1948년 보고서 "Intelligent Machinery"의 끝부분, 문화적 탐색(cultural search)을 다루는 자리에 있는 것으로 보인다. 연구 문헌도 이 말을 1948년 보고서와 함께 다룬다. 영문판은 원문을 실어야 하므로 원문을 대조해 출처를 확정해야 한다. 참고: Sterrett의 논문(https://philarchive.org/archive/STETOT-3), Floyd, "The Cultural Search: AI, Sustainability, and the Human Touch"(2024, https://hdl.handle.net/2144/50261).
2. **색인 중복:** `PL조건`과 `PL 조건`, `f-발산`과 `$f$-발산`, `신호 대 잡음비`와 `신호--잡음비`, `로그-합-지수 트릭`과 `로그섬엑스프`.
3. **같은 개념의 두 표기:** 대리 손실 / 대체 손실(둘 다 surrogate loss), 최소 기술 길이 / 최소 서술 길이, 볼록 집합 / 볼록집합, 차가운 사후 / 차가운 사후분포.
4. **원어 표기:** 모수족의 `\mycmt{parameter family}` → 표준은 parametric family.

---

## 11. 조사 수치 (`d44eeea` 기준)

| 항목 | 값 |
|---|---:|
| TeX 파일 / 줄 | 78 / 66,106 |
| `\mycmt` 원어 표기 | 939 |
| 색인 | 738 (고유 709) |
| 정리류 제목 | 772 |
| 장·절·항 제목 | 77 / 521 / 2,780 |
| TikZ / 그중 한글 포함 | 266 / 253 |
| 수식 속 한글 | 393 (52개 파일) |
| "학습" 낱말 | 3,755 |
| 참고문헌 | 1,054 (모두 영어) |
| quote 환경 | 54 (대부분 책 자체의 원리 문장) |
