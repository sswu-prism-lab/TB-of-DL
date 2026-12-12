#!/usr/bin/env bash
#
#  build.sh — 딥러닝의 이론적 배경 빌드 스크립트
#
#  쓰는 법
#     ./build.sh all            전권 통합본 (전자판 배포본, 참조 번호의 기준)
#     ./build.sh vol 3          3권만
#     ./build.sh draft CH06     6장만 (작업 중 빠른 확인용)
#     ./build.sh draft CH05,CH06
#     ./build.sh clean          보조 파일 삭제 (aux 오염 복구)
#
#  꼭 알아 둘 것
#   * vol / draft 빌드가 다른 장의 번호를 정확히 찍는 것은, all 빌드가
#     남긴 chapters/*.aux 를 읽기 때문이다. 처음 한 번은 all 을 돌려야 하고,
#     장을 새로 쓰거나 절 구조를 바꾼 뒤에도 all 을 한 번 돌려 번호를 정착시킨다.
#   * 결과물은 vol / draft 일 때 main.pdf 를 out/ 로 복사해 남긴다.
#     통합본 main.pdf 를 덮어쓰지 않기 위해서다. vol/draft 뒤에는 all 을 한 번 돌려
#     main.pdf 와 aux 를 통합본 상태로 되돌려 두는 것이 안전하다.
#   * pdflatex 를 한 줄에 두 번 이어 돌리지 않는다 (이 프로젝트에서 멈춘 적 있음).
#   * morewrites 가 main.mw 를 남기면 다음 패스에서 TeX 메모리가 터진다.
#     그래서 매 패스 전에 main.mw 를 지우고 extra_mem 을 올려 둔다.

set -u
cd "$(dirname "$0")"

export extra_mem_top=10000000
export extra_mem_bot=10000000
LATEX="pdflatex -interaction=nonstopmode -file-line-error"

pass () {          # pass "<TeX 앞머리>" <라벨>
  rm -f main.mw
  echo "  [pass] $2"
  if [ -z "$1" ]; then
    $LATEX main.tex > /tmp/dlbuild.log 2>&1
  else
    $LATEX "$1\\input{main}" > /tmp/dlbuild.log 2>&1
  fi
  local rc=$?
  if [ $rc -ne 0 ]; then
    echo "  !! pdflatex 실패 (pass $2). 마지막 오류:"
    grep -m5 "^!" /tmp/dlbuild.log || tail -20 /tmp/dlbuild.log
    return 1
  fi
  return 0
}

report () {
  echo
  echo "── 결과 ─────────────────────────────────────────"
  local pages
  pages=$(grep -o "Output written on main.pdf ([0-9]* pages" /tmp/dlbuild.log | grep -o "[0-9]*" | head -1)
  echo "  쪽수            : ${pages:-?}"
  echo "  오류            : $(grep -c '^!' main.log)"
  echo "  미정의 참조     : $(grep -c 'Reference.*undefined' main.log)"
  echo "  미정의 인용     : $(grep -c 'Citation.*undefined' main.log)"
  echo "  다시 돌리라는 경고: $(grep -c 'Rerun' main.log)"
  echo "─────────────────────────────────────────────────"
}

clean () {
  rm -f main.aux main.lof main.toc main.lot main.lol main.mw main.ind main.idx \
        main.ilg main.bcf main.run.xml main.bbl main.blg main.out main.synctex.gz
  rm -f chapters/*.aux
  echo "보조 파일을 지웠습니다. 다음 빌드는 ./build.sh all 로 시작하십시오."
}

MODE="${1:-all}"

case "$MODE" in
  clean)
    clean
    ;;

  all)
    echo "== 전권 통합본 =="
    pass "" "1/4" || exit 1
    echo "  [biber]"
    biber main > /tmp/dlbiber.log 2>&1
    pass "" "2/4" || exit 1
    pass "" "3/4" || exit 1
    pass "" "4/4 (정착)" || exit 1
    report
    ;;

  vol)
    V="${2:?권 번호를 주십시오 (예: ./build.sh vol 3)}"
    echo "== ${V}권 =="
    [ -f chapters/CH01.aux ] || echo "  (주의) chapters/*.aux 가 없습니다. 번호를 맞추려면 먼저 ./build.sh all"
    cp -f main.pdf out/_full_backup.pdf 2>/dev/null
    pass "\\def\\VOL{$V}" "1/3" || exit 1
    pass "\\def\\VOL{$V}" "2/3" || exit 1
    pass "\\def\\VOL{$V}" "3/3 (목차 정착)" || exit 1
    mkdir -p out && cp -f main.pdf "out/DLBook-vol${V}.pdf"
    report
    echo "  저장            : out/DLBook-vol${V}.pdf"
    echo "  (통합본 main.pdf 를 되살리려면 ./build.sh all)"
    ;;

  draft)
    D="${2:?장 이름을 주십시오 (예: ./build.sh draft CH06)}"
    echo "== 초안 빌드: $D =="
    [ -f chapters/CH01.aux ] || echo "  (주의) chapters/*.aux 가 없습니다. 다른 장 참조가 ?? 로 나옵니다. 먼저 ./build.sh all"
    pass "\\def\\DRAFT{$D}" "1/1" || exit 1
    mkdir -p out && cp -f main.pdf "out/draft.pdf"
    report
    echo "  저장            : out/draft.pdf"
    ;;

  *)
    sed -n '3,25p' "$0"
    exit 1
    ;;
esac
