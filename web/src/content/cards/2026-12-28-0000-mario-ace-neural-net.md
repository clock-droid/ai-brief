---
title: "40년 된 슈퍼 마리오, 버그로 신경망 심어 스스로 플레이"
date: 2026-12-28T00:00:00+09:00
category: agents
sources:
  - name: X (@will_echols)
    url: https://x.com/will_echols/status/2137054072922345874
    published: 2026-12-27T05:12:50+00:00
  - name: AUTOMATON — 『スーパーマリオブラザーズ』、AIによって「1分でいきなりエンディング」バグが発見される
    url: https://automaton-media.com/articles/newsjp/20261225-487147/
    published: 2026-12-25T00:00:00+09:00
tweet:
  author: Will Echols
  handle: will_echols
  text: "Super Mario Bros can play itself using a neural network inserted with an arbitrary code execution bug. Inspired by @MikolaLysenko ’s speedrun, and made with Gemini 4 Neon. https://t.co/xqjFFjetYv pic.twitter.com/q9l19yXmQ5"
  url: https://x.com/will_echols/status/2137054072922345874
---

1985년 게임 '슈퍼 마리오브라더스(Super Mario Bros.)'에 버그로 신경망을 밀어 넣어 게임이 스스로 플레이하게 만든 영상이 나왔어요. 윌 에콜스(Will Echols)는 12월 27일, 임의 코드 실행(ACE) 버그로 신경망을 심었고 구글 제미나이 4 네온(Gemini 4 Neon)으로 만들었다고 밝혔어요.

임의 코드 실행은 게임의 허점을 이용해 원래 없던 명령을 게임기가 실행하게 만드는 기법이에요. 이번 시연의 출발점은 며칠 전 프로그래머 미콜라 리센코(Mikola Lysenko)의 발견인데요. 그는 12월 20일 AI 모델 클로드(Claude)로 만든 NES 에뮬레이터 'ratnes'를 공개했고, CPU를 한 사이클씩 진행시켜 입력 조합을 찾는 방식으로 ACE 경로를 찾았어요. 12월 24일 올린 도구 보조 스피드런(TAS) 영상에선 여러 적을 한꺼번에 쓰러뜨리면 화면이 깨지며 스테이지가 바뀌는데, 1-2 스테이지에서 바로 엔딩 메시지를 띄울 수도 있었어요. 예전엔 사람 최고 기록(4분 54초 299)이 이론상 한계에 2프레임 차이로 다가가 있었는데, 그 한계가 크게 줄어든 셈이에요.

예전에도 이 게임에서 ACE는 가능했지만 한 번 깬 뒤에야 하거나 별도 소프트웨어로 메모리를 고쳐야 해서 실용성이 없었어요. AI로 만든 도구가 40년 만에 실용적인 길을 찾고, 다른 사람이 또 AI로 그 위에 새 프로그램을 얹은 것. 다만 에콜스의 시연은 영상과 트윗뿐이라 어떤 신경망을 어떻게 심었는지는 공개되지 않았고, 스피드런 공동체에선 이런 기록을 따로 분류해야 한다는 의견이 나와요.
