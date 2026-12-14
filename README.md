# 박진의 디자인 자료실

[분야별 탐색](catalog/README.md) · [분석 대기](verified/posts.md) · [뮤즈 접수](inbox/README.md) · [작업 시작](AGENTS.md) · [분석 양식](INTAKE.md) · [집계](manifest.json)

**Claude Code·GPT·Codex·듀엣은 모두 [공통 지침](AGENTS.md)을 먼저 읽는다.** 작업과 관련된 대기 자료를 찾아 원본을 열고, 실제로 관찰한 원칙을 시안과 비교한다. GitHub의 자동 검사는 문서와 데이터의 일관성을 확인한다. AI를 별도로 실행하거나 원본을 열람하지 않는다.

## 필요한 자료 찾기

[분류표](catalog/taxonomy.json)의 대분류와 세부 분류를 조합한다. 한 게시물에 여러 분야를 연결하므로 보관 위치와 검색 결과가 다를 수 있다. 첫 분류가 주 분야이며 나머지는 참고 가능한 분야다. 항목 수가 0인 분야도 분류표에 남긴다.

```sh
python find.py --pending
python find.py 포트폴리오 3D
python find.py 웹인터랙션 커서
python find.py 아이콘
python find.py "Instrument Serif"
```

검색어를 모두 포함한 기록을 찾는다. 결과가 없으면 분야별로 나눠 검색한다. 코드 실행이 어려우면 [분야별 탐색](catalog/README.md)에서 기록과 원본을 직접 연다. [정정 이력](CORRECTIONS.md)과 [취향](TASTE.md)을 함께 확인한다.

## 저장과 분석

- 뮤즈는 [주소 한 건](inbox/README.md)을 추가한다. 접수 파일은 유지하고 AI가 별도 분석 기록을 연결한다.
- 네 도구 중 요청받은 하나가 [원본 확인과 분류](INTAKE.md), 디자인 해석, 기획, 제작·구현, 검수·수정, 기록을 끝까지 담당한다. 어느 도구에서 시작해도 같은 [작업 기준](AGENTS.md)과 완료 조건을 적용한다.
- 기존 폴더의 집계와 전체 게시물 집계는 [현황](manifest.json)의 `categories`와 `catalog`에서 구분한다. 새 접수는 전체 게시물 집계부터 반영된다.
- [역할표](roles.md) · [원칙을 구현으로 옮기기](DESIGN-TRANSLATION.md) · [검수](quality.md)

## 기존 보관 폴더
- [colors/](colors/README.md) — 색 조합과 팔레트
- [`fonts/`](fonts/README.md) — 폰트. 유료 원본과 무료 대체 폰트, 라이선스 상태
- [`motion-graphics/`](motion-graphics/README.md) — 모션 디자인 도구와 레퍼런스
- [`websites/`](websites/README.md) — 웹사이트 레퍼런스와 프롬프트
- [`ui-design/`](ui-design/README.md) — UI 라이브러리와 인터페이스 레퍼런스
- [`posters/`](posters/README.md) — 포스터 디자인 레퍼런스
- [`portfolios/`](portfolios/README.md) — 포트폴리오 사이트·작품집·케이스 스터디 레퍼런스
- [`design-skills/`](design-skills/README.md) — AI 디자인 스킬과 도구
- [`templates/`](templates/README.md) — 템플릿과 리소스 사이트 모음
- [`icons/`](icons/README.md) — 아이콘 라이브러리와 아이콘 MCP
- [`grids/`](grids/README.md) — 그리드 시스템과 레이아웃 레퍼런스
- [`textures/`](textures/README.md) — 텍스처 팩과 레퍼런스
- [`trends/`](trends/README.md) — 디자인 트렌드 리포트

## 데이터 구조
각 카테고리:
- `README.md` — 카테고리 설명과 컬렉션 목록
- `data.json` — 기계가 읽는 인덱스 (`collections[]`, 각 항목에 `items[]`)
- `collections/YYYY-MM-DD-<slug>.md` — 컬렉션 상세
- `TEMPLATE.md` — 새 컬렉션 양식

기존 분야별 추가 절차는 상세 컬렉션을 직접 관리할 때 적용한다. 뮤즈는 수집함 방식만 사용한다. 새 폰트의 사용 조건과 대체 서체는 [폰트 관리 기준](fonts/README.md)을 확인한다.
