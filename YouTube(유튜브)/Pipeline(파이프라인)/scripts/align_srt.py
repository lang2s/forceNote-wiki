"""대본 문장 + Whisper 단어 시각 → SRT. 글자는 대본 그대로, 시각만 받아쓰기에서 가져온다.

사용법:
  python3 align_srt.py narration.txt whisper.json > out.srt
  narration.txt : 녹음한 나레이션 원문 (narration.py 출력 그대로 써도 됨, [01 00:00] 표시는 무시)
  whisper.json  : mlx-whisper / openai-whisper / faster-whisper의 word_timestamps 결과
                  {"segments":[{"words":[{"word":..,"start":..,"end":..}]}]}
옵션: --max 줄당 최대 글자 수(기본 22), --offset 초(타임라인 시작 위치 보정)
재녹음으로 같은 문장이 여러 번 있으면, 컷 편집 후의 오디오로 받아쓰기한 JSON을 쓴다.
"""
import re, sys, json, argparse, difflib

PUNCT = re.compile(r"[\s\.,!?…·~\"'“”‘’()\[\]-]")


def norm(s):
    return PUNCT.sub("", s).lower()


def chunks(text, maxlen):
    """문장 → 자막 줄. 문장부호에서 먼저 끊고, 길면 어절 단위로 나눈다."""
    text = re.sub(r"\[\d+ \d{1,2}:\d{2}\]", " ", text)
    out = []
    for sent in re.split(r"(?<=[.?!])\s+", " ".join(text.split())):
        if not sent:
            continue
        line = ""
        for w in sent.split(" "):
            if line and len(line) + 1 + len(w) > maxlen:
                out.append(line)
                line = w
            else:
                line = f"{line} {w}".strip()
        if line:
            out.append(line)
        # 문장 끝에 남은 짧은 꼬리(8자 미만)는 앞 줄에 붙인다
        # 어절 하나만 남은 줄은 뒤 줄과 합친다 (예: "Agentforce" + "Coworker까지요.")
        i = 1
        while i < len(out):
            if " " not in out[i - 1] and len(out[i - 1]) + 1 + len(out[i]) <= maxlen + 4:
                out[i - 1:i + 1] = [out[i - 1] + " " + out[i]]
            else:
                i += 1
        if len(out) >= 2 and len(out[-1]) < 8 and len(out[-2]) + 1 + len(out[-1]) <= maxlen + 8:
            out[-2:] = [out[-2] + " " + out[-1]]
    return out


def char_times(words):
    """받아쓰기 단어 → (정규화 글자, 시각) 목록. 단어 안 글자는 시간을 균등 분배."""
    chars, times = [], []
    for w in words:
        n = norm(w["word"])
        for i, c in enumerate(n):
            chars.append(c)
            times.append(w["start"] + (w["end"] - w["start"]) * (i / max(len(n), 1)))
        if n:
            times[-1] = w["end"]  # 단어 마지막 글자 = 단어 끝
    return "".join(chars), times


def align(lines, words):
    hyp, htimes = char_times(words)
    ref = "".join(norm(l) for l in lines)
    rmap = [None] * len(ref)
    for a, b, size in difflib.SequenceMatcher(None, ref, hyp, autojunk=False).get_matching_blocks():
        for k in range(size):
            rmap[a + k] = htimes[b + k]
    # 매칭 안 된 글자는 앞뒤 시각으로 선형 보간
    known = [i for i, t in enumerate(rmap) if t is not None]
    if not known:
        sys.exit("받아쓰기와 대본이 전혀 맞지 않습니다. 파일을 확인하세요.")
    for i in range(len(rmap)):
        if rmap[i] is None:
            prev = max((k for k in known if k < i), default=None)
            nxt = min((k for k in known if k > i), default=None)
            if prev is None:
                rmap[i] = rmap[nxt]
            elif nxt is None:
                rmap[i] = rmap[prev]
            else:
                rmap[i] = rmap[prev] + (rmap[nxt] - rmap[prev]) * (i - prev) / (nxt - prev)
    # 보간한 시각은 말 시작·끝과 어긋날 수 있어, 0.5초 안의 가장 가까운 단어 경계로 맞춘다
    starts = [w["start"] for w in words]
    ends = [w["end"] for w in words]

    def snap(t, edges):
        best = min(edges, key=lambda e: abs(e - t))
        return best if abs(best - t) <= 0.5 else t

    cues, pos = [], 0
    for l in lines:
        n = len(norm(l))
        start, end = snap(rmap[pos], starts), snap(rmap[pos + n - 1], ends)
        if pos:  # 앞 자막의 마지막 글자 다음에 처음 시작하는 단어가 이 자막의 시작
            nxt = [s for s in starts if s >= rmap[pos - 1] - 0.05]
            if nxt and abs(min(nxt) - rmap[pos]) <= 0.6:
                start = min(nxt)
        cues.append([start, end, l])
        pos += n
    for i in range(len(cues) - 1):  # 다음 자막 시작 전까지 유지, 최소 0.8초
        cues[i][1] = max(cues[i][1], min(cues[i][0] + 0.8, cues[i + 1][0]))
    return cues


def ts(t):
    ms = int(round(t * 1000))
    return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("narration")
    ap.add_argument("whisper_json")
    ap.add_argument("--max", type=int, default=22)
    ap.add_argument("--offset", type=float, default=0.0)
    a = ap.parse_args()
    lines = chunks(open(a.narration, encoding="utf-8").read(), a.max)
    data = json.load(open(a.whisper_json, encoding="utf-8"))
    words = [w for s in data["segments"] for w in s.get("words", [])]
    for i, (s, e, text) in enumerate(align(lines, words), 1):
        print(f"{i}\n{ts(s + a.offset)} --> {ts(e + a.offset)}\n{text}\n")


if __name__ == "__main__":
    main()
