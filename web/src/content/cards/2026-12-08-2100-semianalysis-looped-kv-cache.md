---
title: "세미애널리시스 \"루프 트랜스포머 두 갈래, 메모리 값이 갈린다\""
date: 2026-12-08T21:00:00+09:00
category: models
sources:
  - name: X (@SemiAnalysis_)
    url: https://x.com/SemiAnalysis_/status/2130154584865698083
    published: 2026-12-08T04:16:44+00:00
  - name: X (@SemiAnalysis_) — 2/3
    url: https://x.com/SemiAnalysis_/status/2130154586597962177
    published: 2026-12-08T04:16:44+00:00
  - name: X (@SemiAnalysis_) — 3/3
    url: https://x.com/SemiAnalysis_/status/2130154589378810144
    published: 2026-12-08T04:16:45+00:00
  - name: The Next Web — GLM-5.4 (배경)
    url: https://thenextweb.com/news/zai-glm-5-4-loop-transformer-coding-model
    published: 2026-11-23T12:00:00+00:00
  - name: AI타임스 — 잉클링 2 미니 (배경)
    url: https://www.aitimes.com/news/articleView.html?idxno=217656
    published: 2026-11-22T03:09:37+00:00
tweet:
  author: SemiAnalysis
  handle: SemiAnalysis_
  text: "Looped transformers are finally shipping!\nInstead of stacking more layers and adding parameters, the model runs the same block several times per token.\nThinking Machines and Zai have released Inkling 2 Mini and GLM-5.4, respectively. (1/3)🧵 https://t.co/EgY3IJRDST"
  url: https://x.com/SemiAnalysis_/status/2130154584865698083
---

같은 '루프 트랜스포머'라도 메모리 비용은 전혀 다르다고 반도체 분석사 세미애널리시스(SemiAnalysis)가 12월 8일 짚었어요. 11월 나란히 나온 싱킹머신즈 '잉클링 2 미니(Inkling 2 Mini)'와 지푸(Z.ai) 'GLM-5.4'를 견준 분석이에요.

**루프 트랜스포머가 뭐야?**

보통은 모델을 깊게 만들려면 층을 더 쌓고 매개변수도 늘려요. 루프 트랜스포머는 같은 층 묶음을 토큰마다 여러 번 다시 통과시켜, 가중치는 그대로 두고 깊이만 늘리는 방식이에요. 같은 문제집을 여러 번 다시 푸는 학생에 가까운 것.

**어디서 갈렸어?**

잉클링 2 미니는 24개 층 중 가운데 12개를 세 번 돌려 토큰마다 48층을 지나요. 세미애널리시스는 반복할 때마다 KV 캐시(앞 토큰 계산을 저장해 두는 메모리)를 따로 들고 있어서, 가중치는 작아도 캐시 값은 48층 모델만큼 치른다고 봤어요. GLM-5.4는 78개 층 중 28개를 두 번 돌려 106층 깊이를 내는데, 두 번째 통과 때는 첫 통과의 KV 캐시를 다시 쓰고 자기 몫으로는 최근 128토큰 창만 남겨요. 그래서 "깊이는 늘고 메모리는 거의 그대로"라는 게 세미애널리시스의 평가예요.

긴 대화나 에이전트 작업에선 KV 캐시가 GPU 메모리를 많이 잡아먹어 한 번에 받을 수 있는 사용자 수를 정하는데요. 같은 아이디어도 캐시 설계에 따라 서비스 비용이 달라진다는 얘기예요. 다만 세 줄짜리 스레드라 두 모델의 실제 서비스 비용이나 성능 차이를 잰 숫자는 없어요. GLM-5.4는 벤치마크 점수가 아직 공개되지 않았어요.
