---
title: "세미애널리시스 \"화웨이 M900, 랙 하나에 KV 캐시 13.8PB\""
date: 2026-12-13T00:00:00+09:00
category: infra
sources:
  - name: X (@SemiAnalysis_)
    url: https://x.com/SemiAnalysis_/status/2131522069892374561
    published: 2026-12-11T22:50:37+00:00
  - name: X (@SemiAnalysis_) — 이어진 글
    url: https://x.com/SemiAnalysis_/status/2131522071440019927
    published: 2026-12-11T22:50:38+00:00
tweet:
  author: SemiAnalysis
  handle: SemiAnalysis_
  text: "Huawei showcased the OceanStor M900 at Huawei Connect 2026, branded as “Context Memory Storage”. It adds shared KV cache storage directly onto UnifiedBus, the same scale-up fabric as the Ascend NPUs and Kunpeng CPUs, for long-context and agentic inference. (1/3)🧵 https://t.co/WnlNj7GPLI"
  url: https://x.com/SemiAnalysis_/status/2131522069892374561
---

반도체 분석 회사 세미애널리시스(SemiAnalysis)가 12월 12일(한국 시간) X에서 화웨이(Huawei)가 '화웨이 커넥트 2026'에서 선보인 저장장치 오션스토어 M900(OceanStor M900)을 분석했어요. 긴 문맥과 에이전트 추론을 위해 'KV 캐시'를 칩 바로 옆 네트워크에 대량으로 붙인 장비라는 거예요.

KV 캐시는 언어모델이 앞서 읽은 내용을 다시 계산하지 않으려고 적어 두는 중간 계산 결과예요. 대화가 길어질수록 커지는데, 지워졌다가 사용자가 대화를 다시 이으면 처음부터 다시 읽는 계산(프리필)을 해야 하죠. 세미애널리시스에 따르면 M900은 이 캐시를 화웨이 어센드(Ascend) AI 칩과 쿤펑(Kunpeng) CPU를 묶는 고속 연결망 '유니파이드버스(UnifiedBus)'에 바로 붙였어요. 랙 하나에 메모리 노드 18개, 노드마다 최대 64TB 저장 단위 12개가 들어가 랙당 약 13.8PB(페타바이트)를 공유 캐시로 쓴다고. 캐시를 더 오래 붙잡아 둘수록 프리필 계산이 줄어든다는 설명이에요.

다만 이는 세미애널리시스의 분석이고, 실제 추론 비용이 얼마나 줄어드는지 같은 측정치는 공개되지 않았어요. 자세한 내용은 유료 보고서에 있다고 했어요.
