---
tags: [youtube, forcenote, pipeline, test, t01]
source: [[T01 대본]] v0.2 훅 00:00~00:30 · [[영상 제작·편집 방향]] 4장 (2026-11-28)
created: 2026-11-28
aliases: [T01 30초 시험, 훅 시험, t01 hook test]
---

# T01 훅 30초 시험

> 전체 편을 만들기 전에 T01 훅 30초로 녹음 → 받아쓰기 → 컷 → 자막 → 모션 그래픽 → 편집 프로그램까지 한 번 돌려 본다. 여기서 나온 피드백이 규칙 파일의 첫 줄이 된다.

---

## 1. 녹음 원고 (대본에서 추출)

`python3 "YouTube(유튜브)/Pipeline(파이프라인)/scripts/narration.py" "T01 대본.md" --from 00:00 --to 00:30`

```text
[01 00:00] 앞으로는 Salesforce 화면에 들어가지 않고도 Salesforce를 쓰게 됩니다. 2026년 9월 Dreamforce에서 Salesforce가 직접 한 이야기인데요. 그 중심에 있는 게 오늘 다룰 Agentforce입니다.

[02 00:15] 안녕하세요, ForceNote입니다. 오늘은 딱 세 가지만 봅니다. Agentforce가 뭔지, Salesforce가 그리는 4층 구조, 그리고 요즘 많이 들리는 Agentforce Coworker까지요.
```

녹음 팁: 문단마다 2초 쉬고, 틀리면 그 문장을 처음부터 다시 읽는다(앞의 것은 Claude가 자른다). 파일명 `T01-hook.wav`로 작업 폴더에 둔다.

## 2. Claude에게 줄 지시문

```text
작업 폴더의 T01-hook.wav로 30초 시험 편집을 해 줘. 시작 전에 YouTube(유튜브)/Editing(편집)/의 editing-rules.md, glossary.md, motion-style.md를 읽어.
1) Whisper로 받아쓰기 (한국어, 단어 시각 JSON)
2) 다시 읽은 문장·버벅임·긴 무음 컷 목록을 시각과 이유로 보여 주고, 내 승인 후 잘라
3) 자른 오디오로 다시 받아쓰기 → Pipeline(파이프라인)/scripts/align_srt.py로 SRT 생성 (글자는 원고 그대로)
4) 슬라이드 1장(훅 문구)을 HyperFrames로 만들고 나레이션 길이에 맞춰 렌더 (motion-style.md 색·글꼴)
5) 승인된 컷으로 auto-editor --export resolve 타임라인(FCPXML)을 만들고, SRT·모션 MP4와 한 폴더에 정리 (setup-mac.md 3장)
끝나면 걸린 시간과 막힌 곳을 알려 줘.
```

## 3. 확인할 것
- 자막 글자가 원고와 같은가, 시각이 말과 맞는가 (0.1초 안팎 어긋남은 허용)
- 컷 제안이 맞았는가 (놓친 반복, 잘못 자른 곳)
- 모션 그래픽 톤이 슬라이드와 같은가
- 피드백은 "몇 초에 무엇을 어떻게"로 남기고, 확정된 것은 editing-rules.md에 추가

## 관련 노트
- [[setup-mac]] — 먼저 설치
- [[T01 대본]] — 원고 출처
- [[editing-rules]] — 결과 피드백을 쌓을 곳
