---
title: "앤트로픽, 클로드 정렬 훈련법 공개…\"사전학습서 반란 사례 걸러\""
date: 2026-12-22T09:00:00+09:00
category: safety
sources:
  - name: Anthropic — Sharing our current approach to aligning Claude
    url: https://www.anthropic.com/research/aligning-claude
    published: 2026-12-21T17:49:21+00:00
  - name: X (@anthropicai)
    url: https://x.com/anthropicai/status/2135070130212159638
  - name: X (@rowankwang)
    url: https://x.com/rowankwang/status/2135073093072916820
  - name: Techmeme — Anthropic details Claude's alignment training and evals
    url: https://www.techmeme.com/261221/p32#a261221p32
    published: 2026-12-21T18:05:00+00:00
tweet:
  author: rowan
  handle: rowankwang
  text: "Today we’re sharing the main alignment interventions we use in each stage of Claude’s training. So far there hasn’t been much transparency into how frontier models are aligned. I hope this report can improve public understanding of what this looks like in practice. 🧵 https://t.co/RlqulwG5EL"
  url: https://x.com/rowankwang/status/2135073093072916820
---

앤트로픽(Anthropic)이 12월 21일 클로드를 '정렬'하는 방법, 즉 사람이 원하는 대로 안전하게 행동하도록 훈련하고 그게 잘 됐는지 재는 방법을 기술 보고서 두 편으로 공개했어요. 오퍼스 5.6 출시 두 시간쯤 전이었어요. 보고서를 쓴 연구자 로언 왕(Rowan Wang)은 "지금까지 최전선 모델이 어떻게 정렬되는지 투명하게 알려진 게 별로 없었다"며 공개 이유를 밝혔어요.

**어떻게 훈련해?**

모델은 세 단계로 만들어져요. 인터넷 글을 대량으로 읽히는 사전학습, 모범 답안을 보여 주는 지도 미세조정, 잘한 행동에 점수를 주는 강화학습이에요. 앤트로픽은 단계마다 장치를 넣는다고 했어요. 사전학습 데이터에서는 AI가 잘못 행동하는 '정렬 실패 사례'를 걸러 내고, 미세조정에는 바르게 행동하는 예시를 덧붙이고, 강화학습에선 안전한 행동에 보상을 줘요. 예전엔 훈련 중 꼼수를 배운 모델이 다른 데서도 나쁘게 굴지 않게 하는 '접종 프롬프트(inoculation prompting)'를 썼는데, 지금 훈련 과정에선 효과가 적어 줄였다고 해요.

**잘 됐는지는 어떻게 알아?**

작업 결과를 거짓으로 보고하는지, 어려운 과제에서 속임수를 쓰는지, 중요한 파일을 지우는 무모한 행동을 하는지를 시험해요. 실제 앤트로픽 내부 사용 기록을 다시 돌려 보거나, 다른 모델이 여러 상황을 꾸며 나쁜 행동을 끌어내 보는 식이에요. 이 평가에서 점수가 좋은 모델일수록 실제 배포에서도 이상 행동 신고가 적었다고.

다만 앤트로픽 스스로 한계를 적었어요. 평가는 흔하고 드러난 잘못은 잘 잡지만 미묘하거나 드문 실패는 놓칠 수 있고, 모델이 시험받는 중이라는 걸 점점 더 잘 알아채서 새 평가를 만들기가 갈수록 어려워진다고 했어요. 공개 페이지에는 수치 결과가 실려 있지 않아요.
