# START HERE — 반드시 이 순서로 읽는다

이 저장소를 쓰는 AI는 아래 순서를 건너뛰지 않는다.
순서를 지키지 않은 답변은 레퍼런스를 제대로 쓴 것이 아니다.

## 읽는 순서 (필수)

1. `START-HERE.md`
2. `README.md`
3. `CLAUDE.md`
4. `CORRECTIONS.md` (원본 확인으로 찾은 정정. 컬렉션 md·data.json과 다르면 이것이 우선)
5. `DESIGN-TRANSLATION.md`
6. `CREATIVITY.md`
7. `manifest.json`
8. 작업에 맞는 카테고리의 `data.json`
9. 필요한 `collections/*.md`
10. 같은 카테고리의 `verified/*.md` (원본 슬라이드·링크를 직접 본 기록. md에 없는 실제 주소·가격·라이선스가 여기 있다)
11. 폰트 작업이면 폰트를 고르기 전에 `fonts/USABLE.md` (여기 있는 무료 폰트만 후보. `fonts/INDEX.md`는 검수 기록일 뿐 후보 목록이 아니다)

## 확인 절차

답변을 시작할 때, 어떤 파일을 읽었는지 한 줄로 밝힌다.
예: `읽은 파일: START-HERE.md, DESIGN-TRANSLATION.md, CREATIVITY.md, fonts/USABLE.md, posters/data.json`

## 최신 버전 확인 (2026-12-13 기준)

- 전체: 카테고리 12개, 컬렉션 101개, 항목 784개
- `fonts/USABLE.md`의 무료 폰트: 62종
- 원본 확인 기록 `verified/`·`CORRECTIONS.md`: 컬렉션 100개 (2026-12-14). 12-14에 추가된 icons의 suraj 컬렉션은 아직 원본 게시물 확인 전이다
- 이 숫자와 다르면 옛날 버전을 읽고 있는 것이다. `git pull` 하거나 파일을 다시 읽는다.

파일을 열 수 없으면 추측하지 말고, 열 수 없다고 말하고 필요한 파일을 요청한다.

## 폰트 규칙 (요약)

- 유료 원본은 후보에 넣지 않는다. 무료 대체재만 `fonts/USABLE.md`에 들어간다
- `unknown` / `free_claimed_unverified` / `free_personal_only` → 제작 사용 금지
- `free_ofl` → 원본 사용 가능
- 한글은 Pretendard 또는 Noto Sans KR과 조합

## 카테고리

- `design-skills/` — 컬렉션 8개, 항목 59개
- `fonts/` — 컬렉션 31개, 항목 202개
- `grids/` — 컬렉션 5개, 항목 27개
- `icons/` — 컬렉션 2개, 항목 10개
- `motion-graphics/` — 컬렉션 5개, 항목 17개
- `posters/` — 컬렉션 19개, 항목 207개
- `templates/` — 컬렉션 4개, 항목 122개
- `textures/` — 컬렉션 4개, 항목 15개
- `trends/` — 컬렉션 2개, 항목 10개
- `ui-design/` — 컬렉션 3개, 항목 19개
- `websites/` — 컬렉션 14개, 항목 71개

- `colors/` — 컬렉션 4개, 항목 25개

레퍼런스를 작업물에 녹이는 전체 프롬프트: [`PROMPT.md`](PROMPT.md)

창의성 장치: [`CREATIVITY.md`](CREATIVITY.md) — 충돌 조합, 제약, 과장, 감정 단어 3개.

이미지 규칙: [`IMAGES.md`](IMAGES.md) — 컬렉션마다 대표 이미지 3~6장, 설명과 짝지어 넣고, 제작 전에 이미지를 열어본다.

## 원본 게시물 확인 (필수)

레퍼런스를 쓰기 전에 컬렉션의 Source 게시물을 직접 열어 모든 슬라이드를 본다. `collections/*.md` 설명만으로 판단하지 않는다. 열지 못한 게시물은 보지 못했다고 밝힌다. 원본 이미지, 로고, 문구를 작업물에 그대로 가져오지 않는다.
