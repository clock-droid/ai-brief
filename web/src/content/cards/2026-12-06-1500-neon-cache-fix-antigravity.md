---
title: "구글, 네온 캐시 고쳐 비용 61%↓…\"API는 그대로\""
date: 2026-12-06T15:00:00+09:00
category: models
post: 2026-11-29-1914-gemini-4-neon-ten-days
sources:
  - name: X (@SemiAnalysis_)
    url: https://x.com/SemiAnalysis_/status/2129380384475349205
    published: 2026-12-06T01:00:20+00:00
  - name: X (@SemiAnalysis_) — 스레드 3/4
    url: https://x.com/SemiAnalysis_/status/2129380386383818876
    published: 2026-12-06T01:00:20+00:00
  - name: X (@SemiAnalysis_) — 스레드 4/4
    url: https://x.com/SemiAnalysis_/status/2129380387847557477
    published: 2026-12-06T01:00:21+00:00
tweet:
  author: SemiAnalysis
  handle: SemiAnalysis_
  text: "Google fixed Gemini 4 Neon's caching in Antigravity.\n\nIn launch week, cache misses were about 80% of what Neon cost to run. Now they're about 40%. (1/4)🧵 https://t.co/OxZJyFbmk8"
  url: https://x.com/SemiAnalysis_/status/2129380384475349205
---

구글이 코딩 도구 안티그래비티(Antigravity)에서 제미나이 4 네온(Gemini 4 Neon)의 캐시 문제를 고쳐, 입력 10억 토큰당 운영비가 1,129달러에서 445달러로 약 61% 줄었다고 반도체·AI 분석사 세미애널리시스(SemiAnalysis)가 6일 분석했어요. 캐시는 이미 읽은 입력을 저장해 두고 다시 계산하지 않는 장치로, 캐시에 없는 입력(캐시 미스)은 처음부터 계산해야 해 비싸요.

세미애널리시스에 따르면 출시 주간엔 캐시 미스가 네온 운영비의 약 80%였지만 지금은 약 40%예요. 구글은 11월 20일과 25일 두 번에 걸쳐 적중률을 약 8.5%포인트 올렸다고 밝혔고, 도구 개선까지 더하면 구독자가 같은 할당량으로 네온 작업을 75% 가까이 더 할 수 있다고 해요. 적중률이 약 70%에서 94%로 오른 덕인데요. 캐시가 완벽해져도 아낄 수 있는 건 171달러뿐이라 "이득은 대부분 이미 챙겼다"는 것.

다만 고친 건 안티그래비티 쪽이지 API가 아니라고 짚었어요. API로 네온을 부르는 자사 GDPx 시험의 적중률은 11월 20~21일 89%, 24~27일 86~89%로 그대로였다고. 비용 수치는 세미애널리시스의 분석이고, 구글은 API 쪽 개선 계획을 밝히지 않았어요.
