---
title: "구글, 풀이 예시 없이 추론 학습…'커밋먼트' 손잡이 하나로"
date: 2026-12-05T03:00:00+09:00
category: models
sources:
  - name: Google Research
    url: https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales/
    published: 2026-12-04T16:05:12+00:00
  - name: arXiv — 논문
    url: https://arxiv.org/abs/2604.25907
figure:
  src: https://storage.googleapis.com/gweb-research2023-media/images/CommitmentTuning4_Robustness.width-1250.png
  alt: "FinQA 정확도 막대그래프. 정답의 20%를 틀리게 섞었을 때 q=1은 정확도가 12~29% 떨어지고 q=0.75는 최대 3% 떨어짐"
  caption: "정답 20%가 틀린 데이터로 학습했을 때(Qwen 3 0.6B). q=1(SFT 쪽)은 크게 떨어지고 q=0.75는 거의 그대로"
  credit: Google Research
  url: https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales/
  width: 1250
  height: 634
---

구글 연구진이 사람이 쓴 풀이 과정 없이 '문제와 정답'만으로 추론 모델을 학습시키는 방법을 12월 4일 블로그로 공개했어요. 핵심은 지금 두 단계로 나눠 하는 학습을 손잡이 하나(커밋먼트, q)로 이어 붙인 것인데요. 이 손잡이를 잘 맞추면 예시 없이도 학습이 시작되고, 틀린 정답이 섞여도 덜 흔들린다고 해요.

**지금은 어떻게 가르치는데?**

추론 모델은 보통 먼저 사람이 써 둔 풀이 과정을 따라 쓰게 하고(지도 미세조정, SFT), 그다음 정답을 맞히면 보상을 주는 강화학습(RLVR)을 해요. 강화학습만 하면 처음엔 정답을 거의 못 맞혀 보상을 받을 일이 없으니 학습이 시작조차 안 되는 '콜드 스타트' 문제가 있었던 것. 그래서 풀이 예시가 꼭 필요했는데, 로봇·화면 조작 에이전트·화학처럼 풀이가 말로 적히지 않는 분야에선 이런 예시를 만들기가 어려웠어요.

**이번엔 뭐가 달라졌어?**

연구진은 두 단계가 사실 같은 방향의 학습이고, 모델이 '아직 못 푸는 문제'에 얼마나 큰 무게를 주느냐만 다르다고 봤어요. q가 0이면 강화학습, 1이면 SFT에 가까워져요. q가 높으면 콜드 스타트를 빨리 벗어나지만 틀린 정답까지 외워 버리고, 낮으면 그 반대라고. 이걸 바탕으로 만든 한 단계짜리 방법(GARL)은 풀이 예시 없이 학습을 시작했어요. 같은 조건에서 일반 강화학습(GRPO)은 세 모델·세 벤치마크 모두에서 0점이었는데, GARL은 모델마다 정해진 문턱(Qwen 3 0.6B는 q 0.75, 8B는 0.85) 위에서 학습이 터졌어요. 정답 20%를 일부러 틀리게 섞은 실험에선 q=1일 때 한 번에 맞히는 비율이 21.9%에서 15.6%로 29% 떨어졌지만, q=0.75에선 최대 3%만 떨어졌어요.

**어디까지 믿어도 돼?**

실험은 텍스트 질의응답(FinQA·HotPotQA·MuSiQue)과 작은 모델 세 개에서만 했어요. 로봇·에이전트·과학은 앞으로의 목표일 뿐 아직 보여 준 결과는 아니에요. 문턱 q도 모델마다 달라 검증 데이터로 따로 찾아야 하고, 노이즈 실험은 벤치마크 하나·노이즈 한 수준에서만 했어요.
