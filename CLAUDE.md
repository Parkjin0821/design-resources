> **먼저 [`START-HERE.md`](START-HERE.md)를 읽고 그 순서를 따른다.**

# Design Resources — Claude 사용 지침

인스타그램 등에서 모은 디자인 레퍼런스 라이브러리. Claude가 디자인 제작 시 참고하는 저장소다.

## 먼저 읽을 것 (순서 고정)
1. `START-HERE.md` (읽는 순서·원본 여는 법·믿는 순서를 자세히 설명)
2. `README.md`
3. `CLAUDE.md`
4. `CORRECTIONS.md` (원본 확인으로 찾은 정정. 컬렉션 md와 다르면 이것이 우선)
5. `DESIGN-TRANSLATION.md`
6. `CREATIVITY.md`
7. `IMAGES.md`
8. `manifest.json`
9. 작업에 맞는 카테고리의 `data.json`
10. 필요한 `collections/*.md`
11. 같은 카테고리의 `verified/*.md` (원본 슬라이드·링크를 직접 본 기록)
12. 폰트 작업이면 폰트를 고르기 전에 `fonts/USABLE.md` (여기 있는 무료 폰트만 후보. `fonts/INDEX.md`는 검수 기록일 뿐 후보 목록이 아니다)

최신 버전 확인 (2026-12-14): 컬렉션 100개, 항목 779개, `fonts/USABLE.md` 무료 폰트 62종, 원본 확인 100/100(`verified/`). 다르면 옛날 버전이다.

## 카테고리
- [`fonts/`](fonts/README.md) — 폰트. 유료 원본과 무료 대체 폰트, 라이선스 상태
- [`motion-graphics/`](motion-graphics/README.md) — 모션 디자인 도구와 레퍼런스
- [`websites/`](websites/README.md) — 웹사이트 레퍼런스와 프롬프트
- [`ui-design/`](ui-design/README.md) — UI 라이브러리와 인터페이스 레퍼런스
- [`posters/`](posters/README.md) — 포스터 디자인 레퍼런스
- [`design-skills/`](design-skills/README.md) — AI 디자인 스킬과 도구
- [`templates/`](templates/README.md) — 템플릿과 리소스 사이트 모음
- [`icons/`](icons/README.md) — 아이콘 라이브러리와 아이콘 MCP
- [`grids/`](grids/README.md) — 그리드 시스템과 레이아웃 레퍼런스
- [`textures/`](textures/README.md) — 텍스처 팩과 레퍼런스
- [`trends/`](trends/README.md) — 디자인 트렌드 리포트

## 폰트 규칙 (중요)
- `license_status: paid`인 원본 폰트는 제작에 쓰지 않는다. `free_alternative`에 적힌 무료 대체 폰트를 쓴다.
- `free_ofl` / `original`로 표시된 폰트만 원본을 바로 써도 된다.
- `unknown`, `free_claimed_unverified`, `free_personal_only`는 상업 제작에 쓰지 않는다. 확인 전까지 보류한다.
- 대체 폰트는 스타일 매칭이지 동일 폰트가 아니다.
- 대부분 라틴 전용이다. 한글은 Pretendard 또는 Noto Sans KR과 조합한다.

## 데이터 구조
각 카테고리:
- `README.md` — 카테고리 설명과 컬렉션 목록
- `data.json` — 기계가 읽는 인덱스 (`collections[]`, 각 항목에 `items[]`)
- `collections/YYYY-MM-DD-<slug>.md` — 컬렉션 상세
- `TEMPLATE.md` — 새 컬렉션 양식

## 새 자료 추가 규칙
- 카테고리 README의 "How to add a new collection"을 따른다.
- 폰트는 유료/무료를 확인하고, 유료면 무료 대체 폰트를, 무료면 라이선스와 출처를 기록한다.

## 제작 시 행동
- 레퍼런스를 고를 때는 이름만 나열하지 말고, 왜 이 작업에 맞는지와 실제 적용 방법(CSS, 레이아웃, 도구 URL 등)을 함께 제시한다.
- URL이 있는 항목은 그 URL을 그대로 사용한다. 없는 URL을 지어내지 않는다.
- 라이선스 미확인 폰트는 제작 코드에 넣지 않는다.


## 필수
- 제작 전에 `DESIGN-TRANSLATION.md`를 읽고, 분석→원칙→수치→자기 평가 순서로 작업한다.
- 폰트는 `fonts/USABLE.md`의 무료 폰트만 후보로 쓴다. 유료 원본과 미검증 폰트는 후보에 넣지 않는다.

창의성 장치: [`CREATIVITY.md`](CREATIVITY.md) — 충돌 조합, 제약, 과장, 감정 단어 3개.

이미지 규칙: [`IMAGES.md`](IMAGES.md) — 컬렉션마다 대표 이미지 3~6장, 설명과 짝지어 넣고, 제작 전에 이미지를 열어본다.

## 원본 게시물 확인 (필수)

레퍼런스를 쓰기 전에 컬렉션의 Source 게시물을 직접 열어 모든 슬라이드를 본다. `collections/*.md` 설명만으로 판단하지 않는다. 열지 못한 게시물은 보지 못했다고 밝힌다. 원본 이미지, 로고, 문구를 작업물에 그대로 가져오지 않는다.
