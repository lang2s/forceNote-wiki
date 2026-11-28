# pipeline — 반자동 제작

목표: 완전 무인이 아닌 "반자동". 사람이 잡는 곳은 대본 검수 / 녹음·화면 녹화 / 컷 승인 / 최종 시청.
방향과 근거는 Research(조사)/영상 제작·편집 방향.md (2026-11-28, 사례 영상 12편 기반).

## 제작 흐름 (오디오 먼저)
1. 대본 확정 → `scripts/narration.py`로 녹음 원고 추출
2. 본인 목소리로 문단별 녹음
3. Claude Code(Mac 로컬)가 Whisper 받아쓰기 → 반복·버벅임 컷 목록 제안 → 운영자 승인 → auto-editor로 컷 적용, DaVinci Resolve 타임라인(FCPXML) 내보내기
4. Developer Edition 화면 녹화 (OBS 또는 Cursorful, 조작만)
5. 자막: 자른 오디오 재받아쓰기 → `scripts/align_srt.py` (글자는 대본, 시각은 받아쓰기)
6. 모션 그래픽: HyperFrames로 Editing(편집)/motion-style.md 톤 유지
7. DaVinci Resolve 무료판에서 운영자 최종 손질
8. 챕터·설명란·썸네일·쇼츠 후보 → 운영자 확인 → Studio에서 업로드

## 진행 순서
1. setup-mac.md — Mac 제작 환경 설치
2. t01-hook-test.md — T01 훅 30초로 전 과정 시험
3. T01 전체 편집, 피드백은 Editing(편집)/editing-rules.md에 누적
4. T01 쇼츠 3개 파생

## 규칙
- Claude는 편집 전에 Editing(편집)/의 editing-rules.md, glossary.md, motion-style.md를 먼저 읽는다
- 컷·쇼츠·효과음은 목록으로 제안하고 승인 후 적용
- 출력물(mp4, wav, mp3)은 git에 넣지 않는다 (.gitignore). 원본·작업 파일은 로컬 작업 폴더 /Users/a/Desktop/forceNote
- API 키는 .env 에만 (gitignore 됨)

## 하지 않는 것 (2026-11-28 결정)
- TTS·보이스 클론 나레이션 (본인 목소리 원칙). 이전 계획의 TTS 비교 실험은 보류
- Playwright 자동 화면 녹화 (Developer Edition 시연은 사람이 녹화). 이전 계획의 record/ 실험은 보류
- 완전 무인 업로드, 유료 생성 크레딧(Higgsfield 등), 실사 3D

## 참고
- Research(조사)/영상 제작 도구 비교.md — 단계별 도구·가격 (2026-11-28 확인)
- Research(조사)/코드로 영상 만들기 도구 조사.md — HyperFrames·Remotion 등
- Research(조사)/youtube-automation-landscape.html — 2026-09 자동화 지형도
