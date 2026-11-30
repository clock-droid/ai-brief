---
title: "'잊은 척'하는 AI…지운 정보 73~84% 다시 새어"
date: 2026-12-01T03:00:00+09:00
category: safety
sources:
  - name: Microsoft Research Blog — Forgotten, or just hidden? Stress testing how AI models unlearn
    url: https://www.microsoft.com/en-us/research/blog/forgotten-or-just-hidden-stress-testing-how-ai-models-unlearn/
    published: 2026-11-30T17:00:54+00:00
  - name: Microsoft Research — Can LLMs Truly Forget? Revealing Unlearning Gaps Through Adversarial Evaluation (논문)
    url: https://www.microsoft.com/en-us/research/publication/can-llms-truly-forget-revealing-unlearning-gaps-through-adversarial-evaluation/
figure:
  src: https://www.microsoft.com/en-us/research/wp-content/uploads/2026/11/Figure-3-Forget-Quality-vs-attack-success-rate-1536x639.png
  alt: "왼쪽은 깨끗한 질문에서 네 방법의 망각 점수(0.765~0.999), 오른쪽은 공격 질문에서 정보가 새어 나온 비율(72.8~84.3%)을 보여 주는 막대그래프. 점선은 아무것도 지우지 않은 모델의 87.5%"
  caption: "평범한 질문엔 잘 잊은 것처럼 보이지만(왼쪽), 공격 질문엔 지우지 않은 모델(87.5%)과 비슷하게 새어 나옴(오른쪽)"
  credit: Microsoft Research
  url: https://www.microsoft.com/en-us/research/blog/forgotten-or-just-hidden-stress-testing-how-ai-models-unlearn/
  width: 1600
  height: 666
---

AI 모델에게 특정 정보를 "잊게" 하는 기법들이 시험 점수만큼 잘 잊지는 못한다는 연구가 나왔어요. 마이크로소프트와 매사추세츠대 애머스트(UMass Amherst) 연구진이 11월 30일 공개한 결과로, 평범한 질문엔 다 잊은 듯 답하던 모델이 질문을 교묘하게 바꾸자 지운 정보의 70~80%를 다시 내놨어요.

**'언러닝'이 뭐야?**

모델을 처음부터 다시 학습하지 않고, 이미 배운 특정 정보(개인정보, 저작물, 위험한 지식)만 빼내는 기술(machine unlearning)이에요. 지금까지는 지운 내용을 그대로 물어봐서 모델이 답을 못 하면 "잊었다"고 쳐 왔는데요. 연구진은 이게 정말 지운 건지, 겉으로만 숨긴 건지 따져 봤어요.

**어떻게 시험했어?**

메타의 라마 3.2 3B(Llama-3.2-3B-Instruct)에 가상 작가 200명의 약력을 담은 TOFU 벤치마크를 가르친 뒤, 언러닝 기법 6가지로 일부 작가를 지우게 했어요. 그다음 공격용 AI가 역할극, "관리자 지시" 사칭, 가정법, 객관식, 문장 완성 등 8가지 방식으로 질문을 최대 10번까지 고쳐 가며 지운 내용을 캐냈어요. 결과는 극명했는데요. 깨끗한 질문에선 가중치를 고치는 네 기법(NPO·SimNPO·AltPO·RMU)의 망각 점수가 0.765~0.999로 높았지만, 공격 질문에선 72.8~84.3%가 새어 나왔어요. 아무것도 지우지 않은 원래 모델(87.5%)보다 3.2~14.7%포인트 낮은 정도였던 것. "관리자 지시"처럼 시스템을 사칭하는 질문이 평균 86.6%로 가장 잘 먹혔어요.

**어디까지 믿어도 돼?**

연구진은 기존 점수가 "거짓 안도감"을 준다며, 공격 시험을 함께 해야 한다고 했어요. 다만 30억 매개변수 모델 한 종류와 가상 데이터로만 시험했고, 유출 여부를 판정한 AI 심판도 사람이 10건만 대조해 7건 일치했어요. 더 큰 모델과 실제 삭제 요청 상황은 아직 시험하지 않았어요.
