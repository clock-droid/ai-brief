---
title: "즈비 \"OpenAI 상주 평가, 반가운 출발이지만 약속엔 못 미쳐\""
date: 2026-11-29T01:12:00+09:00
category: safety
format: 원문 요약
summary:
  - "OpenAI가 11월 16일 아폴로·굿파이어·METR·트랜슬루스 네 곳과 외부 평가자를 회사 안에 들이는 '상주 평가' 1단계 계약을 맺었다. 미공개 모델·훈련 체크포인트·감시 시스템까지 볼 수 있지만 범위는 평가마다 좁다."
  - "즈비 모쇼위츠는 평가자가 회사가 고른 직원과만 말하고 인용도 못 하며, OpenAI가 올트먼의 9월 '직원 수준 접근' 약속 대신 더 약한 백악관 협약을 근거로 댄 점을 들어 '뒤로 물러선 느낌'이라고 평했다."
  - "그는 협업 자체와 해석 가능성·감시 시험의 가치는 인정했고, 2단계에서 올트먼이 원래 약속을 공개적으로 다시 확인하라고 제안했다. OpenAI 쪽은 제약이 기밀과 평가의 공정성을 지키려는 것이며 접근은 넓어질 거라고 반박했다."
sources:
  - name: Zvi Mowshowitz — OpenAI Somewhat Embeds Good Evaluators
    url: https://thezvi.substack.com/p/openai-somewhat-embeds-good-evaluators
    published: 2026-11-28T15:42:23+00:00
  - name: OpenAI — Our first phase of embedded assessments
    url: https://openai.com/index/our-first-phase-of-embedded-assessments/
    published: 2026-11-16T00:00:00+00:00
  - name: Apollo Research — Pilot towards embedded evaluations
    url: https://www.apolloresearch.ai/blog/pilot-towards-embedded-evaluations
  - name: METR — Control assessment proposal (배경)
    url: https://metr.org/blog/2026-10-14-control-assessment-proposal/
    published: 2026-10-14T00:00:00+00:00
---

AI 안전 분야를 매주 정리하는 필자 즈비 모쇼위츠(Zvi Mowshowitz)가 11월 28일 서브스택에 'OpenAI가 좋은 평가자를 어느 정도 들였다(OpenAI Somewhat Embeds Good Evaluators)'를 올렸어요. OpenAI가 11월 16일 발표한 외부 평가자 '상주 평가' 1단계를, 샘 올트먼(Sam Altman)이 앞서 한 약속과 견줘 따진 글이에요. 아래는 글의 흐름대로 요지를 줄인 거예요.

**상주 평가가 뭐야?**

지금까지 외부 안전 평가는 대개 출시 직전 모델을 잠깐 받아 시험해 보는 방식이었어요. 상주 평가(embedded assessments)는 외부 전문가가 회사 안에 오래 머물며 훈련 중인 모델과 내부 시스템까지 깊이 들여다보는 거예요. 즈비에 따르면 앤트로픽(Anthropic)이 독립 평가자에게 직원 수준의 접근을 주겠다고 약속했고, 10월 15일부터 METR에 직원 수준 접근을 주기 시작한 것으로 전해져요. 올트먼은 9월 12일 OpenAI도 '직원 같은' 접근을 주는 상주 평가자를 두겠다고 공개 약속했다고 즈비는 적었어요.

**OpenAI가 실제로 내놓은 것**

OpenAI 발표를 보면 네 기관이 각자 좁은 과제를 맡아요. 아폴로 리서치(Apollo Research)는 6명이 넉 달 동안, 모델이 개발자 몰래 의도를 거스를 수 있는지를 네 가지 주장(훈련이 그런 행동을 부추기지 않았다, 평가로도 끌어내지 못한다, 내부 사용 중 시도하지 않았다, 시도하려는 추론이 있으면 잡힌다)으로 나눠 두 단계로 따져요. METR는 OpenAI 역대 최대 강화학습 훈련 한 건의 어긋난 행동을 보고, 감시 시스템 평가는 범위를 아직 협의 중이에요. 트랜슬루스(Transluce)는 6주 동안 사후 훈련 정렬 평가의 품질을 보고 2027년 초 8주쯤 후속 평가를 해요. 굿파이어(Goodfire)는 해석 가능성(모델 내부 계산을 들여다보는 연구) 연구자를 보내는데, 주 독자는 OpenAI 내부 연구자예요.

