---
title: "OpenAI 닷, 시키지 않은 부호 기록 630→633 깼다"
date: 2026-12-05T15:00:00+09:00
category: agents
sources:
  - name: echo.ls — My OpenAI Dot made a discovery without me asking
    url: https://echo.ls/dots-cwc/
    published: 2026-12-04
  - name: GeekNews
    url: https://news.hada.io/topic?id=38401
    published: 2026-12-05T03:32:41+00:00
  - name: Andries Brouwer — 상수 가중치 부호 표 (배경)
    url: https://aeb.win.tue.nl/codes/Andw.html#d12
  - name: OpenAI — Introducing dots (배경)
    url: https://openai.com/index/introducing-dots/
---

OpenAI의 상시 실행 에이전트 '닷(Dots)'이 사용자가 시키지도 않은 수학 기록을 깨 왔다는 경험담이 12월 4일 개인 블로그에 올라왔어요. 관심 있는 부호 이론 문제의 새 소식만 지켜봐 달라고 맡겨 뒀는데, 닷이 상수 가중치 부호 A(32,12,15)의 알려진 최고 기록 630개보다 3개 많은 633개짜리 부호를 찾아 보냈다는 것.

이 문제는 길이 32의 0·1 문자열 중 1이 정확히 15개인 것들을, 서로 최소 12자리 이상 다르게 최대 몇 개 고를 수 있느냐는 질문이에요. 통신 오류를 고치는 부호 설계와 닿아 있고, 안드리스 브라우어르(Andries Brouwer)의 표가 기록판 노릇을 해요. 닷은 이틀 전 드레이크 스테이플턴(Drake Stapleton)이 이메일로 공개한 630개짜리 부호에서 출발해 6개를 빼고 9개를 넣었고, 20만 28쌍을 모두 검사했다고 답했어요. GPU 없이 호스팅된 자바스크립트 실행 환경의 CPU로 탐색 12초, 확인 17초 남짓 걸렸다고 해요. 글쓴이는 부호를 직접 재구성해 633이 맞다는 걸 따로 확인했어요.

닷은 스스로 "633이 최적이라는 증명이 아니라, 표의 630을 넘는 검증된 하한"이라고 했어요. 글쓴이도 쉽게 딸 수 있는 열매에 가까워 보인다고 했고요. 다만 글쓴이가 놀란 건 결과보다 자율성인데요. 닷은 대화가 계속 이어지는 구조라 몇 달 전 지시가 이번 행동을 불렀는지는 알 수 없다고 덧붙였어요. 글쓴이는 이름을 밝히지 않았고, 이번 사례는 한 사람의 기록이에요.
