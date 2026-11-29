---
title: "텐센트 DFly2 공개, 긴 문맥 처리량 최대 81% ↑"
date: 2026-11-29T17:13:00+09:00
category: models
post: 2026-11-29-1713-dfly2-speculative-decoding-explainer
sources:
  - name: "arXiv — DFly2: Turbocharging Long-Context Speculative Decoding by Sharing the Target's Sparsity"
    url: https://arxiv.org/abs/2611.34776
    published: 2026-11-25T00:00:00+00:00
  - name: "GitHub — Tencent/AngelSpec"
    url: https://github.com/Tencent/AngelSpec
  - name: "AI타임스 — 텐센트, AI 추론 가속 기술 'DFly2' 오픈소스로 공개"
    url: https://www.aitimes.com/news/articleView.html?idxno=217904
    published: 2026-11-29T06:35:00+00:00
  - name: "arXiv — Fast Inference from Transformers via Speculative Decoding (배경)"
    url: https://arxiv.org/abs/2211.17192
    published: 2022-11-30T00:00:00+00:00
figure:
  src: https://cdn.aitimes.com/news/photo/202611/217904_222306_1648.png
  alt: "긴 문맥·에이전트 벤치마크 8개에서 DFly2(빨간 막대)와 DFlash·DSpark의 평균 통과 토큰 수와 속도 향상 배수를 비교한 막대그래프"
  caption: "긴 문맥·에이전트 작업에서 한 번에 통과한 토큰 수(위)와 속도 향상(아래). 빨간 막대가 DFly2"
  credit: 텐센트 (arXiv 2611.34776)
  url: https://www.aitimes.com/news/articleView.html?idxno=217904
  width: 583
  height: 240
---

텐센트(Tencent)가 대형 언어 모델의 답 생성을 빠르게 하는 기술 DFly2를 11월 25일 논문과 함께 오픈소스로 공개했어요. 딥시크-V4.1-플래시를 6만 4천 토큰 길이 문맥으로 돌릴 때, 사용자 한 명이 체감하는 속도는 같게 두고 서버 전체 처리량이 기존 기술보다 62~81% 늘었다고 해요.

DFly2는 '투기적 디코딩(speculative decoding)' 방식이에요. 작은 보조 모델이 다음 단어 여러 개를 먼저 짐작해 두면, 큰 모델이 한 번에 맞는지 검사해 맞은 만큼 건너뛰는 방식인데요. 예전 방식은 보조 모델이 읽은 문맥을 따로 메모리에 쌓아 두어야 했어요. 문맥이 길수록 GPU 메모리를 잡아먹었던 것. DFly2는 이 메모리를 없애고, 큰 모델이 이미 만들어 둔 기억과 "문맥 중 어디를 볼지" 고른 결과를 그대로 빌려 써요. 딥시크-V4처럼 긴 문맥에서 일부 위치만 골라 보는 희소 어텐션(sparse attention) 모델이라 가능한 일이에요. 보조 모델 메모리를 없애자 3만 2천 토큰 문맥에서 같은 GPU로 받을 수 있는 요청이 1.73배가 됐다고.

같은 방식으로 학습한 경쟁 기술 DSpark와 견주면, 한 번에 통과한 토큰 수가 일반 작업에서 4~10%, 긴 문맥·에이전트 작업에서 10~32% 많았어요. 다만 모두 텐센트 자체 측정(엔비디아 H20 GPU)이고, 문맥 전체를 보는 일반 어텐션 모델에는 그대로 쓸 수 없어요.
