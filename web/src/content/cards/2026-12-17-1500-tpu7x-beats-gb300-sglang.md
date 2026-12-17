---
title: "세미애널리시스 \"TPU7x, 같은 조건서 GB300보다 달러당 3.24배\""
date: 2026-12-17T15:00:00+09:00
category: infra
sources:
  - name: X (@SemiAnalysis_)
    url: https://x.com/SemiAnalysis_/status/2133411938696643012
    published: 2026-12-17T04:00:17+00:00
  - name: X (@SemiAnalysis_) — 2/3
    url: https://x.com/SemiAnalysis_/status/2133411940156297708
  - name: SemiAnalysis InferenceX — GLM-5.3 Flash 결과
    url: https://inferencex.semianalysis.com/infx/inference/glm-5-3-flash?i_best=0&i_prec=fp8&i_active=gb300_sglang%2Ctpuv7_sglang
tweet:
  author: SemiAnalysis
  handle: SemiAnalysis_
  text: "TPU ALERT🚨: Google’s TPU7x on SGLang now beats even GB300 NVL72 apples to apples on FP8 for GLM-5.3 Flash, with up to 3.24x the tokens per dollar on our agentic inference benchmark AgentX! (1/3)🧵 https://t.co/UAO1HeP4Ee"
  url: https://x.com/SemiAnalysis_/status/2133411938696643012
---

세미애널리시스(SemiAnalysis)가 12월 17일, 구글의 AI 칩 TPU7x가 엔비디아의 최신 랙 GB300 NVL72를 같은 조건에서 앞섰다고 밝혔어요. 오픈소스 추론 엔진 SGLang으로 GLM-5.3 Flash 모델을 FP8 정밀도로 돌렸을 때, 1달러로 뽑아내는 토큰이 최대 3.24배 많았다는 것. 측정은 자체 에이전트 추론 벤치마크 AgentX로 했어요.

하루 전 같은 회사는 TPU7x가 다른 엔진(vLLM)에서 사흘 만에 처리량을 3.3배 끌어올렸다고 했는데, 그때는 엔비디아와의 비교가 없었어요. 이번엔 맞대결 숫자가 나온 셈이에요. 세미애널리시스는 "달러당 성능이 TPU 생태계가 정말 빛나는 지점"이라며 구글과 SGLang 개발사 래딕스아크(RadixArk)에 공을 돌렸어요.

다만 같은 글에서 조건을 바꾸면 결과가 뒤집힌다고도 했어요. GB300이 FP4 정밀도와 엔비디아의 다이나모(Dynamo) SGLang을 쓰면 여전히 "훨씬 낫다"며 최대 2.2배 우위라고 적었어요. 이번 결과는 한 모델, 한 정밀도 조건의 비교예요.
