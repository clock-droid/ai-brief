---
title: "오픈AI 자체 칩 '할라피뇨', 와트당 성능 루빈의 최대 17배"
date: 2026-12-16T09:00:00+09:00
category: infra
sources:
  - name: X (@SemiAnalysis_)
    url: https://x.com/semianalysis_/status/2132922319513239687
    published: 2026-12-15T19:34:43+00:00
  - name: X (@SemiAnalysis_) — 타래 2~5
    url: https://x.com/SemiAnalysis_/status/2132922323334238500
    published: 2026-12-15T19:34:44+00:00
  - name: Techmeme
    url: https://www.techmeme.com/261215/p45#a261215p45
    published: 2026-12-15T23:05:10+00:00
  - name: 유튜브 — New York Times Podcasts (딜북 대담, 브록먼 발언 배경)
    url: https://www.youtube.com/watch?v=3HwMSP0nUEA
    published: 2026-11-23T11:16:32+00:00
tweet:
  author: SemiAnalysis
  handle: SemiAnalysis_
  text: "BREAKING NEWS🚨: @OpenAI submits its FIRST Jalapeño in-house AI chip to the agentic inference benchmark (AgentX), and it gets up to 17x better perf per watt than even NVIDIA Vera Rubin NVL72 🚀 To prove that it is a general-purpose chip, OpenAI submitted it on Meta’s Muse Spark… pic.twitter.com/FdHZBJUpwZ"
  url: https://x.com/semianalysis_/status/2132922319513239687
---

오픈AI(OpenAI)가 자체 추론 칩 '할라피뇨(Jalapeño)'의 성능을 처음으로 외부 벤치마크에 냈어요. 반도체 분석사 세미애널리시스(SemiAnalysis)는 12월 15일, 에이전트 추론 시험 '에이전트X(AgentX)'에서 이 칩이 엔비디아 최신 랙 '베라 루빈 NVL72'보다 와트당 성능이 최대 17배 높게 나왔다고 밝혔어요.

**뭘로 시험했어?**

오픈AI 자기 모델이 아니라 메타(Meta)의 '뮤즈 스파크(Muse Spark)'를 돌렸어요. 특정 모델 전용 칩이 아니라 범용 칩이라는 걸 보이려는 선택이라고 세미애널리시스는 설명했어요. 세미애널리시스는 8월에 할라피뇨가 짧은 한 번짜리 질의(입력 8천·출력 1천 토큰) 결과만 있고 에이전트 시험이 없다고 지적했었는데요. 에이전트 작업은 여러 차례 오가는 대화, 긴 맥락, 하위 에이전트가 한꺼번에 몰리는 부하로 대화 기록 캐시(KV 캐시) 관리를 훨씬 세게 몰아붙여요.

**왜 와트당 성능이야?**

세미애널리시스는 데이터센터가 전력에 묶여 있어서, 1메가와트당 초당 토큰 수가 곧 받을 수 있는 사용자 수와 벌 수 있는 매출을 정한다고 설명했어요. 할라피뇨는 전 구간을 입력 처리와 답 생성을 한 기계에서 함께 하는 방식으로 돌려, 캐시를 옮기느라 생기는 첫 응답 지연을 줄였다고 해요. 브록먼(Greg Brockman)은 11월 이 칩이 업계 최고의 추론 칩이 될 거라고 했었어요.

**어디까지 믿어도 돼?**

이번 결과는 오픈AI가 직접 낸 '공식 프리뷰' 제출이에요. '최대 17배'는 가장 유리한 설정의 값이고, 달러당 성능이나 실제 대량 배치 결과는 아직 나오지 않았어요. 세미애널리시스도 오픈AI 서비스에 대규모로 들어가는 모습을 기대한다고만 했어요.