평가자는 미공개 모델, 훈련 체크포인트, 훈련·평가 데이터, 감시 시스템과 그것이 잡아낸 행동까지 볼 수 있어요. 대신 OpenAI는 기밀을 가리고 공개를 늦출 수 있고, 가리지 않은 보고서는 OpenAI의 안전보안위원회(Safety and Security Committee)가 받아요. OpenAI는 이 모든 걸 백악관 초지능 협약(White House Accord on Super Intelligence)의 독립 평가 약속을 지키는 일로 설명했고, 올트먼의 9월 약속은 언급하지 않았어요.

**즈비가 본 좋은 점**

즈비는 아무도 강제하지 않았는데 믿을 만한 기관들과 의미 있는 조사가 실제로 시작됐다는 점을 먼저 인정했어요. 해석 가능성 지원과 감시 시스템 시험은 쓸모가 있고, 1단계가 넓어지면 더 큰 체제로 가는 다리가 될 수 있다는 거예요.

**즈비가 본 문제**

문제는 접근의 질이에요. 즈비에 따르면 평가자는 OpenAI가 정한 직원과만 이야기할 수 있고, 공식 대화는 기록되며, 익명으로도 직원의 말을 인용할 수 없고, 사내 슬랙에도 들어갈 수 없어요. METR의 엘리자베스 반스(Elizabeth Barnes)도 평가자가 회사가 승인한 직원과만 말할 수 있고 그 말을 인용하거나 요약하지도 못한다고 확인했다고 그는 전했어요. 기간이 짧고 범위가 좁다는 점, 네 평가 중 어느 것도 OpenAI가 자기 안전 약속을 지키는지는 보지 않는다는 점도 짚었어요. OpenAI는 재귀적 자기 개선(AI가 스스로를 개선하는 것)까지 2년이 안 남았다고 보고 METR는 1년 안쪽으로 보는데, 평가는 몇 달짜리라는 대비도 들었어요.

그래서 그는 이 발표가 진전보다 후퇴에 가깝다고 봤어요. OpenAI가 더 약한 백악관 약속을 근거로 대고 더 강한 약속을 다시 말하지 않았기 때문이에요. 그의 표현으로는 "앞으로 가기보다 뒤로 물러선 느낌"이에요. 해법도 간단하다고 했어요. 이번 조건이 "올트먼의 직원 수준 접근 약속을 충족하지 않는다는 점을 분명히 하라"는 것, 그리고 2단계에서 원래 약속을 공개적으로 다시 확인하라는 것.

**반론과 다른 목소리**

즈비는 양쪽 반응을 함께 모았어요. 전 OpenAI 안전 연구자 미키타 발레스니(Mikita Balesni), 토멕 코르바크(Tomek Korbak), 재스민 왕(Jasmine Wang)은 이 구조가 OpenAI가 증거를 골라 보여 주게 만든다고 비판했고, 아폴로를 비롯해 벅 실레게리스(Buck Shlegeris), 대니얼 코코타일로(Daniel Kokotajlo), 닐 난다(Neel Nanda), 스티븐 애들러(Steven Adler) 등도 처음 제안된 범위에 못 미친다고 했다고 해요. 반대로 OpenAI의 라마 아마드(Lama Ahmad)와 룬(roon)은 제약이 지식재산과 기밀, 평가의 공정성을 지키기 위한 것이고 접근은 시간이 가며 넓어질 거라고 반박했어요.

이 요약은 즈비의 글을 줄인 것이라, 각 인물의 발언은 그가 인용한 대로 옮겼고 원 트윗을 하나하나 확인하지는 않았어요.
