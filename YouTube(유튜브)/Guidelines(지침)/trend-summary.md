---
tags: [youtube, forcenote, trend, Agentforce, 기준문서]
source: Salesforce 보도자료·Salesforce Developers Blog·Salesforce Ben (본문 출처 [1]~[5])
created: 2026-11-28
aliases: [trend-summary, 트렌드 요약, 인용 수치, AIforce]
---

# trend-summary.md

> 영상·설명란에서 인용해도 되는 Salesforce 트렌드와 수치. 여기 없는 수치는 "미확인"이라고 말한다.

---

- 상태: 운영자 확인 완료 (2026-11-28)
- 기준일: 2026-11-28
- 범위: Salesforce가 지금 가장 밀고 있는 것. 중심은 AI(Agentforce, AIforce).
- 사용 규칙: 영상·설명란에서 수치나 트렌드를 말할 때는 이 파일에 있는 것만 인용하고, 옆에 적힌 날짜를 함께 말한다. 여기 없는 수치는 "미확인"이라고 말한다.
- 갱신: Dreamforce(9월), TDX(봄), 정기 릴리스(Spring/Summer/Winter) 직후에 한 번씩. 갱신할 때 기준일을 바꾼다.

## 1. 한 줄 요약

Salesforce의 현재 메시지는 "Agentic Enterprise"다. 사람이 Salesforce 화면에 들어오는 대신, AI 에이전트와 Claude·Slack 같은 도구 안으로 Salesforce가 들어간다는 방향이다. (2026-09-16 Dreamforce 발표, 출처 [1])

## 2. Salesforce가 말하는 4층 구조 (2026-09-16, 출처 [1])

| 층 | 이름 | 한 줄 설명 |
| --- | --- | --- |
| 데이터 | Data 360 (구 Data Cloud) | 흩어진 데이터·메타데이터·메모리를 하나로 묶어 에이전트에게 맥락을 준다 |
| 업무 로직 | Customer 360 | Sales·Service·Marketing 등의 프로세스, 권한, 액션 |
| 에이전트 | Agentforce | 바로 쓰는 에이전트 + 직접 만드는 빌더 |
| 인터페이스 | AIforce (신규) | 위 전부를 Claude, Slack, Lightning 등 어떤 AI 화면에서든 쓰게 하는 층 |

## 3. 주요 제품·기능

| 이름 | 무엇인가 | 상태(확인일) | 인용 가능한 수치 | 주 대상 | 출처 |
| --- | --- | --- | --- | --- | --- |
| AIforce | Salesforce 데이터·로직·권한을 어떤 AI 인터페이스에서든 쓰게 하는 층. Claudeforce, Slackforce, Agentforce Coworker로 시작 | 2026-09-16 발표 | 없음 | 입문·개발 공통 | [1] |
| Agentforce Coworker | Lightning 검색창 안의 AI 팀원. 계정·활동·이력을 보고 답하고, 이미 만든 Agentforce 에이전트를 호출해 실행 | 2026-05-21 Beta 발표, Enterprise·Unlimited·Agentforce 1 Edition 대상 | 출시 35일 만에 사용자 10만 명 활성화 (2026-09-16 발표 기준) | 입문(사용자·어드민) | [1], [2] |
| Claudeforce / Salesforce in Claude | Claude 안에 사전 구성된 Salesforce MCP 서버. 영업 스킬 37개 포함 | 2026-09-16 기준 전체 고객 Beta | 영업 스킬 37개 | 입문·영업 | [1] |
| Salesforce Development plug-in for Claude Code | 개발용 Claude Code 플러그인 | 2026-09-16 발표 | 스킬 40개 이상 | 개발 | [1], [4] |
| Slackforce (Slack CRM, Slackbot, Slack Code) | Slack 대화에서 Salesforce 레코드 생성·수정, 팀 단위 AI 코딩 | 2026-09-16 발표 | 없음 | 입문·개발 | [1] |
| Headless Toolkit / HXL(Beta) / Hosted MCP | 모든 기능을 API·MCP 도구·CLI 명령으로 노출. Winter '27의 "가장 큰 개발자 주제" | Winter '27 (2026-10-09 롤아웃 완료 예정) | 없음 | 개발 | [4] |
| Agentforce Vibes IDE (구 Code Builder) | 브라우저 기반 VS Code. Setup에서 바로 열리고 CLI·확장 사전 설치 | 2026-04 TDX에서 Developer Edition에 추가 | Developer Edition 한도: 월 110요청, 150만 토큰 (2026-05-31 이후는 1회 할당만) | 개발 | [3] |
| Agentforce Vibes (AI 코딩) | org 메타데이터를 읽고 Apex·LWC·트리거를 생성. Plan / Act 모드 | Developer Edition 기본 모델 Claude Sonnet 4.5 (2026-04) | 위와 같음 | 개발 | [3] |

## 4. Winter '27 개발자 기능 (2026-10, 출처 [4])

- Multi-Agent Orchestration (GA): 전문 에이전트에게 위임
- Agent Script 신규 문법, 에이전트 대화에서 파일 업로드
- Apex 통합 테스트로 실제 callout 테스트 (Developer Preview)
- SOQL `FORMULA()`로 두 필드 비교 (Beta)
- Web Console (GA): 브라우저에서 코드 작성·실행
- ApexGuru: Apex 성능 안티패턴 스캔
- LWC 복합 템플릿 표현식 (GA), `lwc:external` (GA)

## 5. Developer Edition에서 시연할 수 있는가

지침상 시연은 Developer Edition org에서만 하므로, 영상 기획 전에 이 표를 본다.

