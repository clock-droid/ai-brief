---
title: "엔비디아, 고르기만 하는 8B 공개 모델 '네모트론 3.5 디시전' 출시"
date: 2026-12-16T03:00:00+09:00
category: models
sources:
  - name: "Techmeme — Nvidia releases Nemotron 3.5 Decision, an open 8.5B-parameter decision model built on Mistral (The New Stack)"
    url: https://www.techmeme.com/261215/p34#a261215p34
    published: 2026-12-15T17:25:00+00:00
  - name: The New Stack (접속 차단)
    url: https://thenewstack.io/nvidia-nemotron-decision-model/
  - name: AlphaSignal — NVIDIA's Nemotron 3.5 Decision Cuts Agent Routing Costs With One Forward Pass
    url: https://alphasignal.ai/news/nvidia-s-nemotron-3-5-decision-cuts-agent-routing-costs-with-one-forward-pass
---

엔비디아가 12월 1일 예고했던 판단 전용 공개 모델 '네모트론 3.5 디시전(Nemotron 3.5 Decision)'을 12월 15일 내놨어요. 미스트랄(Mistral) 모델을 바탕으로 한 85억 매개변수 모델로, 문맥 길이는 12만8천 토큰이고 빠른 모드와 정확한 모드를 고를 수 있어요.

보통 언어 모델은 답을 한 글자씩 생성하는데, 이 모델은 개발자가 미리 준 선택지 중 하나를 고르기만 해요. 알파시그널(AlphaSignal) 설명으로는 입력을 양방향으로 한 번에 읽고, 모든 선택지에 점수를 매겨 한 번의 계산으로 답을 낸다고. 그래서 문의 분류, 어느 도구·모델에 일을 넘길지 정하기, 제안된 행동이 규칙에 맞는지 검사하기처럼 에이전트 시스템의 '갈림길'을 싸고 빠르게 처리하는 용도예요. 확신이 낮으면 큰 모델이나 사람에게 넘기는 것도 고를 수 있어요.

다만 원문(The New Stack)은 접속이 막혀 확인하지 못했고 Techmeme 헤드라인과 알파시그널 소개 기준이에요. 성능 수치는 이번에 확인하지 못했어요.
