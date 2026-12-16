---
title: "세미애널리시스 \"구글 TPU7x, vLLM에서 사흘 만에 에이전트 추론 3.3배\""
date: 2026-12-17T03:00:00+09:00
category: infra
sources:
  - name: X (@SemiAnalysis_)
    url: https://x.com/SemiAnalysis_/status/2132985930550010163
    published: 2026-12-15T23:47:29+00:00
  - name: X (@SemiAnalysis_) — 3/6
    url: https://x.com/SemiAnalysis_/status/2132985932693274703
  - name: X (@SemiAnalysis_) — 4/6
    url: https://x.com/SemiAnalysis_/status/2132985933595111842
tweet:
  author: SemiAnalysis
  handle: SemiAnalysis_
  text: "ALERT 🚨: In just 3 days, Google’s TPU7x on vLLM improved by up to 3.3x on agentic inferencing for Qwen3.8-Flash-Next FP8, going from 41,948 to 137,338 tok/s per chip on agentic workloads! We explain how below👇️ (1/6)🧵 https://t.co/0nGA0bNiMw"
  url: https://x.com/SemiAnalysis_/status/2132985930550010163
---

반도체 분석사 세미애널리시스(SemiAnalysis)가 12월 16일, 구글의 AI 칩 TPU7x가 오픈소스 추론 엔진 vLLM에서 사흘 만에 에이전트 작업 처리량이 최대 3.3배 늘었다고 밝혔어요. 알리바바의 Qwen3.8-Flash-Next 모델(FP8)을 돌렸을 때 칩 하나가 1초에 내놓는 토큰이 4만 1,948개에서 13만 7,338개가 됐다고.

에이전트 작업을 따로 잰 이유도 설명했어요. 에이전트는 여러 번 주고받는 대화, 긴 문맥, 앞부분이 반복되는 입력, 하위 에이전트가 한꺼번에 몰리는 요청을 만들어 내는데요. 이게 모델이 기억해 둔 중간 계산(KV 캐시) 관리와 네트워크, 칩 시스템 전체를 한계까지 몰아붙인다는 것. 개선 폭은 처리량을 최대로 끌어올린 쪽에서 가장 컸고(3.30배, 조금 덜한 지점에선 2.56배), 사용자 한 명의 응답 속도를 우선하는 쪽에서는 차이가 거의 사라졌어요.

세미애널리시스는 이를 구글 바깥에서 TPU를 쓰는 생태계가 크게 커지는 신호로 봤어요. 다만 소프트웨어 최적화 전후를 견준 숫자이고, 엔비디아 GPU와의 비교는 이 글에 들어 있지 않아요.
