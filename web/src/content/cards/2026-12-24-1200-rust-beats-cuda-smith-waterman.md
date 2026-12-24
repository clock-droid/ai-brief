---
title: "평범한 러스트 코드, GPU에서 CUDA보다 최대 18%↑"
date: 2026-12-24T12:00:00+09:00
category: infra
sources:
  - name: VectorWare — Beating CUDA with ordinary Rust
    url: https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/
  - name: GeekNews — 일반 Rust 코드로 최적화된 CUDA보다 18% 더 빠르게
    url: https://news.hada.io/topic?id=39583
    published: 2026-12-23T22:38:27+00:00
---

GPU 소프트웨어 회사 벡터웨어(VectorWare)가 CPU용으로 짠 러스트(Rust) 코드를 엔비디아 GPU에서 돌려, 손으로 최적화한 CUDA 라이브러리보다 4~18% 빠른 처리량을 냈다고 밝혔어요. GPU 전용 코드나 안전하지 않은(unsafe) 코드 없이, 러스트 표준 기능인 스레드와 이식 가능한 SIMD만 썼다고.

시험 대상은 DNA·단백질 서열을 맞춰 보는 스미스-워터먼(Smith-Waterman) 알고리즘이에요. 러스트 라이브러리 hyalite를 고쳐, 전용 CUDA 라이브러리 CUDASW++ 4.0과 핵심 검색 구간을 견줬어요. DGX 스파크(GB10)에서 18%, H100·B200에서 16%, L40S에서 6%, A100에서 4% 앞섰어요. 같은 클럭에서 전력은 6~14% 덜 썼다고 해요. 방법은 러스트 스레드 하나를 GPU의 워프(32개 연산 단위 묶음) 하나에, SIMD 레인을 워프의 32개 레인에 짝지은 것.

의미는 GPU 세대마다 따로 짜던 코드를 한 소스로 줄일 수 있다는 데 있어요. CUDASW++는 GPU 세대별로 CUDA 코드가 따로 있지만, hyalite는 같은 러스트 소스로 여러 GPU와 CPU에서 돌아가요. 벡터웨어는 다음엔 AI 학습·추론 결과를 내겠다고 했어요.

다만 측정은 회사 자체 결과이고 검색 핵심 구간만 잰 거예요. 이식 가능한 SIMD는 아직 러스트 정식 기능이 아니라 실험판(nightly)에서만 쓸 수 있고, 아무 코드나 GPU에서 빨라지는 것도 아니에요. CPU 전용 SIMD를 쓰는 blake3 라이브러리는 고치지 않으면 GPU에서 오히려 느렸다고 해요.
