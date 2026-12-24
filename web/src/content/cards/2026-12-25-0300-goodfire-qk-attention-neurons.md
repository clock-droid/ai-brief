---
title: "굿파이어, 어텐션에 '뉴런' 달아 읽었다…점수 하락 0.4~6.2%p"
date: 2026-12-25T03:00:00+09:00
category: safety
post: 2026-12-25-0300-goodfire-attention-neurons-summary
sources:
  - name: Goodfire — Neuron-Based Attention Might Just Work
    url: https://www.goodfire.com/research/neuron-based-attention-might-just-work
    published: 2026-12-23T22:27:48+00:00
  - name: X (@GoodfireAI)
    url: https://x.com/GoodfireAI/status/2135864981027729411
  - name: 허깅페이스 — Goodfire/Inkling-2-Mini-QK-Neurons
    url: https://huggingface.co/Goodfire/Inkling-2-Mini-QK-Neurons
  - name: X (@tszzl)
    url: https://x.com/tszzl/status/2135961705620578778
  - name: Goodfire — Neurons as an Interpretable Basis (11월 기술 보고서)
    url: https://www.goodfire.com/research/neurons-as-an-interpretable-basis
tweet:
  author: Goodfire
  handle: GoodfireAI
  text: "In Neurons as an Interpretable Basis, we found MLP neurons are surprisingly legible. What if we gave attention neurons of its own?\n\nWe added sparse QK attention neurons to Inkling-2 Mini. This small change made attention much easier to interpret, with only modest capability loss. https://t.co/LrFlAFfQYU"
  url: https://x.com/GoodfireAI/status/2135864981027729411
---

해석 가능성 스타트업 굿파이어(Goodfire)가 12월 23일, 언어 모델의 어텐션(attention)에도 읽을 수 있는 '뉴런'을 달 수 있다는 중간 연구 결과를 냈어요. 260억 파라미터 모델에 붙였더니 벤치마크 8개에서 원래 모델보다 0.4~6.2%p 낮은 점수에 그쳤다고. OpenAI 연구자 룬(roon)이 "아주 큰 소식"이라고 소개하며 퍼졌어요.

**어텐션 뉴런이 뭐야?**

어텐션은 모델이 문장 속 어느 단어를 참고할지 정하는 장치예요. 굿파이어는 11월 보고서에서 MLP(모델 안 계산층)의 뉴런은 생각보다 하나하나 뜻이 읽힌다고 했는데요. 어텐션에는 그런 작은 단위가 없어서 "어디를 볼지" 결정을 쪼개 읽기 어려웠던 것. 이번엔 질문(query)·열쇠(key)를 만드는 자리 앞에 머리마다 뉴런 256개씩을 끼워, 어텐션 점수가 '질문 뉴런과 열쇠 뉴런 짝'의 합이 되게 바꿨어요.

**실제로 읽혀?**

닫는 괄호가 여는 괄호를 찾는 일은 뉴런 짝 하나가 54%를 맡았고, 'then'은 'if'를, 대명사는 앞에 나온 사람을, '5'는 '4'를 찾는 짝이 보였다고 해요. 토큰마다 256개 중 질문 뉴런 약 12개, 열쇠 뉴런 약 15개만 켜졌어요. 대상은 씽킹머신즈(Thinking Machines)의 인클링-2 미니(Inkling-2 Mini)이고, 나머지 가중치는 얼린 채 새 부분만 24억 토큰으로 학습했어요. 추가 파라미터는 모델의 1% 미만, 생성 속도는 3~7% 느려졌다고.

**어디까지 믿어도 돼?**

아직 원래 모델과 같지는 않아요. 격차는 GPQA 다이아몬드(78.8→70.2%)와 MMLU-프로에서 가장 컸고, 굿파이어는 추론이 길어져 토큰이 모자란 탓이 많다고 봤어요. 연구진은 근거가 "중간 정도지만 유망하다"며, 격차가 근본적인 건 아니라는 건 아직 추측이라고 했어요.
