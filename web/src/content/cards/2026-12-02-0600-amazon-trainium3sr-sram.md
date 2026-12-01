---
title: "아마존 '트레이니엄3SR', SRAM 칩 붙여 초당 2,200토큰"
date: 2026-12-02T06:00:00+09:00
category: infra
sources:
  - name: Amazon — Amazon unveils Trainium3SR, a faster AI inference chip
    url: https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip
    published: 2026-12-01T17:00:00+00:00
  - name: Techmeme — Amazon unveils Trainium3SR (Axios)
    url: https://www.techmeme.com/261201/p38#a261201p38
    published: 2026-12-01T18:06:24+00:00
  - name: Techmeme — AWS says it has the "world's largest fleet of Nvidia GPUs" (DatacenterDynamics)
    url: https://www.techmeme.com/261201/p43#a261201p43
    published: 2026-12-01T19:35:03+00:00
---

아마존이 자체 AI 칩 트레이니엄3(Trainium3)에 SRAM 기반 칩을 짝지은 추론 시스템 '트레이니엄3SR'을 12월 1일 공개했어요. 같은 날 낸 에르고(Ergo) 모델이 이 조합에서 초당 최대 2,200개 토큰을 내는데, 트레이니엄3만 쓸 때(초당 400개 남짓)보다 5배 가까이 빠르다고 해요.

비결은 일을 나눈 거예요. AI가 답할 때는 질문 전체를 읽는 '프리필(prefill)'과 답을 한 토큰씩 만드는 '디코드(decode)'를 거치는데요. 디코드는 토큰 하나마다 모델 가중치를 메모리에서 다시 읽어야 해서, 계산보다 데이터 옮기는 속도가 병목이에요. 그래서 계산이 많은 프리필은 트레이니엄3이, 디코드는 칩 안에 붙은 빠른 메모리(SRAM)를 쓰는 새 칩이 맡는 것.

아마존은 내년 나올 트레이니엄4가 처음 목표(트레이니엄3 대비 연산 6배)를 넘어 10배로 가고 있다고도 했어요. 그렇다고 엔비디아 칩을 덜 사는 건 아니에요. AWS는 이미 "세계 최대 엔비디아 GPU 군단"을 갖고 있고 2028년 말까지 200만 개를 더 들인다고 밝혔어요. 다만 트레이니엄3SR은 아직 제한된 미리보기 단계고, 속도 수치는 아마존 자체 측정이에요.
