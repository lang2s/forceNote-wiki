"""대본(md 표) → 녹음 원고 / 나레이션 텍스트 추출.

사용법:
  python3 narration.py "T01 대본.md"                 # 전체를 녹음 원고(문단 번호)로 출력
  python3 narration.py "T01 대본.md" --from 00:00 --to 00:30 > hook.txt
표 형식: | 타임코드 | 화면 액션 | 나레이션 |  (Guidelines(지침)/script-template.md)
"""
import re, sys, argparse


def to_sec(tc):
    m, s = tc.split(":")
    return int(m) * 60 + int(s)


def rows(path):
    for line in open(path, encoding="utf-8"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and re.fullmatch(r"\d{1,2}:\d{2}", cells[0]):
            yield cells[0], cells[-1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("--from", dest="start", default="00:00")
    ap.add_argument("--to", dest="end", default="99:59")
    a = ap.parse_args()
    lo, hi = to_sec(a.start), to_sec(a.end)
    for i, (tc, text) in enumerate(rows(a.script), 1):
        if lo <= to_sec(tc) < hi:
            print(f"[{i:02d} {tc}] {text}\n")


if __name__ == "__main__":
    main()
