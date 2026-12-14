# Claude x Figma design skills — NOWB

- Source: https://www.instagram.com/p/Dg59y9CmK54/
- Author: @designer.nowb
- [검증 기록](../../verified/01-design-skills-icons.md)

- figma-designer
- audit-design-system
- balise-ui-states

설치 여부는 실행 환경에서 별도로 확인한다.

[기존 검증 기록](../../verified/01-design-skills-icons.md#ig-Dg59y9CmK54)

## 검증 노트 요약

> 2026-12-14 원본 확인 기록([노트](../../verified/01-design-skills-icons.md#ig-Dg59y9CmK54))에서 옮겼다. 다르면 노트와 [정정 이력](../../CORRECTIONS.md)이 우선한다.

- 확인 범위: 슬라이드 6장 모두 봄
- 한 줄 요약: 개발용 말고 디자인 작업용으로 작성자가 직접 시험해 고른 Claude+Figma 스킬 3종(한국어 게시물).
- 슬라이드별 핵심:
  1) 표지 "클로드 x 피그마 UI 디자인을 위한 AI 밥티 싹 빼는 피그마 디자인 스킬", 손글씨 "개발용 말고 디자인용 스킬들로 모아봄"
  2) figma-designer "디자인 시스템까지 한 번에 만들기": 로그인 화면 + 컴포넌트 화면 예시. 설치 `npx skills add https://github.com/elayadesign/ai-design-skills --skill figma-designer`. 화면 만들며 변수·텍스트 스타일 자동 세팅, 오토레이아웃·컴포넌트 규칙 준수, 스킬 내장 시스템 기준이라 내 브랜드 규칙은 미리 알려 줘야 함
  3) audit-design-system "디자인 시스템에 맞는지 점검하기": 예시 결과 직접 그린 상단바 18곳, 입력란 18개, 컴포넌트에서 분리된 편집 칩 8개. 설치 `npx skills add https://github.com/edenspiekermann/Skills --skill audit-design-system`. 원본은 건드리지 않고 보고서로 알려 줌
  4) balise-ui-states "빠진 화면 채우기": 기존 화면 1개 → 비어 있던 흐름을 채운 화면 3개. 로딩·에러·빈 화면·오프라인 상태 추가, 화면이 언제 나오고 어디로 이어지는지 정리, 복사본에서 작업. 설치 `npx skills add https://github.com/mrstev3n/balise-skills --skill balise-ui-states`
  5) "프로필 링크 / 댓글 [스킬]": 캐러셀의 실행 프롬프트를 캡처해 붙여 넣으면 설치 끝, 원본 링크·가이드는 댓글 [스킬] 또는 프로필 링크(NOW+BE 노트 사이트)
  6) 작성자 소개 "비전공자 디자이너의 피그마 독학 꿀팁" @designer.nowb
- 본문에서 얻은 정보: ① figma-designer: "금융 앱 로그인 화면"을 부탁하면 다크/라이트 2벌 + 변수·텍스트 스타일·스타일가이드까지 세팅 ② audit-design-system: 화면이 스타일가이드를 따르는지 점검, 아직 컴포넌트가 아닌 것·분리된 컴포넌트·화면마다 다른 요소를 찾음 ③ balise 시리즈: 로딩·에러·빈 화면을 채우고, 긴 글·빈 값을 넣어 깨지는 곳을 찾음, 원본은 두고 복사본에서 작업. ②③은 기존 디자인이 있어야 제대로 쓸 수 있음. 링크는 캐러셀과 프로필 링크에 있다고 함. 프로필에 "AI로 생성한 프로필" 표시, 공동 게시 계정 design.nowb.
- 링크 확인표:

| 이름 | URL | 열림 | 실제로 본 내용 | 무료/유료·설치법 |
|---|---|---|---|---|
| figma-designer | https://github.com/elayadesign/ai-design-skills | 열림 | 별 17.6k, MIT. landing-page-design, figma-designer(간격·반경·색 변수, 텍스트 스타일, 오토레이아웃, 모든 상태의 컴포넌트, Foundations 프레임) | 무료. `npx skills add elayadesign/ai-design-skills --skill figma-designer` |
| audit-design-system | https://github.com/edenspiekermann/Skills | 열림 | 별 70. Figma 디자인 시스템 스킬 3개(apply-design-system, audit-design-system, fix-design-system-finding). Figma MCP(get_design_context, use_figma 등)가 먼저 연결돼 있어야 함 | 무료. README는 skills 폴더 복사 방식 안내. npx 명령은 README 앞부분에는 없고 게시물 3번 장과 data.json에 있음(`npx skills add https://github.com/edenspiekermann/Skills --skill audit-design-system`) |
| balise-ui-states | https://github.com/mrstev3n/balise-skills | 열림 | 별 14, Apache-2.0, 프랑스어 스킬 카탈로그(Claude Code·Codex·Cursor·Figma Agent·Figma Make). balise-ui-states 항목과 Figma판 있음 | 무료. `npx skills add mrstev3n/balise-skills --skill balise-ui-states` |

- md와 다른 점: 이 컬렉션은 data.json에만 있고 collections 폴더에 md 파일이 없음. 또 data.json 안에서 키 이름이 섞여 있음(이 항목·Noah·Nisha는 `source_url`, 나머지는 `source`).
