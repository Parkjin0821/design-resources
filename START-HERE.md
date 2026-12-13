# START HERE — 반드시 이 순서로 읽는다

이 저장소를 쓰는 AI는 아래 순서를 건너뛰지 않는다.
순서를 지키지 않은 답변은 레퍼런스를 제대로 쓴 것이 아니다.

## 읽는 순서 (필수)

1. `START-HERE.md`
2. `README.md`
3. `CLAUDE.md`
4. `DESIGN-TRANSLATION.md`
5. `CREATIVITY.md`
6. `manifest.json`
7. 작업에 맞는 카테고리의 `data.json`
8. 필요한 `collections/*.md`
9. 폰트 작업이면 폰트를 고르기 전에 `fonts/USABLE.md` (여기 있는 무료 폰트만 후보. `fonts/INDEX.md`는 검수 기록일 뿐 후보 목록이 아니다)

## 확인 절차

답변을 시작할 때, 어떤 파일을 읽었는지 한 줄로 밝힌다.
예: `읽은 파일: START-HERE.md, DESIGN-TRANSLATION.md, CREATIVITY.md, fonts/USABLE.md, posters/data.json`

## 최신 버전 확인 (2026-12-13 기준)

- 전체: 카테고리 11개, 컬렉션 65개, 항목 505개
- `fonts/USABLE.md`의 무료 폰트: 57종
- 이 숫자와 다르면 옛날 버전을 읽고 있는 것이다. `git pull` 하거나 파일을 다시 읽는다.

파일을 열 수 없으면 추측하지 말고, 열 수 없다고 말하고 필요한 파일을 요청한다.

## 원본 게시물 보기 (필수)

- `collections/*.md`의 설명은 원본이 아니다. 레퍼런스로 쓰는 컬렉션은 맨 위 `Source` 게시물을 직접 열어 슬라이드 끝까지 이미지를 보고 원칙을 뽑는다
- 영상 슬라이드는 장면을 넘겨 보고, 릴스는 장면 몇 개를 확인한다
- 인스타그램은 로그인하지 않아도 가입 안내 창을 닫으면 게시물이 보인다
- 열지 못한 게시물은 설명 글로 추측해 채우지 말고 못 봤다고 적는다
- 원본 이미지·로고·문구는 보고 배우기만 하고 결과물에 옮기지 않는다

## 폰트 규칙 (요약)

- 유료 원본은 후보에 넣지 않는다. 무료 대체재만 `fonts/USABLE.md`에 들어간다
- `unknown` / `free_claimed_unverified` / `free_personal_only` → 제작 사용 금지
- `free_ofl` → 원본 사용 가능
- 한글은 Pretendard 또는 Noto Sans KR과 조합

## 카테고리

- `design-skills/` — 컬렉션 5개, 항목 43개
- `fonts/` — 컬렉션 24개, 항목 156개
- `grids/` — 컬렉션 2개, 항목 11개
- `icons/` — 컬렉션 1개, 항목 5개
- `motion-graphics/` — 컬렉션 4개, 항목 16개
- `posters/` — 컬렉션 9개, 항목 73개
- `templates/` — 컬렉션 2개, 항목 110개
- `textures/` — 컬렉션 4개, 항목 15개
- `trends/` — 컬렉션 1개, 항목 5개
- `ui-design/` — 컬렉션 3개, 항목 19개
- `websites/` — 컬렉션 10개, 항목 52개

레퍼런스를 작업물에 녹이는 전체 프롬프트: [`PROMPT.md`](PROMPT.md)

창의성 장치: [`CREATIVITY.md`](CREATIVITY.md) — 충돌 조합, 제약, 과장, 감정 단어 3개.
