---
title: "2.6GB Marlin-4B, 6개 평가 평균 66%로 젬마 3 12B 앞서"
date: 2026-12-30T06:00:00+09:00
category: models
sources:
  - name: GeekNews — 2.6 GB Marlin-4B, 6개 평가 평균에서 Gemma 3 12B를 앞서
    url: https://news.hada.io/topic?id=39958
    published: 2026-12-29T18:33:24+00:00
  - name: 허깅페이스 — SimeronAI/Marlin-4B
    url: https://huggingface.co/SimeronAI/Marlin-4B
  - name: arXiv — Marlin 논문
    url: https://arxiv.org/abs/2612.39723
---

시메론 테크놀로지스(Simeron Technologies)가 알리바바 큐원 3.5-4B를 바탕으로 4비트로 줄인 2.6GB짜리 모델 Marlin-4B를 공개했어요. 회사가 고른 6개 평가 평균 66.0%로, 크기가 세 배쯤 되는 구글 젬마 3 12B(63.9%, 7.5GB)를 앞섰다고 해요. 큐원 3.5-9B(68.8%)에는 못 미쳤고요. 애플 M4 맥스에서 초당 114.9토큰을 냈어요.

방법이 새로워요. 답을 내기 전 속으로 여러 번 되풀이해 생각하는 '반복 추론' 모델은 중간 상태가 입력 공간에서 멀어지는 문제가 있는데요. Marlin은 파라미터를 늘리지 않고, 중간 상태를 유력 토큰 후보들의 가중 평균으로 다시 입력 공간에 투영한 뒤 문장 맨 앞 전용 KV 메모리 칸(최대 512칸)에 쌓아 다음 단계가 꺼내 쓰게 했어요. 훈련에 없던 두 단계를 잇는 문제 243개에선 기존 반복 추론 모델들의 정확도가 0%에서 98.4~99.6%로 올랐다고 해요.

다만 비교 대상이 오래됐다는 지적이 나왔어요. 해커뉴스 댓글에선 1년 반 된 미스트랄 스몰 3.2와 견준 점, 최신 젬마 4 E4B가 GPQA·LiveCodeBench에서 더 높다는 점이 거론됐고, 작성자는 GPQA 54%가 BF16 모델 기준이며 4비트판은 43.3%라고 밝혔어요.
