---
tags: [youtube, forcenote, pipeline, setup, macos, claude-code]
source: [[영상 제작·편집 방향]] (2026-11-28) · auto-editor 29.3.1 시험 (2026-11-28) · HyperFrames 저장소 heygen-com/hyperframes (Apache-2.0, 확인 2026-11-28)
created: 2026-11-28
aliases: [Mac 설치 가이드, 제작 환경 설치, setup mac]
---

# Mac 제작 환경 설치

> 운영자 Mac에서 Claude Code가 초벌 편집을 하도록 받아쓰기·영상 처리·모션 그래픽 도구를 설치한다. 설치는 Claude에게 맡기고, 운영자는 권한 허용과 확인만 한다.

---

## 0. 준비
- Claude 데스크톱 앱 → 위쪽 **Code** 탭
- 작업 폴더: `/Users/a/Desktop/forceNote` (영상·오디오 원본은 여기, git에 넣지 않음)
- 이 저장소의 `YouTube(유튜브)/` 폴더도 같이 열어 둔다 (규칙 파일·스크립트)

## 1. Claude에게 줄 설치 지시문 (그대로 붙여 넣기)

```text
이 Mac에 유튜브 편집용 도구를 설치해 줘. 설치 전에 무엇을 깔지 목록을 먼저 보여 주고, 내가 승인하면 진행해.
1) Homebrew가 없으면 설치 안내
2) ffmpeg, Node.js 22 이상 (brew)
3) 받아쓰기: Apple Silicon이면 mlx-whisper, 아니면 openai-whisper. 모델은 large-v3-turbo, 한국어, 단어별 시각(word timestamps) JSON 출력이 되는지 --help로 확인
4) HyperFrames: Claude Code 플러그인으로 설치 (heygen-com/hyperframes). 설치 후 10초짜리 시험 영상 1개 렌더
5) auto-editor (무음 구간 찾기용)
끝나면 각 도구 버전과 시험 결과를 표로 보여 줘.
```

## 2. 설치 확인 (Claude가 보여 줄 표)

| 도구 | 용도 | 확인 |
|---|---|---|
| ffmpeg | 자르기·합치기·쇼츠 9:16 | `ffmpeg -version` |
| Node.js 22+ | HyperFrames 렌더 | `node -v` |
| mlx-whisper (또는 openai-whisper) | 받아쓰기 + 단어 시각 | 30초 녹음으로 JSON 생성 |
| HyperFrames | 모션 그래픽 | 시험 영상 렌더 |
| auto-editor | 무음 구간 | `auto-editor --version` |

## 2-1. 시험에서 확인한 것 (2026-11-28, MacBook Air)
- 설치: ffmpeg 9.1, Python 3.12(brew, 시스템 3.9라 추가), mlx-whisper 0.4.3, auto-editor 29.3.1을 `~/Desktop/forceNote/.venv`에, HyperFrames 플러그인 0.9.105. sudo 불필요
- Whisper large-v3-turbo 첫 실행 약 110초(모델 다운로드 포함), 30초 오디오 재실행 3초
- HyperFrames 플러그인 0.9.105가 npm에 없는 CLI 0.9.105를 찾아 실패 → `npx hyperframes@0.9.104`로 직접 실행해 해결(npm에 새 버전이 올라오면 해소될 것으로 추정)
- HyperFrames는 사용 통계 전송이 기본이다. 끄려면 명령마다 `HYPERFRAMES_NO_TELEMETRY=1`
- Noto Sans KR은 내장 폰트가 아니어서 google/fonts의 NotoSansKR[wght].ttf(OFL)를 프로젝트 assets/fonts에 넣어 쓴다
- 훅 27.5초 슬라이드 렌더 12초

Parakeet 받아쓰기는 한국어를 지원하지 않는다(25개 유럽어, NVIDIA 모델 카드). 받아쓰기는 Whisper만 쓴다.

## 3. DaVinci Resolve 연결 (무료판, 2026-11-28 결정)

Claude가 Resolve를 직접 조작하지 않고, Resolve가 여는 파일을 만들어 넘긴다. 무료판 실시간 조작 MCP는 Resolve 21.0.x까지만 동작해서 기본값으로 쓰지 않는다.

| 넘기는 것 | 만드는 방법 | Resolve에서 여는 법 |
|---|---|---|
| 컷 적용된 타임라인 | 승인된 컷 목록을 auto-editor로 적용해 FCPXML 내보내기 | File > Import > Timeline |
| 자막 | `scripts/align_srt.py` → `.srt` | 미디어 풀로 가져와 타임라인 자막 트랙에 놓기 |
| 모션 그래픽 | HyperFrames 렌더 MP4 | 미디어 풀로 가져와 V2 트랙 |
| 화면 녹화 | OBS/Cursorful 원본 | 미디어 풀 |

컷 적용 예 (auto-editor 29.3.1에서 확인, 시간은 `sec` 단위, 구간마다 `--cut-out` 반복):

```bash
auto-editor T01-hook.wav --edit none \
  --cut-out 3.2sec,5.0sec --cut-out 12.4sec,13.1sec \
  --export resolve -o T01-hook.fcpxml --no-open
```

**주의 (2026-11-28 Mac 시험):** auto-editor 29.3.1은 모노 wav를 넣으면 컷 결과 오디오가 2배속으로 줄어든다. 녹음은 스테레오로 저장하거나 먼저 `ffmpeg -i in.wav -ac 2 -ar 48000 in-stereo.wav`로 바꾼다. zsh에서 컷 구간을 변수로 넘길 때는 배열을 쓴다.

무음만 자동으로 줄일 때는 `--edit none`을 빼고 `--margin 0.2sec`를 준다. 자른 뒤의 오디오로 다시 받아쓰기해야 SRT 시각이 타임라인과 맞는다.

## 관련 노트
- [[t01-hook-test]] — 설치 후 첫 시험
- [[editing-rules]] · [[glossary]] · [[motion-style]] — Claude가 편집 전에 읽을 규칙
