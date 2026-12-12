# 원고 (LaTeX)

「딥러닝의 이론적 배경」의 LaTeX 원고입니다. 이 디렉터리가 책의 원본이며,
웹판(<https://sswu-prism-lab.github.io/slides/notes/dlbook/>)과 배포 PDF는
여기서 만들어집니다.

## 빌드

kaobook 클래스, pdfLaTeX + kotex, biber를 씁니다.

```bash
./build.sh all            # 전권 통합본 (참조 번호의 기준)
./build.sh draft CH06     # 한 장만 빠르게 확인
./build.sh clean          # 보조 파일 삭제
```

장이나 절 구조를 바꾼 뒤에는 `all`을 한 번 돌려 번호를 정착시켜야
`draft` 빌드에서 다른 장 참조가 `??`로 나오지 않습니다. 자세한 주의 사항은
`build.sh` 머리 주석에 있습니다.

## 구성

- `main.tex`, `bookconfig.tex`: 문서 머리와 권 구성
- `chapters/`: 들어가며(`CH00`), 1–57장, 부 마무리(`P*_closing`), 부록(`APX_*`), 맺으며(`CH99`)
- `images/`: 그림
- `kao*.sty`, `kaobook.cls`: kaobook 클래스 (참조 매크로는 `kaorefs.sty`)
- `main.bib`: 참고문헌

실습 노트북은 이 저장소의 `CHxx/` 디렉터리에 있습니다.
