---
title: "미니맥스, KV 캐시 SSD 엔진 공개…GB당 HBM 220달러 vs SSD 1.25달러"
date: 2026-12-07T12:00:00+09:00
category: infra
sources:
  - name: X (@RyanLeeMiniMax)
    url: https://x.com/RyanLeeMiniMax/status/2129608621751505135
    published: 2026-12-06T16:07:16+00:00
  - name: GitHub — MiniMax-AI/MFlashKV
    url: https://github.com/MiniMax-AI/MFlashKV
    published: 2026-12-05T06:13:39+00:00
  - name: X (@SemiAnalysis_) — 반응
    url: https://x.com/SemiAnalysis_/status/2129754315351052398
    published: 2026-12-07T01:46:12+00:00
tweet:
  author: RyanLee
  handle: RyanLeeMiniMax
  text: "Today we’re open-sourcing MFlashKV, a high-performance NVMe I/O engine for KV caching on SSDs. Estimated cost per GB • HBM $220 • DRAM $10–34 • SSD $1.25 In a 768-session MiniMax-M4 replay, SSD-backed KV matched all-HBM at 14.2 ms median per output token.… https://t.co/YTs5AD7NdD pic.twitter.com/zpPF31ObAG"
  url: https://x.com/RyanLeeMiniMax/status/2129608621751505135
---

중국 미니맥스(MiniMax)가 AI 모델의 'KV 캐시'를 SSD에 두고 읽고 쓰는 엔진 MFlashKV를 12월 6일 오픈소스(MIT 라이선스)로 공개했어요. 미니맥스의 라이언 리(Ryan Lee)는 768개 세션을 동시에 돌린 미니맥스-M4 재현 실험에서, KV 캐시를 SSD에 둔 경우도 전부 HBM(GPU 옆 고속 메모리)에 둔 경우와 같은 출력 토큰당 중간값 14.2ms를 냈다고 밝혔어요.

KV 캐시는 모델이 앞서 읽은 대화·문서를 다시 계산하지 않으려고 저장해 두는 중간 결과예요. 에이전트가 긴 작업을 오래 붙들수록 이 캐시가 커지는데, 지금까진 비싼 HBM이나 서버 메모리(DRAM)에 둬야 했어요. 라이언 리가 든 GB당 추정 비용은 HBM 220달러, DRAM 10~34달러, SSD 1.25달러예요. HBM 대신 SSD를 쓰면 같은 용량을 170분의 1 남짓한 값에 확보하는 셈이에요. 세미애널리시스(SemiAnalysis)가 이틀 전 에이전트 추론의 다음 병목으로 KV 캐시 스와핑을 꼽았던 것(카드: 2026-12-06-0000-semianalysis-kv-cache-swapping)과 맞닿는 대목이에요.

공개 저장소 설명에 따르면 GPU(엔비디아 호퍼 이후)나 화웨이 어센드 950의 연산 코어가 CPU를 거치지 않고 NVMe SSD의 4KB 블록을 직접 읽고 쓰게 해 줘요. 세미애널리시스는 M4가 각 어텐션 층에 필요한 KV 블록을 두 층 앞서 골라, GPU가 계산하는 동안 SSD에서 가져올 시간을 번다고 설명했어요. 다만 같은 속도라는 결과는 미니맥스 자체 측정이고, 쓰려면 SSD 컨트롤러를 통째로 넘겨받는 커널 모듈과 전용 네트워크 카드가 필요해 일반 서버에 바로 얹을 수 있는 도구는 아니에요.
