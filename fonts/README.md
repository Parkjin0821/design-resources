# fonts

폰트. 유료 원본과 무료 대체 폰트, 라이선스 상태

- [한글 무료 서체 43가족(피그마 기준)](KOREAN.md)

## Collections

- [2026-11-18 · Brand fonts Part 3](collections/2026-11-18-brand-fonts-part3.md) (@osheacreations, 5 items)
- [2026-12-01 · 자주 쓰는 폰트 4가지](collections/2026-12-01-frequent-fonts-kangjunh2e.md) (@kangjunh2e, 4 items)
- [2026-12-10 · Best Bold Fonts](collections/2026-12-10-bold-fonts-uxintace.md) (@uxintace, 5 items)
- [2026-11-20 · Premium Serif Fonts](collections/2026-11-20-premium-serif-oshea.md) (@osheacreations, 5 items)
- [2026-11-25 · Font Pairings Part 3](collections/2026-11-25-font-pairings-part3.md) (@uxintace, 10 items)
- [2026-11-27-premium-fonts-oshea](collections/2026-11-27-premium-fonts-oshea.md) — Premium Fonts — OSHEA (5)
- [2026-11-29-super-fonts-yash](collections/2026-11-29-super-fonts-yash.md) — Super Fonts — designeryash_ (6)
- [2026-12-03-cinematic-fonts-oshea](collections/2026-12-03-cinematic-fonts-oshea.md) — Cinematic Fonts — OSHEA (5)
- [2026-12-01-futuristic-fonts-orbix](collections/2026-12-01-futuristic-fonts-orbix.md) — Futuristic Fonts — Orbix Studio (5)
- [2026-12-01-logo-type-fonts-deb](collections/2026-12-01-logo-type-fonts-deb.md) — Logo Type Fonts — design.deb (5)
- [2026-12-11-font-pairings-raktim](collections/2026-12-11-font-pairings-raktim.md) — Font pairings — raktimcreates (10)

- [2026-11-18 · Craftwork — Ten sans faces](collections/2026-11-18-craftwork-sans.md) (@craftwork.design, 10 items)
- [2026-12-08 · Craftwork — 10 new fonts](collections/2026-12-08-craftwork-new-fonts.md) (@craftwork.design, 10 items)
- [2026-11-02 · Modern fonts for your design](collections/2026-11-02-modern-fonts-graphix-vicky.md) (@graphix_vicky, 11 items)
- [2026-11-13 · Cool bold fonts](collections/2026-11-13-cool-bold-fonts.md) (@raktimcreates, 5 items)
- [2026-11-01 · Logo type fonts (Part 06)](collections/2026-11-01-logo-type-fonts.md) (@design.deb, 5 items)
- [2026-11-22 · The best fonts (OSHEA)](collections/2026-11-22-best-fonts-oshea.md) (@osheacreations, 5 items)
- [2026-12-07 · Favourite fonts (Joshua Samuel)](collections/2026-12-07-favourite-fonts-joshua.md) (@joshuasamuelb, 9 items)
- [2026-11-03 · Modern fonts (OSHEA)](collections/2026-11-03-modern-fonts-oshea.md) (@osheacreations, 5 items)
- [2026-12-01 · Cinematic fonts (Adarsh)](collections/2026-12-01-cinematic-fonts-adarsh.md) (@adarshxdesign, 6 items)
- [2026-12-12 · Logo fonts Part 3 (Lumiere Sign)](collections/2026-12-12-logo-fonts-lumiere.md) (@lumieresign, 7 items)
- [2026-11-23 · Fonts that look like logos Part 10](collections/2026-11-23-logo-fonts-emma-part10.md) (@emmarstudio, 9 items)
- [2026-12-07 · New logo fonts (Yash)](collections/2026-12-07-logo-fonts-yash.md) (@designeryash_, 8 items)
- [2026-12-07 · 2027 font trends TOP 10](collections/2026-12-07-2027-font-trends-top10.md) (@nofol.mag, 10 items)
- [2026-11-20 · Condensed fonts (Lumiere Sign)](collections/2026-11-20-condensed-fonts-lumiere.md) (@lumieresign, 6 items)
- [2026-12-02 · Tall fonts (OSHEA)](collections/2026-12-02-tall-fonts-oshea.md) (@osheacreations, 5 items)
- [2026-11-02 · Logo fonts Part 2](collections/2026-11-02-logo-fonts-part2-lumiere.md) (@lumieresign, 5 items)
- [2026-12-05 · Christmas fonts](collections/2026-12-05-christmas-fonts.md) (@justdesigner.ai, 6 items)
- [2026-11-28 · Favorite fonts of November](collections/2026-11-28-favorite-fonts-november.md) (@osheacreations, 5 items)
- [2026-11-26 · Free fonts Part 25](collections/2026-11-26-free-fonts-part25.md) (@yel.creative, 5 items)
- [2026-12-04 · Poster design fonts](collections/2026-12-04-poster-design-fonts.md) (@illustrator.blog_artist, 5 items)


## Files

- `data.json` — 기계가 읽는 전체 인덱스. 제작 시 이 파일을 먼저 읽는다.
- `collections/*.md` — 컬렉션별 상세 설명.
- `TEMPLATE.md` — 새 컬렉션 양식.
- `USABLE.md` — 제작 후보인 무료 폰트. 폰트 선택 시 최우선으로 본다. 여기 없는 폰트는 후보에 넣지 않는다.
- `INDEX.md` — 전체 폰트 라이선스 검수 표. 후보 목록이 아니다.
- `specimen.html` — 무료 대체 폰트 미리보기.

## How to add a new collection

[수집 및 검증 절차](../INTAKE.md)를 적용한 뒤 아래 분야별 항목을 확인한다.


1. `collections/YYYY-MM-DD-<slug>.md` 생성
2. `data.json`에 같은 내용 추가
3. 이 README 목록에 링크 추가
4. 각 폰트마다 유료/무료를 확인해 `license_status` 기록 (paid / free_ofl / free_personal_only / free_claimed_unverified / unknown)
5. 유료면 비슷한 무료 대체 폰트(Google Fonts, SIL OFL 우선)를 `free_alternative`에 기록하고 specimen.html에 추가
6. 무료면 라이선스와 출처 URL 기록, `use_in_production: original`
7. `INDEX.md` 표 갱신, 무료로 확인된 것만 `USABLE.md`에 추가
8. 루트에서 `python check.py --update` 실행
