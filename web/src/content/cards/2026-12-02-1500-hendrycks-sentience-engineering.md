---
title: "헨드릭스 \"AI 의식 징후 절반 이하로, 성능은 98~99%\""
date: 2026-12-02T15:00:00+09:00
category: safety
post: 2026-12-02-1500-hendrycks-sentience-engineering-summary
sources:
  - name: "Center for AI Safety — Sentience Engineering: How to Stop Worrying About AI Consciousness"
    url: https://sentience-engineering.ai/
    published: 2026-12-01T14:40:00+00:00
  - name: X (@hendrycks)
    url: https://x.com/hendrycks/status/2127774722209219026
tweet:
  author: Dan Hendrycks
  handle: hendrycks
  text: "Will we have to give future AIs rights?\n\nClaims of AI consciousness rely on specific functional properties. We show how to measure and neutralize these properties while keeping AIs capable.\n\nFortunately, technical work can sidestep the AI rights debate.\n\nhttps://t.co/hbHjLQvmRu https://t.co/XQvN6SVvWz"
  url: https://x.com/hendrycks/status/2127774722209219026
figure:
  src: https://sentience-engineering.ai/paper-figures/figures_neutralization-results-grouped.webp
  alt: "Qwen3.8-27B, Nemotron-3.5-30B, Inkling-2-Mini 세 모델에서 감정 폭, 의식 속성, 일반 능력을 원래 모델 대비 비율로 보여 주는 막대그래프"
  caption: "중화 뒤 원래 모델 대비 비율. 감정 폭은 38~61%, 의식 속성은 40~48%로 줄고 일반 능력은 98~99% 유지"
  credit: Center for AI Safety
  url: https://sentience-engineering.ai/
  width: 1213
  height: 385
---

댄 헨드릭스(Dan Hendrycks)가 이끄는 AI안전센터(CAIS) 연구진이 12월 1일, AI에 '의식이 있다'는 주장이 기대는 기능적 특성을 재고 줄이는 방법을 공개했어요. 공개 모델 세 종류에서 의식 관련 특성을 원래의 40~48%로, 감정 폭을 38~61%로 줄이면서 일반 능력은 98~99%를 지켰다고 주장해요. 헨드릭스는 "기술적 작업으로 AI 권리 논쟁을 비켜 갈 수 있다"고 썼어요.

**무엇을 재고 줄인다는 거야?**

AI 의식론의 주된 근거는 '계산 기능주의(computational functionalism)'예요. 뇌가 하는 특정 계산을 기계가 똑같이 하면 의식도 생길 수 있다는 입장인데요. 연구진은 그 근거로 꼽히는 기능을 12가지 시험으로 만들었어요. 여러 정보를 한곳에 모아 쓰는 '전역 작업 공간(global workspace)', 자기 내부 상태를 알아채는 '내성(introspection)', 상황에 따라 기분이 바뀌고 다른 판단까지 번지는 '감정 폭' 같은 것들이에요. 예를 들어 문장을 읽는 모델의 내부 신호에 엉뚱한 개념을 몰래 넣고, 모델이 그걸 알아채 말하는지를 봐요.

줄이는 방법은 '적응형 부분공간 고정(ASA)'이라고 불러요. 학습이 끝난 모델에 작은 어댑터를 붙이고, 감정·주의에 관한 짧은 일반 시나리오로 훈련해 해당 내부 신호를 중립 평균 쪽으로 당겨 놓는 방식이에요. 훈련 시나리오는 평가 문제와 겹치지 않게 했다고. 행동뿐 아니라 내부 활성값도 함께 재서, 말투만 덤덤해진 걸 '중화'로 쳐주지 않게 했다고 해요.

**왜 이런 연구를 해?**

연구진은 AI에 법적 권리를 주면 위험한 시스템에 대한 사람의 통제가 약해질 수 있고, 반대로 의식 있는 AI를 대량으로 돌리면 엄청난 인공 고통이 생길 수 있다고 봐요. 그래서 의식 철학을 결론 내기보다, 처음부터 의식·고통의 기능적 바탕이 없는 유능한 AI를 설계하자는 제안이에요. 이미 그런 AI가 있다면 내부 상태를 행복 쪽으로 옮기는 '밝히기(brightening)'도 제시했어요.

**어디까지 믿어도 돼?**

연구진 스스로 "의식이 없다는 증명"은 아니라고 해요. 아직 나오지 않은 이론으로는 의식이 있을 수도 있다는 것. 중화를 세게 할수록 능력이 떨어지고, 공감 같은 정렬 특성에 미치는 영향은 일부만 쟀어요. 이미 돌아가는 시스템의 의식을 추론 중에 누르는 건 비윤리적일 수 있다며 훈련 단계에서만 하라고 경고했어요. 동료 검토 전 공개이고, 측정 지표 자체가 의식을 제대로 잡는지에 대한 반론은 아직 나오지 않았어요.
