---
title: "런애니웨어 \"트레이니엄2, H100보다 달러당 토큰 최대 2.4배\""
date: 2026-12-08T21:00:00+09:00
category: infra
sources:
  - name: X (@RunAnywhereAI)
    url: https://x.com/RunAnywhereAI/status/2130033540314304531
    published: 2026-12-07T20:15:44+00:00
  - name: "SemiAnalysis — AgentX - InferenceXv3 (배경)"
    url: https://newsletter.semianalysis.com/p/agentx-inferencexv3-does-cuda-moat
    published: 2026-08-24T00:00:00+00:00
tweet:
  author: RunAnywhere
  handle: RunAnywhereAI
  text: "We got @awscloud Trainium2 to serve GLM-5.3-Flash at up to 2.4x the tokens per $ of H100 on @SemiAnalysis_ AgentX, which replays real coding-agent sessions.\n\n8x Trainium2 vs 8x H100, matched p90 interactivity.\nIt runs on TrnRT, our open-source inference engine for Trainium, with https://t.co/rJJvMeyFGY"
  url: https://x.com/RunAnywhereAI/status/2130033540314304531
---

추론 엔진을 만드는 런애니웨어(RunAnywhere)가 아마존 자체 칩 트레이니엄2(Trainium2)로 지푸 'GLM-5.3-Flash'를 돌려, 같은 조건의 엔비디아 H100보다 1달러당 처리한 토큰이 최대 2.4배였다고 12월 7일 밝혔어요. 각각 8장씩 놓고, 응답 속도(사용자 90%가 받는 체감 속도)를 맞춘 상태에서 견줬다고.

시험대는 세미애널리시스의 '에이전트X(AgentX)'예요. 실제 코딩 에이전트 작업 기록을 그대로 다시 돌려, 길고 반복되는 맥락을 칩이 얼마나 싸고 빠르게 처리하는지 재는 벤치마크인데요. 트레이니엄은 그동안 엔비디아의 CUDA처럼 잘 다듬어진 소프트웨어가 없다는 게 약점으로 꼽혀 왔어요. 런애니웨어는 이번 숫자가 자기들이 공개한 트레이니엄용 오픈소스 추론 엔진 'TrnRT' 위에서 나왔다고 했고, 세미애널리시스가 이 글을 리트윗해 퍼졌어요.

다만 회사 스스로 잰 '최대' 수치이고, 비교 상대가 한 세대 전인 H100이며, 모델도 작은 플래시 모델 하나뿐이에요. 세미애널리시스가 직접 검증했다는 언급은 없어요.
