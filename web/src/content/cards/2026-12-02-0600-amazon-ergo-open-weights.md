---
title: "아마존 첫 오픈 웨이트 '에르고', DeepSWE 74.2%로 오픈 모델 2위"
date: 2026-12-02T06:00:00+09:00
category: models
sources:
  - name: Amazon — Introducing Amazon Ergo
    url: https://www.aboutamazon.com/amazon-ergo
    published: 2026-12-01T17:00:00+00:00
  - name: WIRED — Amazon Says Its Open-Weight Ergo AI Model Is the 'Most Capable' to Date
    url: https://www.wired.com/story/amazon-says-its-open-weight-ergo-ai-model-is-the-most-capable-to-date/
    published: 2026-12-01T18:10:01+00:00
  - name: Techmeme — Amazon releases Ergo, a 1.1T-parameter open-weight MoE model (Wired)
    url: https://www.techmeme.com/261201/p39#a261201p39
    published: 2026-12-01T18:10:01+00:00
---

아마존(Amazon)이 12월 1일 리인벤트(re:Invent)에서 가중치를 통째로 내려받을 수 있는 '오픈 웨이트' 모델 에르고(Ergo)를 공개했어요. 아마존이 낸 코딩 벤치마크 일곱 개 모두에서 미국산 오픈 웨이트 모델 중 1위이고, 중국 문샷 AI(Moonshot AI)의 키미 K3.1 프로(Kimi K3.1 Pro)를 포함한 전체 오픈 모델 중에선 1위나 2위라는 게 아마존의 설명이에요.

**오픈 웨이트가 왜 중요해?**

오픈 웨이트 모델은 회사 서버에 묻지 않고 내 하드웨어에 직접 깔아 돌리거나, 내 데이터로 다시 다듬을 수 있는 모델이에요. 지금까지 이 시장은 딥시크(DeepSeek)·알리바바·Z.ai·문샷 같은 중국 회사들이 앞서 왔고, 미국에선 메타가 처음 대형 오픈 모델을 냈다가 최근엔 비공개 모델 쪽으로 무게를 옮겼어요. 와이어드(WIRED)는 미국 정부가 중국산 모델 의존을 경고하는 보고서를 낸 직후라 에르고가 "미국산 대안"이 될 수 있다고 짚었어요. 아마존 AI를 이끄는 피터 드샌티스(Peter DeSantis)는 다른 모델을 '증류(distilling)'하지 않고 만들었다고 했어요.

**숫자로 보면 어디쯤이야?**

에르고는 전체 1.1조 개 매개변수 중 답할 때 550억 개만 쓰는 전문가 혼합(MoE) 구조예요. 코딩 에이전트 벤치마크 DeepSWE에서 74.2%로, 키미 K3.1 프로(77.9%)보다는 낮고 오퍼스 5.5(71.3%)·GPT-6 아스트라(71.2%)보다는 높았어요. 다만 아마존 사내 업무에서 뽑은 비공개 평가(FMR-Bench)에선 65.4점으로 오픈 모델 중 1위였지만, 오퍼스 5.5(85.3)·GPT-6 아스트라(80.8)와는 거리가 있었어요. 과학 터미널 과제(Terminal-Bench Science 0.1)에선 21.3%로 GPT-6 아스트라(67.9%)의 3분의 1 수준이었고요. 가격은 입력 100만 토큰당 1달러, 출력 3달러예요. 이 평가 과제에서 과제당 14.3분·1.41달러가 들어 키미보다 1.5배 빠르고 약 10% 싸다고 했어요.

**어디까지 믿어도 돼?**

대부분 점수는 아마존이 직접 돌린 결과예요. 외부 공개 순위표에서 잰 값은 일부 항목에만 표시돼 있어요. 드샌티스는 데이터와 컴퓨팅에 더 투자해 더 큰 모델로 키우겠다고 했어요.
