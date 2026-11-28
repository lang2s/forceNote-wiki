# pipeline — 자동 제작 실험

목표: 완전 무인이 아닌 "반자동". 사람이 잡는 곳은 대본 검수 / 시나리오 작성 / 최종 시청 세 곳.
근거와 도구 비교는 Research(조사)/salesforce-youtube-trend-report.html 6장.

## 실험 순서
1. tts-compare/   같은 300자 대본을 Typecast Basic · ElevenLabs v3/v2 · Google Chirp 3 HD로 생성해 청취 비교
2. record/        playwright-recast 또는 argo로 "레코드 생성 → Flow 실행" 데모 1편 시험 렌더 (Developer Edition 로그인)
3. remotion/      `npx remotion skills add` 후 슬라이드 컴포지션 1개
4. upload/        YouTube Data API 비공개 업로드 테스트 → 감사 신청 여부 결정

## 규칙
- 출력물(mp4, wav, mp3)은 각 실험 폴더의 out/ 에 두고 git에 넣지 않는다 (.gitignore)
- API 키는 .env 에만 (gitignore 됨)

## 참고 (조사 2026-09-06, Research(조사)/youtube-automation-landscape.html)
- 화면 파트 1순위: playwright-recast (trace → 줌·리플·자막 MP4), argo (Claude Code 스킬, 씬 manifest)
- 슬라이드: Remotion + remotion-dev/skills, md2video-audio-skill (Marp)
- 쇼츠 클리핑: Vizard / OpusClip (예약 게시 가능)
- 업로드: Data API 비공개 → 시청 후 공개. 미감사 프로젝트는 비공개 고정
- 제재 20건 중 소프트웨어 튜토리얼 0건. 나레이션 TTS 대체는 이득 사례 없음 → 본인 목소리 유지
