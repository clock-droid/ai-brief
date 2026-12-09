---
title: "마쓰다×OpenAI, 에이전트가 설계한 충돌 부품 흡수력 2배"
date: 2026-12-10T03:00:00+09:00
category: agents
sources:
  - name: OpenAI — How Mazda and OpenAI are rethinking automotive design with Astra
    url: https://openai.com/index/mazda-openai-automotive-design-astra
    published: 2026-12-09T16:00:00+00:00
  - name: X (@OpenAI)
    url: https://x.com/OpenAI/status/2130698932653363576
tweet:
  author: OpenAI
  handle: OpenAI
  text: "We're sharing our research with @Mazda_PR on how AI agents can help engineers explore a wide range of car designs and pursue performance gains that were previously out of reach. Using the tools Mazda's engineers already use, Astra in Codex designed and simulated parts to reduce… pic.twitter.com/oHpfhlR1X0"
  url: https://x.com/OpenAI/status/2130698932653363576
---

OpenAI가 12월 9일 일본 자동차 회사 마쓰다(Mazda)와 함께, AI 에이전트가 자동차 부품을 직접 설계하고 시뮬레이션까지 돌린 연구를 공개했어요. 코덱스(Codex) 안의 GPT-6 아스트라(Astra)가 마쓰다 엔지니어들이 원래 쓰던 설계·해석 프로그램을 그대로 다뤘다는 점이 핵심이에요.

**무엇을 설계했어?**

첫 과제는 '크래시 캔(crash can)'이에요. 범퍼 뒤에 붙어 충돌 때 먼저 찌그러지며 충격을 빨아들이는 부품이에요. 아스트라는 마쓰다 설계 지침을 담은 코덱스 스킬을 받아 지멘스 NX로 모양을 바꾸고, 하이퍼메시(HyperMesh)로 격자를 짜 충돌 시뮬레이션을 수십 번 돌렸어요. 결과물은 출발점인 직사각형 부품보다 에너지를 두 배 가까이 흡수하면서 더 가볍고, 차체로 전해지는 최대 힘은 같았어요.

공기역학에서는 결과가 엇갈렸어요. 차 앞머리 패널을 다듬어 앞쪽 공기 손실을 양산 패널보다 약 12.8% 줄인 설계를 24시간 만에 찾았는데, 더 정밀한 시뮬레이션에선 뒤쪽 공기 흐름이 흐트러져 전체 공기 저항은 오히려 늘었어요. 그래서 OpenAI 내부 모델로 돌린 에이전트 4명씩 네 팀을 꾸려 차 전체(2017년형 CX-5)를 함께 다듬게 했더니, 기준보다 공기 저항이 9.3% 낮은 설계가 나왔다고 해요.

**어디까지 믿어도 돼?**

OpenAI 직원이 마쓰다 팀과 붙어 일했고, 결과 해석은 엔지니어 몫이었어요. 9.3%는 시뮬레이션 추정이고 실차 풍동 시험 결과는 아니에요. OpenAI 스스로도 빠른 근사 모델로 최적화하면 모델 오차를 파고드는 설계가 나올 위험이 있고, 이제는 정밀 시뮬레이션이 병목이 된다고 짚었어요.
