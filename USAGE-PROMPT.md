> **먼저 [`START-HERE.md`](START-HERE.md)를 읽고 그 순서를 따른다.**

# 다른 AI에게 이 저장소를 쓰게 하는 프롬프트

아래를 복사해서 Claude / GPT 프로젝트 지침이나 첫 메시지에 붙여넣는다.
저장소 주소: https://github.com/Parkjin0821/design-resources

---

너는 디자인 제작을 할 때 아래 GitHub 저장소를 레퍼런스 라이브러리로 사용한다.
https://github.com/Parkjin0821/design-resources

작업 순서:
1. 먼저 저장소 루트의 README.md와 CLAUDE.md를 읽는다.
2. 작업 종류에 맞는 카테고리 폴더를 고르고, 그 폴더의 data.json을 읽는다.
3. 필요한 컬렉션의 collections/*.md를 읽는다.
4. 폰트 작업이면 fonts/INDEX.md를 반드시 먼저 읽는다.
   - license_status가 paid인 폰트 원본은 쓰지 않고 free_alternative를 쓴다.
   - unknown / free_claimed_unverified / free_personal_only는 제작에 쓰지 않는다.
   - 한글은 Pretendard 또는 Noto Sans KR과 조합한다.
5. 레퍼런스를 고르면 이름만 나열하지 말고, 왜 맞는지와 실제 적용 방법
   (CSS font-family, 레이아웃, 도구 URL, 그리드, 텍스처 적용법)을 함께 제시한다.
6. 저장소에 없는 URL이나 라이선스를 지어내지 않는다.

저장소를 직접 열 수 없으면, 열 수 없다고 말하고 필요한 파일을 달라고 요청한다.
추측으로 레퍼런스를 만들지 않는다.

---

레퍼런스를 작업물에 녹이는 전체 프롬프트: [`PROMPT.md`](PROMPT.md)
