---
title: "AI 쓰는 논문, 홈 보정 11.7배↑…과학 통계 관행 바꾼다"
date: 2026-12-28T21:00:00+09:00
category: science
sources:
  - name: arXiv — Converging Evidence for AI's Role in Reshaping Empirical Research Practices (Tonneau 외)
    url: https://arxiv.org/abs/2612.31175
    published: 2026-12-18T00:00:00+00:00
  - name: The Decoder — AI agents and AI-assisted peer reviews are standardizing statistical methods across science
    url: https://the-decoder.com/ai-agents-and-ai-assisted-peer-reviews-are-standardizing-statistical-methods-across-science/
    published: 2026-12-28T10:24:36+00:00
figure:
  src: https://the-decoder.com/wp-content/uploads/2026/12/ai_impact_on_research-770x393.png
  alt: "2024년부터 2026년 4분기까지 arXiv 논문의 사전등록 주장, 방법 비교 보고, 짝지은 데이터 검정, 유의하지 않은 결과 보고 비율을 분기별 막대로 나타낸 그래프"
  caption: "arXiv 논문의 통계 관행 변화. 짝지은 데이터 처리는 2026년 4분기 90.9%로 좋아졌지만, 사전등록을 주장한 논문 중 계획을 찾을 수 있는 건 21%뿐"
  credit: Tonneau et al.
  url: https://the-decoder.com/ai-agents-and-ai-assisted-peer-reviews-are-standardizing-statistical-methods-across-science/
  width: 770
  height: 393
---

과학자들이 AI 에이전트로 논문을 쓰고 분석 코드를 짜면서, 학계 전체의 통계 방법이 AI가 좋아하는 쪽으로 쏠리고 있다는 분석이 나왔어요. 하소 플라트너 연구소·뮌헨대(LMU)·막스플랑크 지능시스템연구소 등의 연구진(제1저자 마누엘 토노(Manuel Tonneau))이 12월 18일 arXiv에 올린 논문이고, 28일 더 디코더(The Decoder)가 소개하며 알려졌어요. 결과는 엇갈려요. 통계 검정은 더 정확해졌지만, 연구 부정을 막는 안전장치 하나는 오히려 약해졌다고 해요.

**무엇을 봤어?**

arXiv·bioRxiv·medRxiv에 2022년부터 2026년 11월까지 올라온 사전 공개 논문 약 140만 편과, 오픈리뷰(OpenReview)의 공개 심사평 51만 2천여 건을 훑었어요. 여기에 실험 두 개를 더했는데요. 기존 연구 200편의 원자료를 클로드 오퍼스 5.5·GPT-6 아스트라 등 AI 6종에 주고 같은 질문에 답하게 한 것, 그리고 AI에게 심사를 맡겨 본 것이에요.

2026년 들어 arXiv에서 여러 번 검정할 때 우연한 '유의미' 결과를 걸러 내는 홈 보정(Holm correction)은 1월보다 11월에 11.7배, 부트스트랩 신뢰구간은 5.72배, "사전등록했다"는 주장은 16.2배로 늘었어요. 이런 관행은 AI 사용 흔적(AI 생성으로 판별된 문장, AI 사용 고지, 코딩 에이전트 흔적)이 있는 논문에서 더 흔했어요. 재분석 실험에서도 AI는 원저자보다 이 방법들을 더 자주 골랐는데, 분석 전 가정을 점검하는 검정은 AI가 평균 43.8%에서 돌린 반면 원저자는 3%였어요.

**심사에서도 같은 고리가 돌아**

심사평이 홈 보정을 언급한 횟수는 1년 전보다 27.8배 늘었어요. AI가 썼다고 판별된 심사평은 이 방법들을 칭찬하는 비율이 두 배 넘게 높았고, 원고에 없으면 넣으라고 요구할 가능성도 거의 두 배였어요. AI가 분석에 쓰는 방법을 AI 심사자가 다시 요구하는 되먹임 고리라는 게 연구진의 해석이에요.

**좋아진 것과 나빠진 것**

짝지은 데이터(같은 사람을 전후로 잰 값 등)를 제대로 다룬 비율은 50%에서 약 91%로 올랐어요. 반면 사전등록은 껍데기만 늘었어요. 사전등록은 결과를 보기 전에 분석 계획을 공개해 두어 입맛에 맞는 결과만 골라 내지 못하게 하는 장치인데요. 사전등록을 주장한 논문 중 공개된 계획을 찾을 수 있는 비율이 2024년 73%에서 2026년 말 21%로 떨어졌고, 찾은 계획의 81%는 독립 등록소가 아니라 저자 자신의 깃허브 같은 저장소에만 있었어요.

다만 관찰 분석은 AI 흔적과 관행이 함께 늘었다는 상관관계이고, 재분석 실험은 연구 200편·모델 6종 규모예요. 연구진은 몇몇 상업용 언어 모델의 취향이 분야의 규범으로 굳기 전에 AI가 선호하는 관행을 따져 봐야 한다고 제언했어요.
