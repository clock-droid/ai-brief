---
title: "윈도 3.1 소스코드 1만 5천 파일, 옛 IBM 디스크로 유출"
date: 2026-12-29T21:00:00+09:00
category: tech
sources:
  - name: Notebookcheck — Windows 3.1 source code leaks on the Internet Archive via an old IBM OS/2 disc
    url: https://www.notebookcheck.net/Windows-3-1-source-code-leaks-on-the-Internet-Archive-via-an-old-IBM-OS-2-disc.1488345.0.html
    published: 2026-12-27
  - name: Techmeme — 헤드라인
    url: https://www.techmeme.com/261229/p2#a261229p2
    published: 2026-12-29T09:40:01+00:00
---

마이크로소프트의 1992년 운영체제 윈도 3.1 소스코드가 인터넷 아카이브에 올라왔어요. Notebookcheck에 따르면 12월 25일 'IBM OS/2 v2.x Windows 3.1 source code'라는 이름으로 올라온 자료이고, 개발자들이 열어 보니 1992년 3월 정식 출시판(빌드 103)의 소스 트리가 1만 5,071개 파일 거의 그대로 들어 있었다고 해요.

출처가 마이크로소프트가 아니라 IBM이라는 점이 특이해요. IBM은 초기에 마이크로소프트와 OS/2를 함께 만들었고, 나중엔 OS/2 2.x 안에서 윈도 3.x 프로그램을 돌리는 작업을 하면서 이 코드를 갖고 있었어요. 유출 자료는 1997년 7월 날짜가 찍힌 IBM CD를 통째로 뜬 것(647MB)이에요. 개발자들은 에뮬레이터에서 직접 빌드해 설치까지 해 봤고, 지뢰찾기·카드놀이 같은 기본 앱, 숨은 기능, 그리고 경쟁사 DOS인 DR-DOS에서 가짜 오류를 띄우던 'AARD 코드'도 확인했다고 해요.

다만 코드의 저작권은 여전히 마이크로소프트에 있어요. 그래서 윈도 프로그램을 다른 운영체제에서 돌리는 와인(Wine)·리액트OS 같은 프로젝트는 이 코드를 참고할 수 없고, 읽거나 개인적으로 만져 보는 용도에 그친다고 Notebookcheck는 짚었어요. 마이크로소프트는 MS-DOS 1.25·2.0·4.0 등 일부만 공식 공개했고, 이번 유출에 대한 입장은 아직 없어요.
