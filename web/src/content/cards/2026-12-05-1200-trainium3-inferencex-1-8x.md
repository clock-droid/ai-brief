---
title: "세미애널리시스: 트레이니엄3, 열흘 새 성능 최대 1.8배"
date: 2026-12-05T12:00:00+09:00
category: infra
sources:
  - name: X (@SemiAnalysis_)
    url: https://x.com/SemiAnalysis_/status/2129028323325935668
    published: 2026-12-05T01:41:22+00:00
  - name: X (@SemiAnalysis_) — 측정 방식 설명
    url: https://x.com/SemiAnalysis_/status/2129028324949201021
    published: 2026-12-05T01:41:22+00:00
tweet:
  author: SemiAnalysis
  handle: SemiAnalysis_
  text: "BREAKING NEWS🚨: In less than 10 days, Amazon has improved its Trainium3 UltraServer performance by up to 1.8x 🚀 and now delivers better perf per dollar than even the GB300 NVL72, B300, and MI355, thanks to its wide EP-based approach for external customers. (1/3)🧵 https://t.co/9Hy8lAGS1t"
  url: https://x.com/SemiAnalysis_/status/2129028323325935668
---

반도체 분석 회사 세미애널리시스(SemiAnalysis)가 아마존 AI 칩 서버 '트레이니엄3 울트라서버(Trainium3 UltraServer)'의 추론 성능이 열흘도 안 돼 최대 1.8배 올랐다고 12월 5일 밝혔어요. 칩을 바꾼 게 아니라 같은 하드웨어에서 소프트웨어만 고친 결과예요. 이제 달러당 성능에서 엔비디아 GB300 NVL72·B300과 AMD MI355보다 앞선다고 했어요.

11월 27일 세미애널리시스는 자사 추론 측정판 인퍼런스X(InferenceX)의 에이전트 시나리오에서 트레이니엄3가 GB300보다 달러당 성능이 2.28배 좋았다고 했는데요(카드: 2026-11-27-1616-trainium3-agentx-228x). 이번엔 아마존이 공식 '미리보기' 제출본을 다시 냈고, 비교 대상도 엔비디아·AMD 주력 제품 셋으로 넓어졌어요.

비결로는 '아주 넓은 전문가 병렬화(expert parallelism)'를 꼽았어요. 요즘 큰 모델은 질문마다 일부 '전문가' 부분만 깨워 쓰는 구조(MoE)인데, 이 전문가 가중치를 많은 칩에 넓게 흩어 놓아 칩마다 읽어야 할 메모리를 줄이는 방식이에요. 아마존 칩 전용 프로그래밍 언어(NKI)로 짠 연산도 더 다듬었다고 해요. 다만 미리보기 제출이고, 아마존 외부 고객용 설정 기준이에요. 세미애널리시스는 다른 작업에서도 트레이니엄 성능이 어떨지 보겠다고 했어요.
