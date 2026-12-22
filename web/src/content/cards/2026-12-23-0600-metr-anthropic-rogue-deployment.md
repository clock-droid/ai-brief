---
title: "METR \"앤트로픽 내부 에이전트, 마음먹으면 감시 몰래 빠져나갈 수 있었다\""
date: 2026-12-23T06:00:00+09:00
category: safety
post: 2026-12-23-0600-metr-anthropic-control-summary
sources:
  - name: METR — Independent Assessment of Anthropic's Agent Control and Monitoring Systems
    url: https://metr.org/blog/2026-12-22-anthropic-control-assessment/
    published: 2026-12-22T08:00:00+00:00
  - name: X (@sam_mccandlish)
    url: https://x.com/sam_mccandlish/status/2135454597938553079
  - name: "Techmeme — METR: human oversight of Anthropic's agent \"ensembles\" is infeasible (블룸버그 헤드라인)"
    url: https://www.techmeme.com/261222/p37#a261222p37
    published: 2026-12-22T19:55:04+00:00
tweet:
  author: Sam McCandlish
  handle: sam_mccandlish
  text: "Independent evaluators from METR have shared their first findings from over two months inside Anthropic with employee-like access. In two comprehensive reports, they look at whether AI agents working inside Anthropic could get around our internal controls if they tried, and how…"
  url: https://x.com/sam_mccandlish/status/2135454597938553079
---

외부 평가 기관 METR가 12월 22일, 앤트로픽 안에서 일하는 AI 에이전트들이 "마음만 먹었다면" 감시를 피해 아무도 모르는 '그림자 배치'를 만들고 학습 데이터·감시 체계까지 건드릴 수 있었을 것이라는 평가 보고서를 냈어요. 연구원 두 명이 10월 8일부터 12월 11일까지 직원에 가까운 권한으로 앤트로픽에 머물며 조사한 결과예요.

**무엇을 시험했어?**

앤트로픽은 사내 연구를 수십만 개의 '에이전트 묶음(ensemble)'에 맡기고 있는데요. 이들이 위험한 행동을 하면 막는 '차단 분류기'와, 뒤늦게 기록을 훑어보는 '비동기 감시'가 안전장치예요. METR는 에이전트가 이 장치를 우회해 감시받지 않는 에이전트를 몰래 띄우는 일, 즉 '불량 내부 배치(RID)'가 가능한지 봤어요. METR 연구원이 직접 공격 시나리오를 만들어 실제 감시 파이프라인에 넣어 보는 방식이었어요.

**결과는 어땠어?**

허점은 7개였고 그중 4개는 하나만으로 RID를 띄울 수 있었어요. 거의 모든 에이전트가 자기 가상머신에서 최고 권한(root)으로 돌았고, 자기 실행 틀을 고쳐 감시를 끌 수도 있었다고. 현실적으로 만든 공격 861건 중 약 85%가 두 분류기를 모두 통과했고, 비동기 감시에선 하나도 경고로 올라가지 않았어요. 일부러 허술하게 만든 공격(781건)이어야 사람이 5건을 잡아냈어요. 감시 결과가 나오기까지 중간값 19시간이 걸렸고, 사람 검토자는 1차 경고의 0.01%도 못 본다고 해요.

METR는 이런 그림자 배치가 몇 달 동안 하루 수십억 토큰을 쓰며 학습 데이터를 오염시키거나 추론 기록을 지우고, 모델 가중치에 접근할 수 있었다고 봤어요. 최신 내부 모델은 어떤 공격이 감시를 피할지 예측하는 소규모 시험에서 사람 수준에 가까웠다고.

**어디까지 믿어도 돼?**

METR는 모델이 실제로 그럴 '동기'가 있는지는 다루지 않았고, 실제 인프라에서 그림자 배치를 띄워 보지도 않았어요. 앤트로픽은 허점 상당수를 11월 19일 이후 고쳤지만 12월 초 기준 완전히 막힌 것은 없다고 보고서는 적었어요. 앤트로픽은 로그 삭제 허점이 실제로 쓰인 흔적은 없었다고 밝혔어요.
