# Killer Portfolio — uxui.heroes

- Source: https://www.instagram.com/p/DgfRH4skWuL/
- Author: @uxui.heroes
- Posted: 2026-12-03 · Added: 2026-12-14

| Portfolio / example | Format (web / PDF / print) | What stands out | Notes |
|---|---|---|---|
| Arc Portfolio | web | 비디오테이프 부채꼴, 방향키로 작업 회전 | https://www.arcmarumo.com |
| wowww Studio | web | 소개 문장 단어 채움 → 색 픽셀 모자이크 전환 → 흰 바탕 2열 작업 카드 | https://wowww.art (슬라이드 이름 'Wowww Art') |
| Two26 Studio | web | 128px 제목 + 사람 일러스트, 문장 단어별 회색→검정 채움, 작업 격자가 겹치며 오름 | https://two26.studio |
| Sweet Tape | web | 293px 글자 가로 흐름 사이로 제품이 붙었다 떨어짐 | https://sweet-tape.com (제품 브랜드 사이트) |
| Adam Perlis | web | 유리판 셰이더 인트로, 건너뛰기·소리 선택 | https://adamperlis.com |

## 직접 내려 본 기록 (2026-12-16, [site_probe.py](../../site_probe.py), 1440×900·390·움직임 줄이기)

| 사이트 | 만든 도구·라이브러리 | 스크롤 방식 | 움직임 줄이기·휴대폰 | 로그·무게 |
|---|---|---|---|---|
| Arc | Webflow, 셰이더 캔버스(webgl2) | 휠 가로채기(문서 높이 = 화면 하나), 방향키 | 줄이기 규칙 7개, 그래도 스크롤 이동 0 | 오류 없음. 이미지 0.6MB |
| wowww | Next, Lenis, 2d 캔버스 9개 | 문서 스크롤 19화면 + 관성 | 줄이기 설정에서 정상 스크롤, 390 폭 15.6화면 | CSS 미리 불러오기 경고만 |
| Two26 | Webflow, GSAP·ScrollTrigger, Lenis | 감싼 상자 안 스크롤(문서 높이 = 화면 하나) | 줄이기 규칙 0개, 줄이기 설정에서 문서 이동 0 | SVG 속성 오류 반복. 이미지 12.5MB·영상 3.7MB |
| Sweet Tape | React, webgl2 4개 | 문서 스크롤 15.7화면 + 관성 | 줄이기 규칙 35개, 휴대폰 첫 화면은 로딩 색면 | 404 1건. 이미지 7.9MB |
| Adam Perlis | Astro, three.js r186, Lenis | 인트로가 끝나기 전 스크롤 이동 0 | 줄이기 설정에서도 인트로 화면 | 경고는 소프트웨어 렌더 경고뿐. 이미지 1.5MB |

- 공통: 작업이 나오는 장면의 작업 면적은 화면의 약 40~70%(눈대중). 전환 곡선은 빠른 감속형(cubic-bezier(0.16, 1, 0.3, 1))이 Arc·Sweet Tape에서 반복.
- 피할 것: 휠 가로채기만 있고 목록 대체가 없는 구조(Arc, Two26), 움직임 줄이기 규칙 없음(Two26), 10MB가 넘는 첫 화면 자료(Two26, Sweet Tape).

## 원본 근거
- [게시물 색인](../../verified/posts.md)에서 상태를 확인한다. 원본을 분석한 도구가 [분석 절차](../../INTAKE.md) 3절에 따라 `verified/reviews/DgfRH4skWuL.json`에 기록한다.
- 적용 매체와 원칙, 제안 수치:
