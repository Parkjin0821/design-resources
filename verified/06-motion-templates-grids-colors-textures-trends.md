# 모션·템플릿·그리드·색·텍스처·트렌드 — 원본·링크 확인 노트

확인일 2026-12-14 · 게시물 23개 중 23개 열람 · 슬라이드 총 172장(캐러셀 21개) + 릴스 영상 2개(장면 캡처 각 3컷) · 링크 10개 중 10개 열림

읽는 법
- 원본은 모두 Instagram이다. 로그인하지 않고, 가입 창은 X로만 닫고 봤다.
- 링크는 Instagram이 아닌 외부 사이트만 센다. 10개 모두 직접 열어 본문을 읽었다. 각 카테고리의 data.json도 확인했는데 md에 없는 URL은 없었다.
- 게시일:
  - Instagram 페이지가 정확한 날짜를 보여 준 경우는 그 날짜를 적었다.
  - 'N일 전'만 보인 경우는 "약 MM-DD"로 적었다.
  - md 날짜와 1일씩 어긋나는 경우가 여러 건이다. 시간대(UTC/KST) 차이일 가능성이 크다.
- 슬라이드 안의 색 코드·수치·도구 이름은 화면에 보인 그대로 옮겼다.

---

# 모션그래픽 (motion-graphics)

<a id="ig-DgT5eRKT9SR"></a>

## Swinging-logo hero (pendulum) — @smartduke_technologies (게시 2026-11-28)
- 원본: https://www.instagram.com/reel/DgT5eRKT9SR/ · 확인: 릴스 영상. 장면 3컷 캡처, 캡션 전문 읽음
- 한 줄 요약: 로고 타일이 줄에 매달려 흔들리며 질문 문구를 답 문구로 바꾸는 웹 히어로 섹션. Claude Code용 프롬프트로 배포한다.
- 영상 장면별 핵심:
  1) 주황 배경 사이트 "WE GOT YOU." 위에 타일이 매달려 흔들림
  2) "Grab it. Throw it." 분홍 화면, 타일이 지나가면 "DONE."
  3) "Comment PROMPT" 안내, "NEED A BIRTHDAY CAKE?" 예시의 데스크톱·모바일 화면
- 본문에서 얻은 정보:
  - 영상은 Fable 5.2로 만들었다고 한다.
  - 댓글에 PROMPT를 남기면 무료 프롬프트를 준다.
  - 템플릿 페이지 smartduke.studio/templates/pendulum 안내.
- 링크 확인표:

| 이름 | URL | 열림 | 실제로 본 내용 | 무료/유료 |
|---|---|---|---|---|
| Smartduke Pendulum | https://smartduke.studio/templates/pendulum | 열림 | Next.js/TS/Tailwind/Three.js 판, 일반 HTML 판, Shopify 섹션 판. 3D 로고 타일이 줄에 매달려 흔들리며 질문을 답으로 지움. 방문자가 던질 수 있음. 외형 8종 | 혼합: 첫 섹션 코드는 Claude Code 프롬프트로 무료. 템플릿 1개 $9(1개 프로젝트), Full Access $199(70개 템플릿, 상업 무제한), WordPress 플러그인 별도 $9 |

- md와 다른 점: 없음

<a id="ig-Dgenm_Qlzvc"></a>

## 8 tools for motion designers — @noahelhadedy (게시 2026-12-03, 페이지 표시)
- 원본: https://www.instagram.com/p/Dgenm_Qlzvc/ · 확인: 슬라이드 10장 모두 봄(대부분 영상 슬라이드)
- 한 줄 요약: 모션 디자이너용 도구 8개를 한 장씩 보여 주는 소개 캐러셀.
- 슬라이드별 핵심:
  1) 표지 "Tools 4 Motion Designers"
  2) Swash: 키네틱 타이포 편집 UI, "KINETIC" 글자 고리
  3) Shotreel: "Add your screenshots. Watch them move", "146 ways to move", shotreel.app
  4) Cavalry: "Motion design reinvented… For free"
  5) Unicorn Studio: "Design something attention-worthy"
  6) LottieFiles
  7) anime.js: "Animation engine for the web"
  8) ShaderGradient: 프리셋 "00 Halo"
  9) GSAP: "Animate anything"
  10) 마무리 "Comment MOTION"
- 본문에서 얻은 정보: 댓글 MOTION을 남기면 목록을 준다는 안내뿐이다. 본문에 URL은 없고, 도구 주소는 md·data.json에 있다.
- 링크 확인표:

| 이름 | URL | 열림 | 실제로 본 내용 | 무료/유료 |
|---|---|---|---|---|
| Swash | https://swashmotion.com | 열림 | 브라우저용 키네틱 타이포 도구. 프리셋(font morph, axes wave, marquee 등), Figma 플러그인, 3D 감싸기, 효과음, 갤러리 37개 레이아웃 | 무료 체험 있음("Try it free"). 유료 요금은 홈에서 확인 못 함 |
| Shotreel | https://shotreel.app | 열림 | 스크린샷을 넣으면 움직이는 영상으로 만듦. 현재 템플릿 174개. 최대 4K, MP4/WebM, 끊김 없는 반복 | 혼합: 무료(템플릿 20개, 720p, 워터마크 없음, 프로젝트 2개). Pro 월 $9 또는 평생 $149 |
| Cavalry | https://cavalry.studio | 열림 | 실시간 2D 모션 도구(Mac/Windows). 스프레드시트 데이터 연동, Lottie 내보내기. Canva 산하 Enterprise 안내 | 개인 무료. 기업용은 별도 |
| Unicorn Studio | https://unicorn.studio | 열림 | "웹용 디자인 스튜디오". MCP로 Claude·Cursor·Codex와 연동. 효과 90개 이상, 글자 애니메이션 20개 이상, 4K MP4/WebM 내보내기 | 무료로 시작("Start creating free"). 유료 요금은 홈에서 확인 못 함 |
| LottieFiles | https://lottiefiles.com | 열림 | 무료·프리미엄 애니메이션 800,000개 이상. Lottie AI, Creator MCP, Figma·AE 플러그인 | 혼합(무료 가입 + 프리미엄) |
| anime.js | https://animejs.com | 열림 | JS 애니메이션 엔진(npm i animejs). Timeline, Stagger, Scroll Observer, Layout API, 글자·SVG·Three.js | 가격 표기 없음. 오픈소스, 후원 방식 |
| ShaderGradient | https://shadergradient.co | 열림 | Figma·Framer·React용 움직이는 그라디언트. 예시 색 "#64b4ff - #5c5c7c - #c8c8c8". Framer 플러그인 | 홈에 가격 표기 없음 |
| GSAP | https://gsap.com | 열림 | JS 애니메이션 라이브러리. ScrollTrigger, SplitText 등 플러그인 | 홈에 가격 표기 없음 |

- md와 다른 점:
  - 게시일: 페이지에는 12-03으로 나오고 md는 12-02다.
  - Shotreel 템플릿 수: 슬라이드는 "146 ways", 현재 사이트는 174개다.
  - md 가격 칸이 실제와 다르다. md는 Swash·Shotreel을 "not shown"으로 적었지만, 실제로는 Swash에 무료 체험이 있고 Shotreel은 무료/Pro $9/평생 $149 요금이 보인다.
  - md의 Swash 프리셋 예(Cylinder, Helix 등)는 이번에 본 홈 화면의 프리셋 목록과 표기가 다르다. 사이트 개편일 수 있다.

<a id="ig-Dg33atzoyNV"></a>

## Motion keywords 6 (yeonsidesign) — @yeonsidesign (게시 약 2026-12-13, 페이지 '21시간 전')
- 원본: https://www.instagram.com/p/Dg33atzoyNV/ · 확인: 슬라이드 9장 모두 봄(영상 슬라이드)
- 한 줄 요약: 모션 키워드 6개를 "어디에 쓰나 / 언제 쓰나"로 정리한 한국어 캐러셀.
- 슬라이드별 핵심:
  1) "이번엔 아스트라 6.3 출시;; 모션그래픽 키워드 모음"
  2) "다들 왜 이렇게 무리해;;"
  3) Stroke Draw 라인 드로잉: 로고·아이콘이 처음 나올 때. 제목이 그냥 떠서 밋밋할 때
  4) Bounce 바운스: 단어·스티커 같은 가벼운 요소. 글자가 딱딱해 심심할 때
  5) Morph 모프: 사진 틀·버튼 모양을 매끄럽게 바꿀 때. 화면 전환이 뚝 끊겨 보일 때
  6) Stagger 스태거: 사진·카드 여러 장. 한 번에 다 떠서 정신없을 때
  7) Mask Reveal 마스크 리빌: 사진·제품 첫 공개. 그냥 페이드라 아쉬울 때
  8) Kinetic Typography 키네틱 타이포: 브랜드명·짧은 문구 강조. 문구가 가만히 있어 안 읽힐 때
  9) "모션 프롬프트 6종 — 댓글에 [모션] 남겨주세요, DM으로 보내드릴게요"
  - 각 장 옆에 "Drawing" 스케치 예시가 붙어 있다.
- 본문에서 얻은 정보: 키워드 6개에 체크 표시, 해시태그 #Astra63 #ClaudeAI. 링크 없음. 프롬프트 원문은 DM으로만 준다.
- md와 다른 점:
  - md의 프롬프트 예시 문장은 원본에서 볼 수 없었다. 영상 속 입력창은 비어 있었고 원문은 DM 전용이다. 따라서 md 예시는 원본으로 검증되지 않는다.
  - 게시일: md는 12-12, 페이지는 약 12-13이다.

<a id="ig-Dg2NmJItmaI"></a>

## OddmentsLab — @oddmentslab (게시 약 2026-12-13, 페이지 '1일 전')
- 원본: https://www.instagram.com/reel/Dg2NmJItmaI/ · 확인: 릴스 영상. 장면 3컷 캡처(도구 격자 "ODS TOOLS"), 캡션 읽음
- 한 줄 요약: 키네틱·제너러티브 그래픽용 웹 도구 모음 사이트 소개.
- 영상 장면별 핵심: 1)~3) 도구 썸네일 격자와 효과 시연 화면
- 본문에서 얻은 정보: 모션·키네틱·제너러티브 그래픽용 웹 도구, 효과 20개 이상. oddmentslab.com.
- 링크 확인표:

| 이름 | URL | 열림 | 실제로 본 내용 | 무료/유료 |
|---|---|---|---|---|
| OddmentsLab | https://oddmentslab.com | 열림 | 도구 21개: Distort 4 / Paths & orbits 7 / Physics 5 / Layouts 5(Helix, Stretch … Cells 등) | 혼합: Free €0(전 도구, 720p, 워터마크, 비상업). Pro 월 €7.42(연 €89, 베타가). 상업 라이선스, 4K 60fps, HTML 코드, 자체 글꼴 |

- md와 다른 점:
  - 게시일: md 12-12, 페이지 약 12-13
  - 도구 수: 캡션은 "20개 이상", 사이트는 21개

---

# 템플릿 (templates)

<a id="ig-DgNTAGXiLew"></a>

## Top 100 websites every designer must know — @uxintace (by @uiux.build) (게시 2026-11-26)
- 원본: https://www.instagram.com/p/DgNTAGXiLew/ · 확인: 슬라이드 11장 모두 봄
- 한 줄 요약: 디자이너가 알아야 할 웹사이트 100곳을 분류별 이름 목록으로 정리한 캐러셀.
- 슬라이드별 핵심:
  1) 표지
  2)~11) 분류별 사이트 이름 목록. 첫 분류 Design Inspiration … 마지막 분류 3D Design Resources. 이름만 있고 URL은 없음
- 본문에서 얻은 정보: 저장·공유 안내. 링크 없음. 댓글에 다른 도구 추천("Simply Kanban Online", 링크 없음)이 하나 있다.
- md와 다른 점: 없음(분류·이름 목록 일치)

<a id="ig-DghW9QHkZdS"></a>

## 국내 디자인 스튜디오 100곳 — @nodd_mag (게시 2026-12-04)
- 원본: https://www.instagram.com/p/DghW9QHkZdS/ · 확인: 슬라이드 14장 모두 봄
- 한 줄 요약: 국내 디자인 스튜디오 100곳을 분야별로 인스타그램 계정·한 줄 소개·태그와 함께 정리.
- 슬라이드별 핵심:
  1) 표지
  2)~13) 번호 목록: 1~36 시각, 37~71 제품, 72~87 공간, 88~96 UX, 97~100 복합
  14) nodd 로고
- 본문에서 얻은 정보: 스튜디오 계정 약 20곳을 태그했다. 나머지 계정은 슬라이드에 적혀 있다. 외부 링크 없음.
- md와 다른 점: 분야별 개수는 일치한다. 표기만 조금 다르다. 슬라이드 표기는 "스튜디오 산 Studio San", "청춘 Chung Choon", "LTH(임태희 디자인 스튜디오)", "푸하하프렌즈" 등이다.

<a id="ig-DgxIU4yI1Lr"></a>

## 2027 design styles — @nidzzify (게시 약 2026-12-11, 페이지 '수정됨·3일 전')
- 원본: https://www.instagram.com/p/DgxIU4yI1Lr/ · 확인: 슬라이드 9장 모두 봄
- 한 줄 요약: 2027년에 뜰 디자인 스타일 7가지를 예시 이미지로 한 장씩 보여 줌.
- 슬라이드별 핵심:
  1) "2027 WILL LOOK DIFFERENT. 7 design styles"
  2) Neoclassical Design
  3) Imperfect
  4) Futuristic
  5) Clay Style
  6) Heatmap
  7) Handwritten
  8) Graffiti
  9) "FOLLOW FOR MORE — Comment STYLES"
- 본문에서 얻은 정보: 댓글 STYLES를 남기면 30개 이상 스타일 목록을 DM으로 준다. 링크 없음.
- md와 다른 점: 게시일(md 12-10, 페이지 약 12-11). 내용은 일치

<a id="ig-DgxZlS_E5kc"></a>

## Brand Style Guide template — @gg.designhub (게시 약 2026-12-11, 페이지 '3일 전')
- 원본: https://www.instagram.com/p/DgxZlS_E5kc/ · 확인: 슬라이드 7장 모두 봄
- 한 줄 요약: 가상 브랜드(TIGER PLYWOOD)로 보여 주는 브랜드 가이드 템플릿 구성 예시.
- 슬라이드별 핵심:
  1) "Steal my brand style guide template" (TIGER PLYWOOD 예시)
  2) 01 Logo
     - primary / secondary / icon-stamp
     - 여백 = 글자 하나 높이
     - 최소 크기 디지털 24px / 인쇄 15mm
     - 색 버전
     - 금지: 늘이기, 색 바꾸기, 그림자, 복잡한 배경
  3) 02 Colour
     - Forest Green #0F3D2E (RGB 15,61,46)
     - Tiger Orange #FF7A00 (255,122,0)
     - Bone #F5F1E8 (245,241,232)
     - Teak Brown #8B5E3C (139,94,60)
     - Slate Grey #4B5563 (75,85,99)
     - CMYK·Pantone 값도 함께 표기됨
     - 60-30-10 규칙: 중립 60%(Bone, Slate Grey) / 주색 30%(Forest Green) / 강조 10%(Tiger Orange)
  4) 03 Typography
     - Montserrat Bold/Semibold/Medium, Inter Regular/Medium
     - H1 48pt Bold, H2 32pt Semibold, Body 16pt Regular, Caption 12pt Medium
     - 줄간격 120~140%, 자간 0~2%
  5) 04 Imagery & Elements: 자연광·실제 질감 사진, 선 아이콘, 브랜드 패턴, 12단 레이아웃 그리드
  6) 05 Applications: 합판, 트럭, 안전모, 폴로티, 문구류, 상자
  7) "Want my template for free? Comment GUIDE"
- 본문에서 얻은 정보: 댓글 GUIDE를 남기면 무료로 준다. 캡션은 "6개 섹션"이라 하지만 슬라이드에는 5개 섹션만 나온다. 링크 없음.
- md와 다른 점:
  - md의 색 이름이 줄어 있다(Forest / Teak / Slate). 원본은 Forest Green / Teak Brown / Slate Grey다.
  - md에 없는 내용: 줄간격·자간 값, 12단 그리드, 로고 최소 크기·여백 규칙
  - 게시일: md 12-10, 페이지 약 12-11

---

# 그리드 (grids)

<a id="ig-DgHHNKbEyZO"></a>

## Logo grid system — @gg.designhub (게시 2026-11-23)
- 원본: https://www.instagram.com/p/DgHHNKbEyZO/ · 확인: 슬라이드 8장 모두 봄
- 한 줄 요약: 로고를 단위 격자·원 격자·각도 규칙으로 설계하는 방법.
- 슬라이드별 핵심:
  1) "Steal my grid system"
  2) 한 단위로 시작: 획 두께 = 1단위, 간격 = 1단위, 모서리 = ½단위
  3) 곡선은 원 격자, 황금비 1:1.618
  4) 각도 고정: 30° 차분 / 45° 균형 / 60° 역동
  5) 격자 먼저, 눈 보정은 나중(광학 보정)
  6) 아이콘과 글자를 한 격자에(Venlight 예시. baseline / cap height / x-height)
  7) 여백은 로고 자신의 x 단위로(RecycleWise 예시)
  8) "Grids aren't decoration. They're the strategy. Comment BRAND"
- 본문에서 얻은 정보: 댓글 BRAND 안내. 링크 없음.
- md와 다른 점: 마지막 장의 댓글 키워드 BRAND가 md에 없다. 나머지는 일치

<a id="ig-DgMmMXQlfAx"></a>

## Grid systems every designer should know — @thedesignchutney (게시 2026-11-25)
- 원본: https://www.instagram.com/p/DgMmMXQlfAx/ · 확인: 슬라이드 7장 모두 봄
- 한 줄 요약: 그리드 5종을 포스터 예시로 보여 줌.
- 슬라이드별 핵심:
  1) 표지
  2) Column(A SIMPLE FAVOR)
  3) Axial(olma)
  4) Hierarchical(빨간 스포츠카 포스터)
  5) Modular(SKYLINE)
  6) Radial(BEACON ACADEMY … VISUAL ARTS)
  7) Design Chutney Bootcamp 광고("From sketch to system")
- 본문에서 얻은 정보: 그리드 종류 설명과 부트캠프 홍보. 외부 링크 없음.
- md와 다른 점: 없음. md의 "SUPRA" 표기는 화면의 빨간 스포츠카 포스터에 해당한다.

<a id="ig-DgSD-l1iNrU"></a>

## Grid systems every designer should know — @nidzzify (게시 2026-11-28)
- 원본: https://www.instagram.com/p/DgSD-l1iNrU/ · 확인: 슬라이드 7장 모두 봄
- 한 줄 요약: 그리드 5종과 각각 어디에 맞는지.
- 슬라이드별 핵심:
  1) 표지 "Grid System"
  2) Radial: 원형 레이아웃, 인포그래픽, 행사 포스터
  3) Modular: 잡지, 대시보드, 편집 레이아웃
  4) Column: 웹사이트, 신문, 잡지
  5) Baseline: 타이포그래피, 책, 편집 디자인
  6) Axial: 포스터, 편집 레이아웃, 타이포 구성
  7) "Comment GRID to get the file link"
- 본문에서 얻은 정보: 댓글 GRID를 남기면 파일 링크를 준다. 링크 없음.
- md와 다른 점: 없음

<a id="ig-DgZ_WOBAshY"></a>

## Mastering grid system — @ankitgraphic (게시 2026-12-01)
- 원본: https://www.instagram.com/p/DgZ_WOBAshY/ · 확인: 슬라이드 8장 모두 봄
- 한 줄 요약: 그리드 6종을 한 장씩 예시로 보여 줌.
- 슬라이드별 핵심:
  1) 표지 "Mastering Grid System"
  2) Axial
  3) Baseline
  4) Column
  5) Hierarchical(Ferrari)
  6) Modular
  7) Radial
  8) "comment GRID — complete Grid Guide"
- 본문에서 얻은 정보: 캡션은 '스토리텔링 원칙 9가지' 이야기라서 슬라이드 내용과 맞지 않는다. 링크 없음.
- md와 다른 점: 없음(캡션 불일치는 md에도 적혀 있음)

<a id="ig-DgxVRCjjVcY"></a>

## Grid systems — @yel.creative (게시 약 2026-12-11, 페이지 '3일 전')
- 원본: https://www.instagram.com/p/DgxVRCjjVcY/ · 확인: 슬라이드 8장 모두 봄
- 한 줄 요약: 그리드 5종 예시와 "언제 무엇을 쓰나" 요약표.
- 슬라이드별 핵심:
  1) 표지
  2) Column(The Twisted Frame)
  3) Radial(Manifesto)
  4) Axial(OLMA)
  5) Hierarchical(Porsche)
  6) Modular
  7) 요약표
     - Column: 글과 이미지가 많을 때
     - Modular: 같은 비중 항목이 많을 때
     - Hierarchical: 큰 메시지 하나를 먼저
     - Axial: 차분·중앙·우아
     - Radial: 크고 활기참
  8) "Share with me"
- 본문에서 얻은 정보: 캡션은 1~5 순서로 설명하는데 슬라이드 순서와 다르다. 링크 없음.
- md와 다른 점:
  - 슬라이드 순서가 캡션 번호와 다르다. 내용은 md와 같다.
  - 게시일: md 12-10, 페이지 약 12-11

---

# 색 (colors)

<a id="ig-DgAW3lVEREJ"></a>

## Best Color Combo Part 15 — @346eur (게시 2026-11-21)
- 원본: https://www.instagram.com/p/DgAW3lVEREJ/ · 확인: 슬라이드 7장 모두 봄
- 한 줄 요약: 두 색 조합 5쌍을 이름·HEX와 함께 보여 줌.
- 슬라이드별 핵심:
  1) 표지 "Part 15 Best Color Combo"
  2) COFFEE BEAN #2E1E1F / RASPBERRY RED #E30B5C
  3) BERRY RED #C21121 / ICY BLUE #B3E6FB
  4) REGAL NAVY #0D3B66 / LEMON CHIFFON #FAF0CA
  5) VIBRANT CORAL #FE6F61 / MORNING BUTTER #F3D98F
  6) HUNTER GREEN #3E5F44 / SAND DUNE #DDD6B9
  7) 전자책 "Colors for Designers" 광고
- 본문에서 얻은 정보: 저장 안내와 전자책 홍보. 외부 링크 없음.
- md와 다른 점: 없음(HEX 모두 일치. 글자가 작아 해상도 한계에서 읽음)

<a id="ig-DgKtHZenw0Z"></a>

## 8 Color Palettes, 48 HEX — @vamshi.work (게시 2026-11-25)
- 원본: https://www.instagram.com/p/DgKtHZenw0Z/ · 확인: 슬라이드 10장 모두 봄
- 한 줄 요약: 6색 팔레트 8개(HEX 48개)와 팔레트별 추천 용도.
- 슬라이드별 핵심:
  1) 표지 "8 Amazing Color Palettes, 48 hex codes inside"
  2)~9) 팔레트별 6색 HEX와 용도
     - Ruby Red: 패션·뷰티·데이팅 앱
     - Ocean Teal: 여행·건강·테크
     - Forest Green: 웰니스·식품·친환경
     - Royal Plum: 프리미엄 브랜드·행사
     - Sunset Orange: 식품·피트니스·어린이
     - Monochrome: 내용·글자가 말하게
     - Slate Blue: SaaS·금융·대시보드
     - Soft Lavender: 명상·일기·에듀테크
  10) "Thanks for swiping"
- 본문에서 얻은 정보: 저장 안내. 링크 없음.
- md와 다른 점: HEX 48개는 md와 모두 일치한다. 다만 팔레트별 추천 용도 문장이 md에 없다.

<a id="ig-Dgppa3swK3_"></a>

## Color Pairs — Aqua Splash edition — @thedesignchutney (게시 약 2026-12-08, 페이지 '6일 전')
- 원본: https://www.instagram.com/p/Dgppa3swK3_/ · 확인: 슬라이드 9장 모두 봄
- 한 줄 요약: AQUA SPLASH #85CED1 한 색을 7가지 색과 짝지은 색 카드 캐러셀.
- 슬라이드별 핵심:
  1) 표지 "COLOR PAIRS WORTH SAVING. Color Of The Year Edition"
  2)~8) 공통: Aqua Splash #85CED1, RGB 133·206·209. CMYK는 화면 기준 근사치. 하단에 "Aqua Splash | PANTONE 14-4812 TCX, 화면 기준, CMYK 근사치" 표기
     2) TIDAL MERLOT: Burgundy #712F39 (RGB 113·47·57)
     3) LAGOON BLOOM: Mauve #7B3B75 (RGB 123·59·117)
     4) CITRUS SPLASH: Tangerine #F36216 (RGB 243·98·22)
     5) AFTER HOURS: Slate Blue #394671 (RGB 57·70·113)
     6) CHERRY CURRENT: Crimson #BF112B (RGB 191·17·43)
     7) MIDNIGHT DIP: Plum #351E28 (RGB 53·30·40)
     8) COASTAL CARAMEL: Toffee #9F602F (RGB 159·96·47)
  9) "Branding Sprint" 강좌 광고(4주, 온라인, 힌디·영어, 무료 참가)
- 본문에서 얻은 정보:
  - 캡션에 7쌍의 이름과 짧은 설명이 있다.
  - 색 출처는 @pantone으로 표기돼 있다.
  - Branding Sprint 홍보가 있다(링크는 프로필 안내뿐).
- md와 다른 점:
  - HEX·Pantone 번호는 모두 일치한다.
  - md는 CMYK가 "검증됨"이라 적었지만, 원본은 CMYK를 근사치라고 밝힌다. 작은 글씨라 CMYK 숫자는 정확히 옮기지 않았다.
  - 게시일: md 12-07, 페이지 약 12-08

<a id="ig-DgsAOoEk7Ne"></a>

## Color Combos — brand personality palettes — @raktimcreates (게시 약 2026-12-09, 페이지 '5일 전', 'AI 콘텐츠' 표시)
- 원본: https://www.instagram.com/p/DgsAOoEk7Ne/ · 확인: 슬라이드 7장 모두 봄
- 한 줄 요약: 세 색 띠 팔레트 5개를 색 이름과 분위기 단어로만 보여 줌. HEX는 없음.
- 슬라이드별 핵심:
  1) 표지 "Color Combos — Which Palette Is Your Brand's Personality?"(AI 생성 뱀 이미지)
  2) ROSY BLUSH(Sweet, Romantic) / PEACH CREAM(Soft, Airy) / DENIM SKY(Calm, Dreamy)
  3) OLIVE GROVE(Earthy, Rustic) / STONE LINEN(Quiet, Natural) / FOREST INK(Deep, Moody)
  4) MERLOT VELVET(Rich, Sophisticated) / LATTE FOAM(Warm, Gentle) / SAGE MIST(Fresh, Soothing)
  5) CHARCOAL SILK(Refined, Solid) / WARM SAND(Neutral, Elegant) / SOFT PEARL(Light, Serene)
  6) MIDNIGHT INDIGO(Dark, Sleek) / ICE WHISPER(Crisp, Clean) / VIOLET VOLTAGE(Vivid, Daring)
  7) "Comment 'Color' to get these color codes"
- 본문에서 얻은 정보: 댓글 COLOR를 남기면 색 정보를 DM으로 준다. 슬라이드·캡션 어디에도 HEX가 없다.
- md와 다른 점: 색 이름은 일치한다. md에 없는 분위기 단어(Sweet, Romantic 등)가 슬라이드에 있다. 게시일: md 12-08, 페이지 약 12-09.

---

# 텍스처 (textures)

<a id="ig-DgXCvW3Go5a"></a>

## Textures (Olivar) — @olivar.dsgn (게시 2026-11-30)
- 원본: https://www.instagram.com/p/DgXCvW3Go5a/ · 확인: 슬라이드 6장 모두 봄
- 한 줄 요약: 포스터 디자인에 쓸 텍스처 4종 예시(포르투갈어 게시물).
- 슬라이드별 핵심:
  1) 표지 "TEXTURAS"(문어 다리 포스터)
  2) 35MM Film Dust
  3) Holographic Foil Texture
  4) Brushed Metal
  5) Iridescent Foil Close Up
  6) "E aí, curtiu o conteúdo?" 저장 권유
- 본문에서 얻은 정보: 좋은 텍스처가 디자인에 깊이를 준다는 짧은 글. 저장 권유. 링크·배포 없음.
- md와 다른 점: 없음

<a id="ig-DgprusDE6jd"></a>

## Texture overlays — @prachis_designs (게시 약 2026-12-08, 페이지 '6일 전')
- 원본: https://www.instagram.com/p/DgprusDE6jd/ · 확인: 슬라이드 8장 모두 봄
- 한 줄 요약: 사진 위에 덮어 쓰는 오버레이 텍스처 7종 견본.
- 슬라이드별 핵심:
  1) 표지 "INSANE TEXTURES FOR YOUR NEXT DESIGNS"("Comment TEXTURE for the overlay file")
  2) Vintage Light Film
  3) Shattered Glass
  4) Burn Light
  5) Dotted Halftone
  6) Plastic
  7) Paper Grain
  8) Grunge Concrete
- 본문에서 얻은 정보: 댓글 TEXTURE를 남기면 파일을 준다. 쓰는 법은 혼합 모드를 바꾸고 불투명도를 조절하는 것. 링크 없음.
- md와 다른 점: 게시일(md 12-07, 페이지 약 12-08). 내용 일치

<a id="ig-DgvC2aogByP"></a>

## 300+ printed-paper textures — @zuliassets (게시 약 2026-12-10, 페이지 '4일 전')
- 원본: https://www.instagram.com/p/DgvC2aogByP/ · 확인: 슬라이드 5장 모두 봄
- 한 줄 요약: 인쇄 종이 질감 300개 이상 묶음 홍보.
- 슬라이드별 핵심:
  1) 표지 "+300 Printed-Paper Textures"
  2) Black Printed-Paper 견본 16칸
  3) Gray Printed-Paper 견본 16칸
  4) Vintage Printed-Paper 견본 16칸
  5) "Comment 'Textures' to Get +300 Printed-Paper Textures"
- 본문에서 얻은 정보: 댓글 Textures를 남기면 받을 수 있다. 가격·라이선스 표기는 없고 링크도 없다.
- md와 다른 점:
  - md에 없는 정보: 색 계열 3종(검정·회색·빈티지)
  - 게시일: md 12-09, 페이지 약 12-10

<a id="ig-Dgy-7nIDdmE"></a>

## Textures to steal for 2027 — @itsdesignare (게시 약 2026-12-12, 페이지 '2일 전')
- 원본: https://www.instagram.com/p/Dgy-7nIDdmE/ · 확인: 슬라이드 8장 모두 봄
- 한 줄 요약: 텍스처 3종을 "적용 전/후" 사진으로 비교.
- 슬라이드별 핵심:
  1) 표지 "TEXTURES To Steal For 2027"
  2) 적용 전(야외 식탁 사진)
  3) Vintage Risograph Print + Tissue Paper: 유기적·수공예 느낌
  4) 적용 전(인물 사진)
  5) Frosted Glass: 현대적 촉감. 뷰티·럭셔리 캠페인용
  6) 적용 전(인물 사진)
  7) Motion Blur: 시선을 이끌고 이야기를 만듦
  8) "comment 'TOUCH' and we will send you the link!"
- 본문에서 얻은 정보: 댓글 TOUCH를 남기면 링크를 준다. 외부 링크 없음.
- md와 다른 점:
  - 원본은 '적용 전' 비교 슬라이드 3장을 포함한 구조인데, md에는 이 구조가 없다.
  - 게시일: md 12-10, 페이지 약 12-12

---

# 트렌드 (trends)

<a id="ig-Dgogy9PEUzT"></a>

## Canva 2027 design trends — @nofol.mag (게시 2026-12-07, 페이지 표시 · 수정됨)
- 원본: https://www.instagram.com/p/Dgogy9PEUzT/ · 확인: 슬라이드 7장 모두 봄(영상 슬라이드)
- 한 줄 요약: Canva가 검색 데이터로 예측한 2027 디자인 트렌드 5가지를 한국어로 소개.
- 슬라이드별 핵심:
  1) 표지 "2027 디자인 트렌드 떴다 — 캔바가 선정한 5가지 키워드"(ASCII OVERLAY CREATOR 화면 등)
  2) ❶ Archive Era: 오래된 사진·편지·티켓을 모은 스크랩북 같은 디자인
  3) ❷ Codebreaking: 웹사이트 직접 만들기가 쉬워져 개성 있는 웹사이트가 늘어남
  4) ❸ Slow Burn: 결과보다 과정에 관심. 자수·레이스 같은 디자인
  5) ❹ Rebel by Design: 강한 색과 표현으로 개성 드러내기
  6) ❺ Wonderstruck: 일상 속 특별함을 동화처럼 신비롭게
  7) nofol 팔로우 안내
- 본문에서 얻은 정보:
  - 전체적으로 아날로그 감성이 흐른다.
  - 정크 저널(junk journal) 검색량이 249% 늘었다.
  - 출처는 Canva(📷Canva)로 표기돼 있다. 외부 링크는 없다.
- md와 다른 점: 게시일(md 12-06, 페이지 12-07). 내용 일치

<a id="ig-Dgs0DQXGytB"></a>

## 5 design trends for 2027 — @basedgrid (게시 2026-12-09)
- 원본: https://www.instagram.com/p/Dgs0DQXGytB/ · 확인: 슬라이드 7장 모두 봄
- 한 줄 요약: 2027 디자인 트렌드 5가지를 효과와 맞는 분야로 정리.
- 슬라이드별 핵심:
  1) 표지 "5 design trends for 2027"(열화상 손 이미지)
  2) 01 Heat map: 빛나는 색이 평범한 사진도 살림. 음악·스포츠·나이트라이프
  3) 02 Blurry gradient: 부드러운 색이 분위기를 만들고 글자 자리를 남김. 표지·앱·뷰티 브랜드
  4) 03 Textured glass: 세부를 가려 더 가까이 보게 함. 패션·스킨케어·인테리어
  5) 04 Ink marks: 거칠고 고르지 않은 획이 손맛을 줌. 진·스트리트웨어·공연 포스터
  6) 05 Motion smear: 흐린 사진이 움직이는 느낌. 앨범아트·영화·패션
  7) "All 5 styles" 요약
- 본문에서 얻은 정보: 저장 권유와 해시태그(#photoshop 등)뿐. 링크 없음.
- md와 다른 점: 없음


---

<a id="ig-DgVOe8RRzN_"></a>

## Movo.video — free motion templates — @aartstock (게시 2026-11-29) · 2026-12-14 추가 확인
- 원본: https://www.instagram.com/reel/DgVOe8RRzN_/ · 확인: 릴(영상). 캡션 전체를 읽고 장면 3컷을 봤다(템플릿 탐색 화면, 카드 묶음 미리보기).
- 한 줄 요약: 이미지를 끌어다 놓고 템플릿을 고른 뒤 슬라이더로 조절해 모션 그래픽을 무료로 내보내는 브라우저 도구 소개.
- 본문에서 얻은 정보: "100% free", 끌어다 놓기 → 디자인 조절 → 고화질 내보내기. 링크는 본문에 없음(댓글로 이름을 묻는 사람이 있음).
- 링크 확인표:

| 이름 | URL | 열림 | 실제로 본 내용 | 무료/유료 |
|---|---|---|---|---|
| Movo.video | https://movo.video | 열림 | "The Only 100% FREE Motion Editor". 4단계(미디어 넣기 → 템플릿 고르기 → 슬라이더 조절 → 아무 비율로 반복 영상 내보내기). 템플릿 200+개: Orbit 24, Globe 15, Stack 8, Paper 10, Frames 29, More 62. Figma 플러그인 있음. 조절 항목: 카메라(Zoom·Perspective), 모션(Glide·Linear·Refraction), 구성(Count·Corner·Shape·Radius·Hinge X/Y/Z) | 무료(가입 필요) |

- md와 다른 점: md의 템플릿 이름(Perspective/Ticker/Grid/Frames/Paper Carousel)은 지금 사이트 분류(Orbit·Globe·Stack·Paper·Frames·More)와 다르다. Perspective는 분류가 아니라 카메라 조절 항목이다. 템플릿 수 200+와 Figma 플러그인은 md에 없다.
