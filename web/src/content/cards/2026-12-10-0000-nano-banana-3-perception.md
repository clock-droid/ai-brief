---
title: "나노 바나나 3, 그림 그리던 모델이 분할·깊이까지 읽는다"
date: 2026-12-10T00:00:00+09:00
category: models
sources:
  - name: X (@_philschmid)
    url: https://x.com/_philschmid/status/2130656225666961556
    published: 2026-12-09T13:30:04+00:00
  - name: arXiv — Image Generators are Generalist Vision Learners (Vision Banana)
    url: https://arxiv.org/abs/2604.20329
    published: 2026-04-22T00:00:00+00:00
  - name: Google — Nano Banana 3
    url: https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/
tweet:
  author: Philipp Schmid
  handle: _philschmid
  text: "Nano Banana 3 can do promptable visual perception. It handles image generation, 2D segmentation, depth, and 3D surface normals as pixel-aligned PNGs.\n\nIt beats the other top zero-shot models on 6 segmentation benchmarks. https://t.co/Hc19Q7Xm1S"
  url: https://x.com/_philschmid/status/2130656225666961556
---

구글이 8일 낸 이미지 모델 '나노 바나나 3(Nano Banana 3)'가 그림을 그리는 것뿐 아니라 사진을 '읽는' 일도 한다고, 구글 딥마인드의 필립 슈미트(Philipp Schmid)가 9일 밝혔어요. 지시문을 주면 물체별로 영역을 나누는 2D 분할, 물체까지의 거리를 나타내는 깊이, 표면이 어느 방향을 향하는지 보여 주는 3D 표면 법선을 원본 사진과 픽셀 단위로 맞춘 이미지로 내놓는다는 거예요. 분할 벤치마크 6개에서 다른 상위 '제로샷' 모델(따로 학습하지 않고 바로 쓰는 모델)을 앞섰다고 했어요.

**그림 모델이 왜 '보는' 일을 해?**

예전엔 분할은 SAM, 깊이는 뎁스 애니싱(Depth Anything)처럼 일마다 전용 모델을 썼어요. 구글 연구진은 4월 논문에서 이걸 뒤집는 실험을 냈는데요. 전 세대 나노 바나나 프로에 시각 과제 자료를 조금만 섞어 다듬은 '비전 바나나(Vision Banana)'가 분할에선 SAM 3, 깊이 추정에선 뎁스 애니싱 계열과 맞먹거나 앞섰다고 해요. 답을 숫자가 아니라 색칠한 이미지로 그리게 하면, 이미지 생성 학습이 곧 범용 시각 학습이 된다는 주장이었던 것. 글 생성 학습이 언어 이해로 이어진 것과 같은 그림이라고 연구진은 봤어요.

이번 발언대로라면 그 연구 방식이 실제 제품 모델에 들어간 셈이에요. 다만 벤치마크 6개가 무엇인지, 어떤 모델과 견줬는지는 트윗에 없고 회사 쪽 측정이에요.
