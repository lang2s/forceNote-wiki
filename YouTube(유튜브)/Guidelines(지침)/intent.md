---
tags: [youtube, forcenote, intent, 기준문서]
source: 운영자 작성 (Claude Academy AI-Native SDLC 형식)
created: 2026-09-06
aliases: [intent, 채널 기획, Open questions, 미결 질문]
---

# Intent: Salesforce 한국어 유튜브 채널

> ForceNote 채널의 문제·목표·제약·미결 질문. 방향이 바뀌면 이 파일부터 고친다.

---
Author: Tom (Salesforce 개발자). Status: draft. Created: 2026-09-06. Updated: 2026-11-28.

## Problem
한국어로 Salesforce를 "따라 하며 배울 수 있는" 영상이 사실상 없다. 존재하는 건 세일즈포스코리아·파트너사의 이벤트 클립, 미국 거주 개인의 5분 팁 25편, 2020년에 끝난 Apex Trigger 시리즈뿐이다. Flow 실습, Apex/LWC, 자격증 최신판(2026 개편 이후), 릴리스 해설은 한국어 영상이 0건에 가깝다. 반면 수요는 있다 — 월드투어 코리아 6,000명, 사람인 Salesforce 공고 247건, 파트너사 신입 채용 상시, 국비과정은 기수당 30명뿐. 개발자 회고와 커뮤니티에 "한국어 자료가 없어 Trailhead 영어로 독학했다"는 말이 반복된다.

## Proposed outcome
현업 Salesforce 개발자가 실제 org 화면으로 격주 1편씩 올리는 한국어 교육 채널 ForceNote(@ForceNote_Official).
- 시리즈 3개: [기초](어드민·비개발자) / [개발 노트](Apex·LWC·연동·Agentforce) / [쇼츠 60초 팁]
- 첫 시리즈: Agentforce Coworker 등 Salesforce가 지금 밀고 있는 AI 이슈 (2026-11-28 결정)
- 첫 3개월: 롱폼 12편 + 쇼츠 24개(9월 기준, 주 1편 가정. 격주로 바뀌어 재검토 필요). 2027-02-01(유튜브 수익화 기준 2배 상향) 전에 1,000구독·4,000시청시간 달성
- 영상마다 설명란에 텍스트 요약을 남겨 검색으로 온 사람이 영상 없이도 해결하게 함. 이 텍스트는 네이버 블로그로 재활용
- 수익은 유튜브 광고가 아니라 강좌·코칭·컨설팅 유입으로 설계. 유튜브는 검색 유입과 신뢰 구축용

## Affected users and systems
- 시청자: Salesforce 입문자·어드민·영업/CS 담당자, Salesforce 개발자(Java 전환자 포함), 취업 준비생(청년CRM101·SeSAC 수료생)
- 운영자: 본인 1인. 대본·녹화·편집·업로드 전부
- 시스템: Developer Edition org(녹화 전용), OBS/Cursorful, Vrew, Remotion·Playwright(반자동 파이프라인 실험), YouTube Data API, 네이버 블로그
- 커뮤니티: Trailblazer Community 서울 그룹, Seoul Dreamin'(2026-10-20)

## Constraints
- Salesforce 상표 가이드라인: 채널명·핸들·도메인에 "Salesforce" 사용 불가. 로고를 자기 브랜딩에 사용 불가. 스크린샷은 변조 없이, 귀속 문구 표기
- 회사 org·고객 데이터는 절대 화면에 띄우지 않음. Developer Edition + 가상 데이터만. 운영자 회사(LGCNS) org·업무 내용은 소재로 쓰지 않음
- 얼굴은 영상·썸네일 모두 노출하지 않음 (2026-11-28 결정)
- 유튜브 비진정성 콘텐츠 정책(2025-07): 완전 무인·양산형 금지. 나레이션은 본인 목소리 우선, TTS는 보조
- 시간: 본업 병행. 편당 5~8시간(수동)은 지속 불가 → 반자동 파이프라인으로 1~1.5시간 목표
- 예산: 월 3만 원 이내(TTS·도구 구독)

## Decided (2026-11-28)
- 채널명: ForceNote (@ForceNote_Official)
- 얼굴 노출: 안 함
- 주기: 롱폼 격주
- 첫 시리즈: [트렌드] 신설, Agentforce Coworker 등 현재 주요 AI 이슈

## Open questions
- 격주 전환에 따른 목표 재설정: 12편 완료 시점과 2027-02-01 전 1,000구독·4,000시청시간 목표를 유지할지
- 첫 영상: Agentforce Coworker는 Developer Edition 지원 미확인(발표 대상 Enterprise 이상). 직접 켜 보고 안 되면 슬라이드 설명편 또는 Agentforce(DE 가능)로 대체
- 초기 12편 재구성: v1(기초 7·개발 5) → [트렌드] 첫 시리즈를 반영해 다시 짜기
- 자격증 로드맵 편(24개 은퇴·16개 개명 해설)을 몇 번째로 넣을지
- 한국어 TTS 선택 (Typecast / ElevenLabs / Google Chirp 3 HD 청취 비교 전)
- 네이버 블로그 병행 여부와 주기

## References
- Research(조사)/salesforce-youtube-playbook.html — 채널 컨셉·12편·01편 대본·운영 템플릿 (v1)
- Research(조사)/salesforce-youtube-trend-report.html — 6축 조사와 전략 수정 제안 (2026-09-06)
- Guidelines(지침)/trend-summary.md — 인용 가능한 수치 (기준일 2026-11-28, 9월 수치 포함)
- 프로젝트 지침 (2026-11-28 확정) https://claude.ai/artifact/W4dxxQnf3B1wku4TJR3pYb

## 관련 노트
- [[playbook-summary]]
- [[trend-summary]]
- [[title-and-checklist]]
- [플레이북 v1](<../Research(조사)/salesforce-youtube-playbook.html>)
- [트렌드 리포트 (2026-09)](<../Research(조사)/salesforce-youtube-trend-report.html>)
