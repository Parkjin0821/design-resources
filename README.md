# Design Resources

[수집과 분석 절차](INTAKE.md) · [게시물별 확인 기록](verified/posts.md) · [취향 기록](TASTE.md)

**[공통 제작 지침 열기](AGENTS.md)** · [역할표](roles.md) · [검수](quality.md) · [자료 현황](manifest.json)

포스터, 웹페이지, 카드뉴스, 포트폴리오, 대시보드를 위한 레퍼런스 라이브러리다. 제작 규칙과 읽는 순서는 AGENTS.md 한 곳에서 관리한다. Claude는 같은 파일을 가져온다. 다른 도구에는 이 저장소와 공통 지침 경로를 함께 제공한다.

## 카테고리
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

## 새 자료 추가 규칙
- 카테고리 README의 "How to add a new collection"을 따른다.
- 폰트는 유료/무료를 확인하고, 유료면 무료 대체 폰트를, 무료면 라이선스와 출처를 기록한다.


- 정정할 때는 [정정 이력](CORRECTIONS.md)에 근거를 남기고 JSON과 상세 문서도 함께 고친다.
- 자료 변경 후 저장소 루트에서 `python check.py --update`로 집계를 갱신하고 `python check.py`로 검사한다. 외부 원본이나 라이선스의 현재 상태는 별도로 확인한다.
