---
title: "인퍼액트, TPU v7 80개로 키미 K3.1 서빙…\"GB200보다 달러당 1.9~2.6배\""
date: 2026-12-19T21:00:00+09:00
category: infra
sources:
  - name: X (@inferact)
    url: https://x.com/inferact/status/2134046095953305790
    published: 2026-12-18T22:00:12+00:00
  - name: X (@SemiAnalysis_)
    url: https://x.com/SemiAnalysis_/status/2134098897383354579
    published: 2026-12-19T01:30:01+00:00
tweet:
  author: Inferact
  handle: inferact
  text: "We scaled Kimi-K3.1-Pro agentic serving on TPU v7 from one 16-chip slice to 80 chips with our megakernel backend in @vllm_project TorchTPU.\n\nOn AgentX, our servers reach 472 tok/s/user P90 interactivity on one slice, 17,331 TPGS on 80 chips, and 1.9–2.6× GB200’s tokens per dollar https://t.co/OrIdiU7Hb3"
  url: https://x.com/inferact/status/2134046095953305790
---

추론 소프트웨어 회사 인퍼액트(Inferact)가 12월 18일, 중국 문샷의 오픈 모델 '키미 K3.1 프로'를 구글 TPU v7 칩 16개 묶음에서 80개까지 늘려 에이전트용으로 서빙했다고 밝혔어요. 오픈소스 추론 엔진 vLLM의 TPU용 백엔드에 자체 '메가커널'을 얹은 결과로, 같은 일을 엔비디아 GB200에서 할 때보다 1달러당 토큰을 1.9~2.6배 더 뽑았다고 주장했어요.

숫자를 풀면 이래요. 칩 16개 한 묶음에서 사용자 한 명이 받는 출력 속도가 상위 10% 느린 경우(P90)에도 초당 472토큰이었고, 80개 전체로는 칩당 초당 1만 7,331토큰(TPGS)을 냈다고. 측정은 에이전트 작업 부하를 흉내 낸 'AgentX' 벤치마크로 했어요. 메가커널은 모델의 여러 계산 단계를 칩 위 프로그램 하나로 합쳐, 단계마다 메모리를 오가며 생기는 지연을 줄이는 방식이에요.

TPU가 엔비디아 칩보다 싸게 돌아간다는 측정은 이번 주에만 여러 번 나왔어요. 세미애널리시스는 TPU7x가 vLLM에서 사흘 만에 에이전트 추론 속도를 3.3배 올렸다고 했고(카드: 2026-12-17-0300-semianalysis-tpu7x-vllm-3x), 이번 결과도 "대단한 성과"라고 공유했어요. 다만 인퍼액트 자체 측정이고, 비교한 GB200 쪽의 소프트웨어 설정과 칩 가격 기준은 트윗에 나오지 않아요.
