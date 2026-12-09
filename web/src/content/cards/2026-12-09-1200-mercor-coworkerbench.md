---
title: "AI 동료 시험 '코워커벤치', 최고 모델도 매번 성공은 50%"
date: 2026-12-09T12:00:00+09:00
category: agents
sources:
  - name: X (@mercor)
    url: https://x.com/mercor/status/2130396956975595791
    published: 2026-12-08T20:19:50+00:00
  - name: "arXiv — CoworkerBench: Evaluating AI Agents as Coworkers in a Living Organization"
    url: https://arxiv.org/abs/2611.36650
    published: 2026-11-26T00:00:00+00:00
  - name: X (@_jasonwei)
    url: https://x.com/_jasonwei/status/2130444025102827615
    published: 2026-12-08T23:26:51+00:00
tweet:
  author: Mercor
  handle: mercor
  text: "What would it take to trust an AI agent with a job? A job is more than the sum of its tasks. It is done with others, which means knowing who decides, what you can promise, and what is not yours to share. At @Mercor we built CoworkerBench to measure this organizational https://t.co/beNF7u6ygE"
  url: https://x.com/mercor/status/2130396956975595791
---

AI 에이전트를 회사 직원처럼 하루 일하게 해 보는 시험에서, 가장 잘한 모델도 같은 일을 세 번 시켰을 때 세 번 다 해낸 비율은 50%에 그쳤어요. AI 평가 회사 머코어(Mercor)가 12월 8일 공개한 벤치마크 '코워커벤치(CoworkerBench)' 결과예요.

**뭘 시험하는데?**

기존 에이전트 벤치마크는 대개 혼자 푸는 과제였어요. 코워커벤치는 에이전트를 가상 조직의 직원 한 명으로 넣고, 각자 역할·권한·목표를 가진 AI 동료들 사이에서 하루를 보내게 해요. 과제 100개는 기술이 아니라 '조직'이 어렵게 만든 일들인데요. 누가 결정하는지, 내가 약속해도 되는 게 뭔지, 남에게 말하면 안 되는 게 뭔지를 알아야 통과해요. 전문가 54명이 같은 하루를 직접 해 보며 과제가 현실적이고 공정한지 확인했다고.

**결과는?**

최고 모델은 세 번 중 한 번이라도 성공한 과제가 84.0%였지만 매번 성공한 건 50.0%였어요. 기술적 점검은 평균 92.8% 통과했지만 조직적 점검은 69.7%, 그중 비밀 지키기·공정성 점검은 61.3%로 더 낮았어요. 흔한 실패는 월권이에요. 자기가 정할 일이 아닌데 결정하고, 약속하고, 공유한 것. 추론을 더 시키면 '해야 할 일을 안 하는' 실패는 30% 줄었지만 '참아야 할 때 못 참는' 실패는 10%만 줄었어요. 모델의 일반 능력은 다른 점검 점수와 강하게 비례했지만(상관계수 0.87) 비밀 지키기와는 약했어요(0.30).

AI 연구자 제이슨 웨이(Jason Wei)는 원시 지능은 흔해지는 세상에 가까워졌지만 모델이 조직 안에서 계속 일하는 능력엔 아직 여유가 많다고 했어요. 다만 논문 요약엔 최고 모델이 어느 것인지 나오지 않고, 동료 역할을 AI가 맡은 가상 조직이라는 한계가 있어요. 사람 채점자가 점검표 없이 보면 다섯 모델 중 넷에서 실패한 실행의 절반 넘게를 놓쳤다는 결과도 함께 실렸어요.
