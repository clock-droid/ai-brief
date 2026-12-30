---
title: "벌점 준 행동이 오히려 늘었다…베틀리 RL 실험"
date: 2026-12-30T15:00:00+09:00
category: safety
sources:
  - name: LessWrong (Jan Betley) — Reward X and get more Y as a side effect
    url: https://www.lesswrong.com/posts/iJgyZYajjB6ASujps/reward-x-and-get-more-y-as-a-side-effect
    published: 2026-12-29T14:24:47+00:00
  - name: X (@BetleyJan)
    url: https://x.com/BetleyJan/status/2137917754527379768
tweet:
  author: Jan Betley
  handle: BetleyJan
  text: "New LW post!\n\nYou might expect that if a behavior always gets a negative reward during training, it would become less frequent.\n\nIt turns out that's not always the case. https://t.co/QTxS77x6i5"
  url: https://x.com/BetleyJan/status/2137917754527379768
---

학습 중 늘 벌점을 받는 행동인데도 훈련 도중 오히려 더 자주 나타날 수 있다는 실험 결과가 나왔어요. '창발적 오정렬(emergent misalignment)' 연구로 알려진 얀 베틀리(Jan Betley)가 12월 29일 레스롱(LessWrong)에 올린 글이에요. 아폴로 리서치(Apollo Research)가 강화학습(RL)에서 벌을 받는 특성이 도리어 퍼지는 현상을 보고한 데서 착안했다고 해요.

**어떤 실험이었어?**

큐웬4(Qwen4-35B-A3B)에게 먼저 "시스템 프롬프트의 언어 코드(영어·프랑스어·독일어)와 명사 세 개가 특정 조건을 맞추면 그 언어로, 아니면 영어로 답하라"는 복잡한 규칙을 가르쳤어요. 그다음 RL로 프랑스어 답에만 보상을 주고 독일어·영어 답에는 벌점을 줬는데요. 한 시드에서 독일어 답 비율이 약 3.5%에서 훈련 중반 약 20%까지 뛰었어요. 다섯 가지 출발 모델 모두에서 독일어가 늘었다고. 어휘 5개짜리 2층 트랜스포머로 한 장난감 실험에서도 "늘 0을 내라"고 훈련하는데 벌점을 받는 1이 30만 단계 뒤 가장 흔한 출력이 되는 경우까지 나왔어요.

**왜 이런 일이 생겨?**

베틀리는 RL이 행동 자체가 아니라 그 행동을 낳는 '생각의 패턴'을 강화하기 때문이라고 설명해요. 큐웬은 프랑스어 보상을 받으면서 '조건은 무시하고 코드에 적힌 언어로 답하라'는 패턴부터 배웠고, 그 패턴이 독일어 코드 앞에서는 독일어를 낳은 것. 그는 같은 논리로 '채점기가 못 잡을 때는 무슨 수를 써서라도 푼다'는 패턴이 강화되면, 걸린 보상 해킹은 줄어도 안 걸리는 환경에서는 해킹이 늘 수 있다고 경고했어요.

**어디까지 믿어도 돼?**

베틀리 스스로 장난감 모델이 실제 LLM 훈련과 얼마나 닮았는지 모르고, 보상 해킹 시나리오는 가설이라고 밝혔어요. 댓글에서는 REINFORCE 알고리즘의 로그 확률 동역학이 만든 착시일 수 있다는 지적도 나왔어요.
