# 10 portfolio websites — designbyshiv

- Source: https://www.instagram.com/p/Dg5u-T8DJMM/
- Author: @designbyshiv._
- Posted: 2026-12-13

Only 6 domains printed; other 4 are DM-gated thumbnails (Olivier Larose etc.), not commented. Orange collage cover, white screenshot template.

## Items
- aarya.wtf
- huyml.co
- markys11.co.uk
- bohdan.design
- odama.io
- alejandromejias.com.au
- olivierlarose.com (표지 끝 장 썸네일에서 이름 확인, 2026-12-16 열어 봄)

## 직접 내려 본 기록 (2026-12-16, [site_probe.py](../../site_probe.py), 1440×900·390·움직임 줄이기)

| 사이트 | 내려가면 작업이 나오는 방식 | 만든 도구·라이브러리 | 스크롤 방식 | 움직임 줄이기·휴대폰 | 로그·무게 |
|---|---|---|---|---|---|
| aarya.wtf | 식탁보 위 소품 → 작업이 우표가 되어 옆으로 흐름, 오려 붙인 글자 제목 | 직접 만든 코드, webgl2 1개 + 2d 캔버스 다수 | 문서 스크롤 17.9화면 | 줄이기 규칙 5개, 정상 스크롤. 390 폭은 30초 안에 화면을 못 찍음 | 이미지 4.4MB·영상 6.5MB |
| huyml.co | 기울어진 작업 판이 아래에서 겹쳐 날아오름, 큰 번호와 오른쪽 목록(현재만 진함) | Framer, three.js r179 | 휠 가로채기(문서 높이 = 화면 하나) | 줄이기 규칙 0개. 줄이기 설정·390 폭 모두 검은 화면에서 멈춤 | 스크립트 오류 1건('uvs'), 텍스처 1138×14778 → 630×8192 축소 경고 |
| markys11.co.uk | 3D 갤러리 벽을 카메라가 걸으며 작품이 하나씩 가운데로 | React, three.js r128 | 휠 가로채기, 01/07 표시와 이전·다음 단추 | 줄이기 규칙 5개, 줄이기 설정에서 스크롤 이동 0 | 이미지 6.5MB |
| bohdan.design | 240px 문장이 단어별로 흩어짐 → 픽셀 블록 전환 → 거대 "Selected work" 가로 이동 → 어두운 바탕 왼쪽 썸네일 열·오른쪽 큰 화면 | Framer, Lenis, 2d 캔버스 | 문서 스크롤 11.4화면 + 관성, sticky 12개 | 줄이기 규칙 0개지만 스크롤은 됨, 390 폭 11.6화면 | 복구 가능 경고만, 받은 자료 3.9MB |
| odama.io | 3D 기계 화면 안에서 작업을 넘김, 아래로는 큰 카드 격자 | React, webgl2 | 문서 스크롤 13.6화면, 방향키 | 줄이기 규칙 14개, 빠른 보기 모드. 390 폭 첫 화면은 로딩 | 이미지 2.8MB·영상 1.8MB, 쿠키 창은 누르지 않음 |
| alejandromejias.com.au | 사례 이미지 2장이 화면을 채움 → "OTHER WORK" 사이 카드 묶음 3D 회전 → 거대 픽셀 글자 ABOUT | Framer, three.js r149, Lenis | 문서 스크롤 9.6화면 + 관성, sticky 6개 | 줄이기 규칙 0개, 정상 스크롤. 첫 화면 검정 3D 'A' 조형이 이번에는 보임(12-15 기록 보완) | 하이드레이션 경고 |
| olivierlarose.com | 작업 목록 표 하나(이름·분야·고객·연도), 줄에 올리면 반응 | React, Lenis·Locomotive | 문서 스크롤 2.3화면 | 줄이기 규칙 0개 | 글꼴만 불러옴, 매우 가벼움 |

- 공통: 7곳 중 4곳이 부드러운 스크롤(Lenis), 4곳이 three.js. 휠을 가로채는 두 곳(huyml, markys11)은 움직임 줄이기와 휴대폰에서 작업을 볼 수 없었다.
- 가져올 원리: 작업 면적을 크게(40~70%), 장면마다 다른 드러남, 위치 번호와 목록 함께, 빠른 보기 모드(odama).

## Images

![01](../images/2026-12-13-portfolio-websites-shiv/01.svg) — representative slide 1

![02](../images/2026-12-13-portfolio-websites-shiv/02.svg) — representative slide 2

![03](../images/2026-12-13-portfolio-websites-shiv/03.svg) — representative slide 3

[기존 검증 기록](../../verified/02-websites-ui-design.md#ig-Dg5u-T8DJMM)
