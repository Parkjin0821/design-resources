# 한글 무료 서체 — 피그마에서 쓰는 43가족

마지막 확인 2026-12-17. 견본을 한 가족씩 렌더해 눈으로 보고 적었습니다.

## 어디서 나왔나

- **피그마 무료 한글 서체 = 구글 폰트의 한글 가족 38개.**
  - 피그마의 기본 글꼴 목록은 구글 폰트입니다.
  - `fonts.google.com/metadata/fonts`에서 `korean` 글자 묶음이 있는 가족을 셌습니다.
  - 모두 SIL OFL이라 상업 작업에 쓸 수 있고, 글꼴 파일 자체를 팔 수만 없습니다.
- **피그마 목록 밖의 OFL 5가족:** Pretendard, Pretendard JP, SUIT, Wanted Sans, Spoqa Han Sans Neo.
  - PC에 설치해야 피그마(데스크톱 앱 또는 글꼴 설치 도구)에서 보입니다.
- 받은 파일은 작업 PC에 가족별로 보관하고, 가족마다 라이선스 파일을 함께 둡니다.
- 이 저장소에는 글꼴 파일을 올리지 않습니다(설명만).

작업용 해외 서체를 기준으로 찾으려면 [한글 지원과 한영 조합표](PAIRINGS-KO.md)를 본다. 설치형 픽셀 제목 후보에는 [Galmuri11](https://github.com/quiple/galmuri)도 있다.

## 고르는 순서

1. 먼저 **역할**을 정합니다: 본문, 제목, 손글씨, 장식.
2. 한 결과물에서 한글은 **두 가족까지** 씁니다(제목 하나 + 본문 하나).
3. 영문 짝은 [USABLE.md](USABLE.md)의 영문 서체에서 고릅니다. 아래 표의 "영문 짝" 칸이 출발점입니다.
4. 굵기가 하나뿐인 가족(표의 "1")은 제목 전용입니다. 본문에 쓰지 않습니다.

## 1. 본문·화면용 고딕

| 서체 | 피그마 | 굵기 | 눈으로 본 특징 | 쓸 곳 | 영문 짝 |
|---|---|---|---|---|---|
| Pretendard | 설치 필요 | 9 | 중립, 글자 폭 고름, 영문·숫자가 Inter 계열 | 문서·UI 기본 | Inter |
| Pretendard JP | 설치 필요 | 9 | Pretendard + 일본어 | 한·일 같이 쓰는 화면 | Inter |
| SUIT | 설치 필요 | 9 | Pretendard보다 둥글고 조금 넓음 | 서비스 UI, 앱 | Plus Jakarta Sans |
| Wanted Sans | 설치 필요 | 8 | 조금 좁고 단단함, 숫자가 또렷 | 큰 제목 + 본문 한 벌 | Inter, Archivo |
| Spoqa Han Sans Neo | 설치 필요 | 5 | 획이 곧고 담백, 영문이 Noto 계열 | 정보가 많은 화면 | Inter |
| Noto Sans KR | 있음 | 9 (가변) | 가장 중립, 얇은 굵기까지 고름 | 공공·연구 문서 | Inter, Noto Serif |
| Gothic A1 | 있음 | 9 | 네모꼴에 가까운 고딕, 조금 촘촘 | 잡지 본문, 표 | Archivo |
| IBM Plex Sans KR | 있음 | 7 | 기계적인 영문(IBM Plex)과 한 벌 | 기술 문서, 개발 도구 | IBM Plex Mono |
| Nanum Gothic | 있음 | 3 | 익숙한 고딕, 영문이 약함 | 오래된 양식에 맞출 때 | — |
| Asta Sans | 있음 | 6 (가변) | 넓은 자간, 기하학적 둥근 고딕, 가벼운 인상 (42dot) | 모빌리티·기술 브랜드, 영문 섞인 제목 | Space Grotesk |
| Gowun Dodum | 있음 | 1 | 획 끝이 붓처럼 살짝 부드러움, 따뜻함 | 에세이, 짧은 본문 | Fraunces |
| Nanum Gothic Coding | 있음 | 2 | 고정폭 | 코드, 표의 숫자 | Space Mono |
| Orbit | 있음 | 1 | 고정폭처럼 넓은 칸, 기하학적 | 기술·레트로 컴퓨터 느낌의 큰 글자. **작은 글씨 금지**([TASTE](../TASTE.md) 2026-12-17) | Space Mono, VT323 |

## 2. 명조(바탕)

| 서체 | 피그마 | 굵기 | 눈으로 본 특징 | 쓸 곳 | 영문 짝 |
|---|---|---|---|---|---|
| Noto Serif KR | 있음 | 8 | 표준 명조, 굵은 것까지 고름 | 책·보고서 본문, 명조 제목 | EB Garamond |
| Nanum Myeongjo | 있음 | 3 | 익숙한 명조, 영문이 약함 | 오래된 양식 | — |
| Hahmlet | 있음 | 9 (가변) | 현대적인 명조, 획 대비 큼, 영문이 넓음 | 잡지 제목, 음반 해설지 | Instrument Serif, Playfair Display |
| Gowun Batang | 있음 | 2 | 붓 느낌이 남은 부드러운 명조 | 시·가사·에세이 | Cormorant Garamond |
| Song Myung | 있음 | 1 | 무겁고 고전적인 붓 명조 | 큰 제목, 영화·음반 제목 | Bodoni Moda |
| Diphylleia | 있음 | 1 | 가늘고 대비 큰 장식 명조 | 큰 제목, 우아한 표지 | Bodoni Moda, Cinzel |
| Grandiflora One | 있음 | 1 | 머리카락처럼 가는 선, 장식적 | 아주 큰 제목에만 (작으면 안 보임) | Pinyon Script |

## 3. 굵은 제목용

| 서체 | 피그마 | 굵기 | 눈으로 본 특징 | 쓸 곳 | 영문 짝 |
|---|---|---|---|---|---|
| Black Han Sans | 있음 | 1 | 네모난 아주 굵은 고딕, 포스터 글자 | 짧은 굵은 문구. **음반·포스터 제목 금지**([TASTE](../TASTE.md) 2026-12-17) | Anton, Bebas Neue |
| Gasoek One | 있음 | 1 | 가장 무거움, 속 공간이 거의 닫힘, 넓음 | 짧은 단어 하나를 크게. **음반·포스터 제목 금지**([TASTE](../TASTE.md) 2026-12-17) | Unbounded, Archivo Black |
| Do Hyeon | 있음 | 1 | 굵고 각진 기하학 고딕 | 제목, 스티커 | Oswald |
| Jua | 있음 | 1 | 둥근 굵은 고딕, 친근함 | 식음료·어린이 | Fredoka |
| Bagel Fat One | 있음 | 1 | 둥글고 뚱뚱함, 귀여움 | 귀여운 로고·굿즈 | Shrikhand |
| Gugi | 있음 | 1 | 기하학 고딕에 점 장식 | 놀이·행사 제목 | Racing Sans One |
| Sunflower | 있음 | 3 | 굵기 대비가 있는 고딕, 손맛 조금 | 굵은 소제목 | Archivo |
| Kirang Haerang | 있음 | 1 | 거칠고 장난스러운 굵은 글씨 | 짧은 외침 | Luckiest Guy |
| Dongle | 있음 | 3 | 키가 작고 둥근 글자, 작게 보임 | 귀여운 라벨 (한 치수 크게) | Baloo 2 |
| Moirai One | 있음 | 1 | 테두리만 있는 둥근 풍선 글자 | 레트로 장식 제목 | Shrikhand |

## 4. 손글씨·장식

| 서체 | 피그마 | 굵기 | 눈으로 본 특징 | 쓸 곳 | 영문 짝 |
|---|---|---|---|---|---|
| Nanum Pen Script | 있음 | 1 | 볼펜 손글씨, 기울고 좁음 | 메모, 낙서 주석 | Caveat |
| Nanum Brush Script | 있음 | 1 | 붓펜, 가늘고 빠른 획 | 서명, 손편지 | Caveat |
| East Sea Dokdo | 있음 | 1 | 마커로 거칠게 쓴 굵은 손글씨 | 힙합·거리 느낌 포스터 | Rubik Wet Paint |
| Dokdo | 있음 | 1 | 마커 손글씨, 넓은 자간 | 짧은 손글씨 제목 | Patrick Hand |
| Gaegu | 있음 | 3 | 어린이 손글씨 같은 순한 획 | 어린이·교육 | Patrick Hand |
| Gamja Flower | 있음 | 1 | 둥근 연필 손글씨 | 다이어리 꾸미기 | Caveat |
| Hi Melody | 있음 | 1 | 가늘고 키 큰 손글씨 | 감성 문구 | Amatic SC |
| Cute Font | 있음 | 1 | 작고 둥근 손글씨, 작게 보임 | 짧은 라벨 | Amatic SC |
| Poor Story | 있음 | 1 | 반듯한 손글씨 고딕 | 짧은 안내 | Patrick Hand |
| Single Day | 있음 | 1 | 점이 하트, 굵은 손글씨 | 연애·기념일 | Chewy |
| Stylish | 있음 | 1 | 가벼운 붓 고딕 | 감성 제목 | Jost |
| Yeon Sung | 있음 | 1 | 굵은 붓 손글씨 | 전통·음식 | Rye |
| Black And White Picture | 있음 | 1 | 낡은 필름 자막처럼 얼룩진 글자 | 레트로 영화·음반 | IM Fell English |

## 음반·포스터 작업에서 써 본 것

- 음반 커버 시안(2026-12-17): 처음엔 제목 Black Han Sans, 큰 숫자 Gasoek One, 정보 Orbit였다. 사용자가 한글 서체가 마음에 안 든다고 해서 같은 날 바꿨다.
  - 바꾼 판: 제목은 콘셉트에서 나온 원과 막대로 **직접 그린 글자**, 숫자·정보는 Pretendard Black·Medium 한 가족.
  - 써 본 결과: Black Han Sans·Gasoek One은 썸네일·현수막에서 너무 흔해 싸 보였고, Orbit은 작은 글씨에서 고정폭처럼 벌어져 엉성해 보였다. 무료 목록 안의 나머지는 화면용 고딕이거나 손글씨라 음반 제목의 개성이 없었다.
- 규칙은 [TASTE.md](../TASTE.md) 포스터 절 2026-12-17 항목을 따른다.
- 빈칸을 채우려고 이 표의 모든 서체를 써 볼 필요는 없습니다. 작업마다 앞 작업과 다른 짝을 고릅니다([CREATIVITY.md](../CREATIVITY.md)).

## 아직 받지 않은 것

피그마 기본 목록에 없고 라이선스가 OFL이 아닌 무료 한글 서체(지마켓 산스, 에스코어 드림, 나눔스퀘어 네오, 배달의민족 서체 등)는 받지 않았습니다. 서체마다 사용 조건이 달라서, 쓸 일이 생기면 배포처의 조건을 확인한 뒤 이 표에 더합니다.
