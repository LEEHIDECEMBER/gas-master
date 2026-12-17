// Firebase 웹 설정 (공개돼도 되는 값. 데이터 보호는 Firestore 보안 규칙이 담당)
// 데블스게임과 같은 Firebase 프로젝트(gods-exam)를 쓰고, 이 앱 데이터는 gasUsers/{uid} 경로에만 저장
window.GM_FIREBASE_CONFIG = {
  apiKey: "AIzaSyB8H_SepZjra0iXkxe9qYfQ7CmATAQbGvo",
  authDomain: "gods-exam.firebaseapp.com",
  projectId: "gods-exam",
  storageBucket: "gods-exam.firebasestorage.app",
  messagingSenderId: "523186028658",
  appId: "1:523186028658:web:6087f1795e3b59443782eb"
};
