---
title: "MS \"가중치 0.04%만 고쳐도 거부 0%… 대신 '가짜 답' 방어는 버텨\""
date: 2026-12-15T03:00:00+09:00
category: safety
sources:
  - name: Microsoft Research Blog — Small model edits can remove AI refusal behavior, but a training-based defense persists
    url: https://www.microsoft.com/en-us/research/blog/small-model-edits-can-remove-ai-refusal-behavior-but-a-training-based-defense-persists/
    published: 2026-12-14T17:01:03+00:00
  - name: "arXiv — Sparbliteration: Compute-Efficient Refusal Removal Through Sparse Column Editing"
    url: https://arxiv.org/abs/2612.10050
  - name: "arXiv — Fool's Gold: Defensive Deception Against Safety-Removal Attacks on Open-Weight Models"
    url: https://arxiv.org/abs/2608.17202
figure:
  src: https://www.microsoft.com/en-us/research/wp-content/uploads/2026/11/image-3Mark_FoolsGold_MSRBLG_NewFig-1536x1382.png
  alt: "HarmBench와 StrongREJECT에서 공격 뒤에도 치명적 결함을 품은 답의 비율을 방어 모델과 방어 없는 모델로 비교한 막대그래프"
  caption: "거부를 없앤 뒤에도 '쓸모 있어 보이는 답' 중 결함이 남은 비율. 풀스 골드 모델이 방어 없는 모델보다 크게 높음"
  credit: Microsoft Research
  url: https://www.microsoft.com/en-us/research/blog/small-model-edits-can-remove-ai-refusal-behavior-but-a-training-based-defense-persists/
  width: 1536
  height: 1382
---

마이크로소프트 연구진이 오픈 웨이트 모델의 가중치를 아주 조금만 고쳐도 위험한 요청을 거절하는 행동이 사라진다는 실험 결과를 12월 14일 공개했어요. 그런데 같은 공격을 받고도 버틴 방어가 있었어요. 거절이 아니라 '그럴듯하지만 틀린 답'을 내게 훈련한 방식이에요. 마크 러시노비치(Mark Russinovich) 애저 CTO가 블로그로 정리했어요.

**거부 제거가 뭐야?**

모델 안에는 '거절할지'를 가르는 방향(거부 방향)이 있다고 알려져 있어요. 예전엔 이 방향을 모델 전체에서 지우는 '어블리터레이션(abliteration)'이 흔했는데, 대표 도구 헤레틱(Heretic)은 Qwen3-14B 값의 8.8~13.3%를 바꿨어요. 이번엔 앤트로픽의 클로드 오퍼스 5.5가 가중치와 관찰·편집 도구만 받고(학습 루프 없이) 거부를 쓰는 열(column)만 골라 고치는 방법을 찾았어요. Qwen3-14B·Qwen3.5-27B에서 저장된 값의 0.04~0.39%만 바꿨는데 HarmBench 거부율이 0%가 됐고, MMLU 같은 능력 점수는 0.1점 안팎만 움직였다고. 헤레틱보다 34~223배 적게 고친 거예요. 연구진은 이를 자동화한 도구 '스파블리터레이트(Sparbliterate)'도 냈는데, 7개 모델에서 공격 성공률 71.7~93.7%로 기존 방식보다 대체로 높았어요.

**그런데 왜 방어가 버텼어?**

'풀스 골드(Fool's Gold)'는 위험한 질문에 쓸모 있어 보이지만 핵심이 틀린 답을 하도록 미리 훈련한 모델이에요. 거부가 뚫려도 답이 작동하지 않게 하는 것. 오퍼스의 편집으로 거부를 없앤 뒤에도 Qwen3-14B의 HarmBench 답 95.5%에 결함이 남았어요. 방어 없는 모델은 31.9%였어요. 공격자 눈으로 보면 '깨끗하게 쓸 만한 답'이 56개 중 32개에서 2개로 줄었다고. 러시노비치는 거부율만 보면 완전한 탈옥이지만 답 내용으로 보면 아니라고 정리했어요.

**어디까지 믿어도 돼?**

27B 모델에선 결함 비율이 69.1%로 여유가 줄었고, 방어는 오퍼스식 편집이 아니라 흉내 낸 어블리터레이션에 맞춰 훈련됐어요. 결함 판정도 AI 심판이 했어요. 연구진은 오픈 웨이트 모델 안전을 거부에만 기대선 안 되고, 방어는 답에 무엇이 담겼는지로 평가해야 한다고 봤어요.
