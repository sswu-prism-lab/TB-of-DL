# 영문판 원고 — *Theoretical Foundations of Deep Learning*

「딥러닝의 이론적 배경」의 영문 번역 원고다. **원본은 한 단계 위(`manuscript/`)의 한국어 원고**이고,
이 폴더는 그것을 문단 단위로 옮긴 사본과 빌드·검사 도구를 담는다. 번역 기준은 `STYLE.md`,
용어는 `glossary.tsv`에 있다.

## 구성

```
en/
  main.tex              영문판 문서 머리 (부 제목·앞붙이·조판 이름 영어, 수식 매크로는 ../main.tex 와 같게)
  chapters/CHxx.tex     번역한 장 (한국어 chapters/CHxx.tex 와 같은 이름, 같은 라벨·구조)
  images/               영문 그림 (한국어 그림과 같은 파일 이름; 없으면 ../images 의 한국어 그림을 쓴다)
  build-en.sh           빌드 (draft = 번역한 장만, all = 전권)
  glossary.tsv          용어집 (ko, en, kind, source, status, chapters, note)
  chapter_titles.tsv    장 제목 영문 (웹판 목차에서 아직 번역하지 않은 장의 이름으로 쓴다)
  STYLE.md              번역 기준
  tools/
    audit_tr.py         한·영 대조 검사
    sync_status.py      한국어판이 바뀐 뒤 다시 옮길 문단 찾기
    glossary_subset.py  한 장에 필요한 용어만 뽑기
    shadow_sty.py       kaotheorems·kaorefs 의 영문 사본 생성 (빌드가 자동으로 부른다)
    make_en_figs.py     노트북 그림의 영문판 생성 (images/ 에 같은 이름으로)
    check_en_figs.py    영문 그림 검사 (글꼴에 없는 글자의 빈 상자, 남은 한글, 가장자리에서 잘린 글자)
    floatcheck.py       조판 뒤 검사: 그림·표·알고리즘·리스팅의 캡션 번호가 PDF에 모두 있는지 (쪽 밖으로 밀린 개체)
    textcross.py        조판 뒤 검사: 선이 지나가거나 다른 글자와 겹친 낱말 (그림 라벨, 여백 주석)
    pseudo.py           파이프라인 시험용 가짜 번역 (결과를 chapters/ 에 넣지 말 것)
```

공유하는 것: `../kaobook.cls`·`../kao*.sty`(정리 이름·참조 문구만 영문 사본으로 덮음), `../bookconfig.tex`
(권·초안 스위치, 부제·안내문만 영문으로 덮음), `../main.bib`, `../images/`, `../chapters/APX_head.tex`.

## 번역 규칙의 뼈대

1. 장 파일 첫 줄: `% translated-from: <한국어 원고 커밋> chapters/CHxx.tex`
2. 한국어 문단 하나 = 영어 문단 하나. 순서를 바꾸지 않는다.
3. 수식, 라벨, 그림 경로, 인용 키와 그 순서, 각주·색인 개수는 원문 그대로.
4. `\mycmt{…}`(원어 병기)는 지운다. 일부러 남기는 한국어는 `\korean{…}`.
5. 수식 오류를 발견하면 고치지 말고 기록한다. 한국어판에서 먼저 고친 뒤 옮긴다.

## 한 장을 옮길 때

```bash
cd manuscript/en
python3 tools/glossary_subset.py CH06 --md      # 1) 이 장의 용어
#   2) chapters/CH06.tex 작성 (첫 줄에 기준 커밋)
python3 tools/audit_tr.py CH06                  # 3) 구조·수식·한글 잔존·용어 검사 (오류 0이어야 한다)
KO_AUX_DIR=/path/to/korean/build/chapters ./build-en.sh draft CH06   # 4) PDF 조판
python3 tools/floatcheck.py out/main-en-draft.pdf CH06                # 5) 쪽 밖으로 사라진 그림·알고리즘이 없는지
python3 tools/textcross.py out/main-en-draft.pdf 1 54 --png /tmp/tc   # 6) 그림 라벨·여백 주석의 겹침 (잘라 낸 그림을 눈으로 본다)
```

