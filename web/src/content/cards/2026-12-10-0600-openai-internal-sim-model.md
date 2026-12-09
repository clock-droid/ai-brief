---
title: "OpenAI 내부 모델, 처음 본 설계 과제 0.26→0.52…아스트라 2배"
date: 2026-12-10T06:00:00+09:00
category: models
sources:
  - name: OpenAI — How Mazda and OpenAI are rethinking automotive design with Astra
    url: https://openai.com/index/mazda-openai-automotive-design-astra
    published: 2026-12-09T16:00:00+00:00
  - name: The Decoder — OpenAI says its internal model's compute-driven jump unlocks "exciting frontier capabilities"
    url: https://the-decoder.com/openai-says-its-internal-models-compute-driven-jump-unlocks-exciting-frontier-capabilities/
    published: 2026-12-09
---

OpenAI가 마쓰다(Mazda)와의 자동차 설계 연구 글 끝에 다음 세대 모델을 살짝 보여 줬어요. 시뮬레이션으로 설계를 다듬는 과제를 따로 학습시킨 내부 모델이, 학습 때 본 적 없는 설계 과제에서 추론 시간을 늘리자 평균 점수가 0.26에서 0.52로 두 배가 됐다는 것. 같은 과제에서 지금 최상위 공개 모델인 GPT-6 아스트라(Astra)는 0.21~0.25에 머물렀다고.

OpenAI는 유체역학·구조역학·로봇 분야의 '시뮬레이션 최적화' 과제를 만들어 내부 모델의 학습 과제로 넣었어요. 시험 문제는 자동차 공기 저항 줄이기, 여러 하중을 견디는 자전거 프레임 설계, 물건을 다루는 로봇 손 만들기 같은 처음 보는 과제였고, 시뮬레이션 프로그램이 설계가 목표를 얼마나 채웠는지 점수를 매겼어요. OpenAI는 이를 "다음 세대 모델의 흥미로운 최전선 능력을 여는 것"으로 본다고 했어요.

다만 과제 수와 과제별 점수는 공개되지 않았고 평균만 나왔어요. 디코더(The Decoder)는 아스트라가 비슷한 과제로 학습됐는지 OpenAI가 밝히지 않아, 앞선 점수가 특화 학습 덕인지 더 많은 연산 덕인지는 가리기 어렵다고 짚었어요.
