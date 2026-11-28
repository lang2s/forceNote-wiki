# ForceNote — 한국어 Salesforce 교육 유튜브 채널 프로젝트

## 이 프로젝트가 뭔가
1인 운영 한국어 Salesforce 교육 채널. 운영자는 현업 Salesforce 개발자(Apex, 메타데이터/CLI, 외부연동 경험)이며 본업과 병행한다.
타깃: ① Salesforce 입문자·어드민·영업/CS ② Salesforce 개발자. 형식: 화면 녹화 튜토리얼 / 슬라이드 설명 / 쇼츠.

## 확정된 결정
- 채널: ForceNote (@ForceNote_Official). 소개 문구 "어제의 배움을 잊지 않기 위해 기록합니다." 배너·프로필은 남색·흰색 우주/네트워크 별자리 톤 (2026-11)
- 채널명·핸들에 "Salesforce"를 넣지 않는다 (상표 가이드라인). 제목·설명에서는 키워드로만 사용
- 시리즈: [트렌드] / [기초] / [개발 노트] / [쇼츠 60초 팁]. [트렌드](Agentforce, Agentforce Coworker, AIforce 등 Salesforce가 지금 밀고 있는 것)가 첫 시리즈. 각 시리즈 1편은 혼자 봐도 완결되는 "~란?" 입문편 (2026-11-28)
- 분량: 격주 롱폼 1편 + 쇼츠 2~3개(롱폼에서 파생, 2주에 나눠 업로드) (2026-11-28, 기존 "주 1편"에서 변경)
- 롱폼 길이: 개념·트렌드편 5~8분, 실습편 10~15분. 20분을 넘기면 두 편으로 나눈다
- 대상 표시: 제목 말머리([트렌드]/[기초]/[개발 노트]), 썸네일 오른쪽 위 배지(입문/개발/트렌드), 설명란 첫 줄 "대상: …"
- 제목: [말머리] [키워드] + [무엇을 하는지] + [숫자/결과], 60자 이내. 질문형·비교형·따라하기형 우선, 편 번호는 끝에
- 썸네일: 남색 배경 + 별자리 모티프, 한글 3~5단어 + 영어 키워드 1개, 대상 배지, 얼굴 없음
- 쇼츠: 롱폼에서 "면접 질문 1개" / "A vs B 비교 1개" / "에러 메시지 1개 해결" 중 하나로 파생
- [트렌드] 영상은 trend-summary.md의 "Developer Edition에서 시연할 수 있는가" 표를 먼저 본다. 안 되거나 미확인이면 슬라이드로 설명하고 그 사실을 영상에서 밝힌다
- 얼굴은 영상·썸네일 모두 노출하지 않는다 (2026-11-28)
- 녹화 org: Developer Edition 전용. 실제 고객·회사 데이터는 절대 화면에 띄우지 않는다. 가상 회사(김포모터스, 한강디테일링)만. 운영자 회사(LGCNS) org나 업무 내용은 소재로 쓰지 않는다
- 나레이션은 본인 목소리 우선. TTS는 쇼츠 리컷·해외 더빙 보조
- 설명란에 "본 채널은 Salesforce와 무관한 개인 채널" + "Salesforce is a trademark of Salesforce, Inc." 표기
- 대본 → 슬라이드 → 영상 각 단계마다 운영자 확인 후 다음 단계로

위 내용은 2026-11-28 운영자가 확정한 Claude 프로젝트 지침과 같다. 지침이 바뀌면 이 절도 같이 고친다.

## 폴더 구조
이 폴더는 forceNote-wiki 저장소 루트의 `YouTube(유튜브)/`다. 위키 본체(`forceNote-wiki/`)와 별개라 위키 작성 규칙·lint 대상이 아니다. 폴더명은 저장소 규칙대로 `English(한글)` 형식을 쓴다.

- Guidelines(지침)/    기준 문서: intent.md, script-template.md, description-template.md, title-and-checklist.md, trend-summary.md, playbook-summary.md(12편 목록)
- Scripts(대본)/    영상 대본. 파일명 `NN-slug.md`, 형식은 Guidelines(지침)/script-template.md
- Slides(슬라이드)/ 슬라이드 소스
- Recording(녹화)/    화면 녹화·내레이션 원본 (영상·오디오 파일은 git 제외)
- Editing(편집)/    완성 영상·자막·썸네일
- Research(조사)/       원 조사 자료: 플레이북 v1, 트렌드 리포트(2026-09), 자동화 지형도 (HTML, 브라우저로 열기)
- Pipeline(파이프라인)/   반자동 제작 실험 계획

## 브라우저 작업 (Chrome)
여러 컴퓨터의 Chrome이 같은 계정에 연결돼 있다. 헷갈리지 않게 아래 규칙을 지킨다.
- 브라우저 작업은 운영자 Mac의 Chrome에서만 한다.
  - 컴퓨터 이름: gimhyeon-uui-macbookair-local (MacBook Air, macOS)
  - Claude in Chrome 연결: osPlatform `macOS`, deviceId `3d0889fa-cd9a-4bd2-96e0-eca4e95ef24a` (2026-11-28 11:27 운영자가 다시 연결해 고름. 이전 ID a500bdbc-… 는 끊김. 표시 이름 "Browser N"은 연결 순서라 바뀔 수 있으니 이름으로 고르지 않는다)
- 시작할 때 `list_connected_browsers`로 목록을 보고 위 deviceId를 `select_browser`로 고른다.
- Windows 등 다른 컴퓨터의 브라우저(회사 PC P0A106243-001, HYUNSIG, DESKTOP-QL83ELB 포함)는 쓰지 않는다. 회사 PC 화면·계정은 특히 열지 않는다.
- 위 deviceId가 목록에 없거나, macOS 브라우저가 둘 이상이거나, 어느 쪽인지 확실하지 않으면 작업하지 말고 먼저 운영자에게 묻는다.

## 대본 작성 규칙
- 타임코드 / 화면 액션 / 나레이션 세 열. 훅 15초, 가치 약속 먼저
- 8분 이상이면 챕터 3개 이상. 챕터 타임코드는 설명란 템플릿에 그대로 복사
- 영어 기술용어는 한글 발음 병기하지 않고 영어 그대로 쓰되, 첫 등장 시 한 줄 설명
- 에러 장면은 지우지 않고 "이렇게 나면 여기를 보세요"로 쓴다

## Claude에게
- 새 작업 전에 Guidelines(지침)/intent.md 의 Open questions를 확인하고, 결정된 항목은 그 파일과 이 CLAUDE.md 둘 다 갱신한다
- 새 대본은 Guidelines(지침)/script-template.md 형식을 따르고, Guidelines(지침)/playbook-summary.md 의 12편 목록 번호를 유지한다. 새 주제는 목록에 추가 제안 형태로
- 트렌드·수치는 Guidelines(지침)/trend-summary.md 에 있는 것만 날짜와 함께 인용한다. 없는 수치는 "미확인"
- 도구 추가·자동화는 Pipeline(파이프라인)/README.md 의 실험 순서를 먼저 확인한다. 완전 무인 제작은 제안하지 않는다