`audit_tr.py`가 잡는 오류: 기준 줄 없음, `\korean{}` 밖의 한글, 남은 `\mycmt`, 환경·절·라벨·인용 키·그림·각주·색인의
순서나 개수 차이, 수식 차이(`\text{…}` 묶음은 통째로 빼고 비교한다. 한국어 조사가 영어로 바뀌며 위치가 달라지기 때문이다. 수식에 붙은 가운뎃점(`$\cdot1/\sqrt L$`)과 기호를 가운뎃점으로 이은 나열(`$Q\cdot K\cdot V$` → `$Q$`, `$K$`, `$V$`)은 같은 것으로 본다. 낱말 나열 뒤에 붙은 가운뎃점(`$\cdot\omega_0\cdot$`의 앞뒤)도 뗀다. `$25$만`처럼 수식 뒤에 한국어 큰 수 단위가 붙은 것은 영어에서 숫자로 풀리므로 비교에서 뺀다), 문단 수 차이, 수식 매크로 블록 차이.
경고: 문단 안 참조 차이, 영어 문단에 없는 숫자, 용어집과 다른 낱말.

## 빌드

`build-en.sh`는 번역하지 않은 장의 번호를 한국어 통합본 빌드의 `.aux`에서 가져온다(라벨이 같기 때문이다).
그래서 한국어 통합본을 먼저 한 번 조판해 두어야 한다(`../build.sh all`, 또는 원고 README의 단계).

```bash
./build-en.sh draft            # en/chapters 에 있는 장 전부 → out/main-en-draft.pdf
./build-en.sh draft CH06,CH07
./build-en.sh all              # 전 장이 번역된 뒤 → out/main-en.pdf
```

보고서에 한국어 그림을 쓴 목록이 나온다.

## 영문 그림

```bash
pip install -r ../../requirements.txt        # 노트북을 만든 버전 (그림의 수치가 본문과 같게)
python3 tools/make_en_figs.py CH06 --log out/figlogs   # --log: 노트북 출력(본문 수치 대조용)
python3 tools/check_en_figs.py CH06
```

수치가 기계나 벽시계에 따라 달라지는 노트북은 `tools/make_fig_pair.py`로 한 번 실행해 한국어 그림과 영문 그림을 함께 만든다. 두 판의 그림과 본문 수치가 모두 그 한 번의 실행에서 나온다.

노트북은 그대로 두고 `KO_FONT = None`(영어 라벨), `SAVE_PDF = True`로 실행하며, 글꼴(NanumGothic)과 크기(580.9×364.9 pt)를
한국어 그림에 맞춘다. 그 전에 그 장 노트북의 `lab(ko, en)` 영어 쪽을 한국어 라벨의 번역으로 고친다(한국어 출력은 바뀌지 않는다).
만든 그림은 한국어 그림과 곡선·수치를 대조하고, 노트북이 본문의 수치를 재현하지 못하는 그림과 1·2장의 합성 그림은 노트북을 다시 돌리지 않고 `tools/pdftr.py`로 한국어 그림의 글자만 영어로 바꾼다(글자 대응은 `tools/pdftr/*.tsv`).
`check_en_figs.py`는 세 가지를 본다. ① 빈 상자(`¤`): 글꼴에 없는 글자다. koreanize-matplotlib에 든 NanumGothic에는 U+2212(마이너스)가
없어 로그 눈금 `10^{-5}`가 `10¤5`로 찍혔다. `make_en_figs.py`가 DejaVu Sans의 마이너스를 더한 글꼴 사본을 쓰도록 고쳤다.
② 남은 한글. ③ 가장자리에 닿은 글자: 영어 축 이름이 길면 그림 밖으로 나가 잘린다(pdftotext는 잘린 글자를 조용히 버린다).
잘리면 라벨을 두 줄로 나누거나 줄인다.

## 한국어판이 바뀌었을 때

```bash
git fetch --depth=200 origin main     # 얕은 클론이면 기준 커밋까지 이력을 받아 둔다
python3 tools/sync_status.py --all    # 장마다 바뀐 문단 번호
```

바뀐 문단만 다시 옮기고 첫 줄의 커밋을 새 커밋으로 고친 뒤 `audit_tr.py`를 다시 돌린다.

## 웹판

웹판(`sswu-prism-lab/slides`)의 `scripts/dlbook/tex2vitepress.py --lang en`이 이 폴더의 장을 `/en/dlbook/`으로 바꾼다.
