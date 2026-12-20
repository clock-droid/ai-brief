---
title: "Psyho \"아스트라 6.3, 메이즈벤치 보석 100개 3시간 40분에 완주\""
date: 2026-12-21T00:00:00+09:00
category: models
sources:
  - name: X (@FakePsyho)
    url: https://x.com/FakePsyho/status/2134624177046860127
    published: 2026-12-20T12:17:17+00:00
  - name: X (@FakePsyho) — 석 달 전 아스트라 6 실험 글
    url: https://x.com/FakePsyho/status/2098744188426719387
tweet:
  author: Psyho
  handle: FakePsyho
  text: "I decided to revisit MazeBench with astra 6.3 with full source code access .\n\nIt took 3h 40min and it got all 100 gems, finishing the whole game!\n\nOriginally, I tried this 3 months ago with astra 6. It required heavy prompting, where I had to describe the complete high-level… pic.twitter.com/ARZkouHwEy"
  url: https://x.com/FakePsyho/status/2134624177046860127
---

프로그래밍 대회 선수 Psyho(@FakePsyho)가 12월 20일, GPT-6.3 아스트라(Astra)에 "보석을 전부 모으라"는 한 줄만 주고 퍼즐 게임 벤치마크 메이즈벤치(MazeBench)를 3시간 40분 만에 끝까지 깼다고 X에 밝혔어요. 보석 100개를 모두 모았다고. 다만 게임 소스 코드를 통째로 준 조건이라 공식 메이즈벤치 성적과는 다른 실험이에요.

**석 달 전엔 어땠어?**

같은 사람이 석 달 전 아스트라 6로 같은 실험을 했을 때는 사정이 달랐어요. 방 하나하나를 푸는 최적화 탐색기를 만들고 방들을 이어 붙이라는 전체 접근법을 사람이 직접 설명해 줘야 했고, 단순 탐색기만으로는 44개, 방마다 맞춤 풀이를 짜게 한 뒤에도 며칠을 돌려 69개에서 멈췄어요. 그때 Psyho는 사람이 방향을 잡아 주는 '연구 감각'을 더하면 에이전트에서 얼마나 더 끌어낼 수 있는지 보는 실험이라고 설명했어요.

이번엔 그 방향 잡기를 모델이 스스로 했어요. Psyho에 따르면 아스트라 6.3은 처음부터 최적화된 탐색기를 쓰는 게 최선이라는 걸 알아차렸고, 그 탐색기를 만드는 데 10~15분이 걸렸어요. 아스트라 6에선 몇 시간 걸린 일이에요. 그 뒤엔 방을 하나씩 돌며 맞춤 풀이를 짜거나 그냥 추론만으로 방을 풀었다고.

**어디까지 믿어도 돼?**

조건이 공식 시험보다 훨씬 쉬워요. 소스 코드를 다 보니 화면을 읽을 필요가 없고, 공식 채점기에 접근할 수 있고, 지도 전체를 이미 알아요. 인터넷 접속은 막았어요. 그사이 메이즈벤치가 한 번 바뀌었지만 결론에는 영향이 없다고 Psyho는 덧붙였어요. 한 사람이 한 번 돌린 결과라 다른 사람이 같은 조건으로 재현했는지는 아직 확인되지 않았어요.
