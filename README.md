# 가스기능장 필기 연습

가스기능장 필기 공부용 설치형 웹 앱(PWA). 세 과목 이론 15시간 분량(중요도 5단계 × 3과목, 하루 1시간 할당량)과 620문제 실전 모의고사(80점 넘을 때마다 새 문제 20개 해금), 오답노트, 손글씨·타이핑 메모장.

- 주소: https://leehidecember.github.io/gas-master/
- 설치: 아이폰 Safari → 공유 → 홈 화면에 추가 / 안드로이드 크롬 → 앱 설치
- 저장: 로그인 없음. 이 기기 localStorage(`gm.` 접두어)에만 저장. 진도 탭의 백업 파일로 옮기기·보관
- 파일: `index.html`(앱 전체), `data.json`(이론·문제), `sw.js`(오프라인, 고칠 때마다 CACHE 숫자 올리기), `manifest.webmanifest`, 아이콘 3개
- 문제·이론 원본: `tools/src/*.js` → `node tools/build.js`로 `data.json` 생성

문제와 이론은 출제 범위를 바탕으로 새로 만든 학습 자료이며 실제 기출문제가 아닙니다. 법령 수치는 시험 전 Q-net 출제기준과 최신 KGS 코드로 확인하세요.
