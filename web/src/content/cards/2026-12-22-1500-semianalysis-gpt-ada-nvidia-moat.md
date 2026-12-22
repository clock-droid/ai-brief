---
title: "세미애널리시스 \"GPT-에이다, 엔비디아 '소프트웨어 해자' 대부분 우회\""
date: 2026-12-22T15:00:00+09:00
category: infra
sources:
  - name: X (@SemiAnalysis_)
    url: https://x.com/SemiAnalysis_/status/2135088438672073184
    published: 2026-12-21T19:02:06+00:00
  - name: X (@SemiAnalysis_) — GB300 대 루빈 비교
    url: https://x.com/SemiAnalysis_/status/2135047116770689080
    published: 2026-12-21T16:17:54+00:00
  - name: X (@SemiAnalysis_) — 작업 방식
    url: https://x.com/SemiAnalysis_/status/2135047118234521698
    published: 2026-12-21T16:17:54+00:00
tweet:
  author: SemiAnalysis
  handle: SemiAnalysis_
  text: "BREAKING NEWS🚨🚨: OPENAI HAS BYPASSED MOST OF NVIDIA’S “SOFTWARE MOAT” WITH GPT-ADA using its own agentically written software stack, getting GB300 to achieve better results than Rubin running on NVIDIA’s “software moat.”\n\nThis calls into question the value of NVIDIA’s “software https://t.co/uhLV6mMxgn"
  url: https://x.com/SemiAnalysis_/status/2135088438672073184
post: 2026-12-22-0000-openai-voyager-gpt-ada-summary
---

반도체 분석사 세미애널리시스(SemiAnalysis)가 12월 22일, 오픈AI(OpenAI)가 비공개 모델 GPT-에이다(GPT-Ada)로 직접 짠 추론 소프트웨어가 엔비디아의 '소프트웨어 해자' 대부분을 우회했다고 주장했어요. 오픈AI 보이저(Voyager) 발표의 추론 최적화 결과를 검증한 회사가, 그 의미를 엔비디아 쪽으로 넓혀 해석한 거예요.

근거로 든 숫자는 이래요. 오픈AI 스택을 돌린 현 세대 GB300 NVL72가 사용자당 초당 300토큰 이상 구간에서, 공개된 것 중 가장 잘 다듬은 차세대 베라 루빈(Vera Rubin) NVL72보다 1달러당 처리 토큰이 많았다고 해요. 초당 500토큰에서는 2.14배였어요. 비교 대상은 엔비디아와 추론 스타트업, 오픈소스 진영이 몇 달 동안 최적화한 문샷의 키미 K3.1 프로 구동 코드였어요. 오픈AI에 따르면 플랫폼마다 엔지니어 한 명이 코덱스(Codex)에 GPU 접근권과 간단한 지시만 줬고, GPT-에이다가 에이전트 팀을 꾸려 커널을 고쳐 쓰고 GPU 간 일정을 바꿨다고.

엔비디아의 강점은 칩만이 아니라 CUDA부터 커널·추론 엔진까지 쌓인 소프트웨어라는 게 통념이었는데요. 세미애널리시스는 AI가 그 소프트웨어를 몇 주 만에 다시 짤 수 있다면 그 가치에 의문이 생긴다고 봤어요. 다만 세미애널리시스는 이 작업에서 오픈AI와 협력한 당사자이고, 결과는 특정 모델·특정 속도 구간의 측정이에요. 엔비디아의 반론은 아직 나오지 않았어요.
