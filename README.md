# 가스기능장 필기 연습

가스기능장 필기 공부용 웹 앱. 세 과목 이론 15시간 분량(중요도 5단계 × 3과목, 하루 1시간 할당량)과 620문제 실전 모의고사(80점 넘을 때마다 새 문제 20개 해금), 오답노트, 손글씨·타이핑 메모장.

- 주소: https://leehidecember.github.io/gas-master/
- 파일: `index.html`(앱 전체), `data.json`(이론·문제), `config.js`(Firebase 웹 설정), `manifest.webmanifest`, 아이콘 3개, `firestore.rules`(Firebase 콘솔에 붙여 넣는 전체 규칙)
- 로그인: Google(Firebase 프로젝트 `gods-exam` 공용). 데이터 `gasUsers/{uid}` = {p: 진도 JSON 문자열, upd}, 메모 `gasUsers/{uid}/memos/{할당량}` = {pages: JSON 문자열, upd}
- 로그인 없이 쓰면 이 브라우저(localStorage `gm.` 접두어)에만 저장
- 문제·이론 원본은 Claude 작업 폴더의 `src/*.js` → `build.js`로 `data.json` 생성

문제와 이론은 출제 범위를 바탕으로 새로 만든 학습 자료이며 실제 기출문제가 아닙니다. 법령 수치는 시험 전 Q-net 출제기준과 최신 KGS 코드로 확인하세요.