| 기능 | Developer Edition | 근거 |
| --- | --- | --- |
| Agentforce, Data 360 | 가능 (2025-03부터) | [3] |
| Agentforce Vibes IDE, Agentforce Vibes, Hosted MCP Servers | 가능 (2026-04부터). 단, AI 요청 한도 있음 | [3] |
| Agentforce Coworker | 미확인. 발표 시 대상은 Enterprise·Unlimited·Agentforce 1 Edition | [2] |
| Salesforce in Claude (Claudeforce) | 미확인 | |
| Slackforce | 미확인. Slack 워크스페이스 필요 | |

## 6. 영상에서 쓸 수 있는 커뮤니티 수치 (2026-09-16 발표, 출처 [1])

- Trailblazer가 만든 앱 1,200만 개
- 하루 API 호출 96억 건
- AI가 생성한 코드 1억 5,600만 줄
- Trailhead 배지 1억 5,100만 개 이상

## 7. 이름이 바뀐 것

- Data Cloud → Data 360 [3]
- Code Builder → Agentforce Vibes IDE [3]
- 파트너 마켓플레이스는 "AgentExchange"로 표기 [1]

## 8. 미확인 (다음 갱신 때 확인)

- Agentforce Coworker를 Developer Edition에서 켤 수 있는지
- Coworker·Claudeforce의 한국어 지원 여부와 한국 리전 제공 여부
- Agentforce·Coworker 가격
- 한국 내 도입 현황 수치

## 9. 채널 운영에 쓰는 시장·플랫폼 수치 (조사일 2026-09-06, 출처 [5])

9월 트렌드 리포트 요약에서 옮겨 온 것이다. 위 1~8절(11월 기준)과 겹치지 않는 것만 남겼다. ※는 2차 출처·추정이라 영상에서 인용할 때 "추정"이라고 말한다.

### 수요 근거
- Agentforce World Tour Korea 2026 참석 6,000명 (2026-06-10)
- 사람인 salesforce 공고 247건 (2026-09), 국내 파트너사 약 40개, 신입 채용 상시(클로비스·뉴브릭·아이투맥스), 국비과정 기수당 30명
- 채용: Developer 수요 −12%·공급 +20%, Architect 수요 +27% (2025, Salesforce Ben) → 순수 Apex보다 Apex+Flow+Agent 아키텍처
- Agentforce ARR $1.5B (+240% YoY, FY27 Q2)

### 자격증 개편
- 24개 은퇴·16개 개명 (2026-07-24 발효, 2027-02-01 공식 은퇴)
- Admin 시험에 Agentforce 8% 신설 (2025-12-15), AI Associate 은퇴 (2026-02-02)

### 유튜브 규칙
- 2027-02-01부터 신규 수익화 기준 8,000시청시간 / 쇼츠 2,000만 조회 (현행의 2배). 기존 파트너는 면제
- 비진정성 콘텐츠 정책 (2025-07-15): AI 나레이션 자체는 금지 아님. "사람 손 0" 양산형이 문제
- YouTube API 감사 미통과 프로젝트는 업로드가 강제 비공개. 사실적 AI 아바타만 공개 라벨 의무

### 한국 시장
- 숏폼 일 1회 이상 시청 82.5%, 유튜브 쇼츠 이용률 82.2% (KT 나스미디어 2026 NPR)
- 네이버 2026-06 "메이트"(AI 브리핑 인용 창작자 보상) → 블로그 병행 근거
- 국산 CRM(세일즈맵)이 공격하는 지점: 가격, 도입 기간, 파트너 의존, 카카오/네이버웍스/알림톡/세금계산서 미지원

### 영어권에서 통하는 포맷
- Agentforce 단계별 데모 > 릴리스 Top N > 자격증 대비 > 커리어 Reality Check > Flow 튜토리얼
- 제목 패턴 "What is X? | How to … | Step-by-Step"
- 최상위 개인 채널도 YouTube 광고 수익은 월 $100~350※ → 수익은 강좌·코칭·컨설팅

### 9월 조사에서 확인 못 한 것
- 한국어 Salesforce 유튜브 채널 구독자·조회수(HypeAuditor 추정만 있음), 인프런 강의 유무, 네이버 카페·오픈카톡
- "Agentforce 사용 고객 10~15%", "2026-01 16채널 삭제"
- 한국어 TTS 자연스러움, 반자동 제작의 시간 절감치

## 출처

1. Salesforce 보도자료, "Salesforce Unveils AIforce, Bringing the Full Power of Its Platform to Any Interface" (2026-09-16): https://www.salesforce.com/ap/news/press-releases/2026/09/16/sg-salesforce-unveils-aiforce-bringing-the-full-power-of-its-platform-to-any-interface/
2. Salesforce Ben, "Salesforce Announces Agentforce Coworker: AI 'In Every Search Bar'" (2026-05-22): https://www.salesforceben.com/salesforce-announces-agentforce-coworker-ai-in-every-search-bar/
3. Salesforce Developers Blog, "New in Salesforce Developer Edition: Agentforce Vibes IDE, Claude 4.5, MCP" (2026-04): https://developer.salesforce.com/blogs/2026/04/new-developer-edition-agentforce-vibes-claude-mcp
4. Salesforce Developers Blog, "The Salesforce Developer's Guide to the Winter '27 Release" (2026-10): https://developer.salesforce.com/blogs/2026/10/developers-guide-to-the-winter-27-release
5. 9월 트렌드 리포트: Research(조사)/salesforce-youtube-trend-report.html (조사일 2026-09-06). 원문 출처 목록은 그 파일의 "주요 출처" 절

## 관련 노트
- [[intent]]
- [트렌드 리포트 (2026-09)](<../Research(조사)/salesforce-youtube-trend-report.html>)
