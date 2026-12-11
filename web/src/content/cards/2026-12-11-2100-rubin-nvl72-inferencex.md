---
title: "엔비디아 루빈, 5주 만에 성능 1.89배…GB300 추월"
date: 2026-12-11T21:00:00+09:00
category: infra
sources:
  - name: X (@SemiAnalysis_)
    url: https://x.com/SemiAnalysis_/status/2131222567939707105
    published: 2026-12-11T03:00:31+00:00
  - name: SemiAnalysis InferenceX — Muse Spark Open 대시보드
    url: https://inferencex.semianalysis.com/infx/inference/muse-spark-open
  - name: X (@Meta_Engineers)
    url: https://x.com/Meta_Engineers/status/2131071445421736132
    published: 2026-12-10T17:00:00+00:00
tweet:
  author: SemiAnalysis
  handle: SemiAnalysis_
  text: "BREAKING NEWS: In just 5 weeks, NVIDIA improved their Rubin NVL72 performance by 1.89x and is now beating even GB300 NVL72 on Meta’s Muse Spark 816B model on performance per dollar for agentic inferencing by up to 2.2x. (1/3)🧵 https://t.co/Q1J6rezWyD"
  url: https://x.com/SemiAnalysis_/status/2131222567939707105
---

엔비디아(NVIDIA)의 차세대 랙 '루빈(Rubin) NVL72'가 5주 만에 소프트웨어 최적화로 성능을 1.89배 끌어올렸다고 반도체 분석사 세미애널리시스(SemiAnalysis)가 12월 11일 밝혔어요. 이제 메타의 816B(8,160억 매개변수) 모델 '뮤즈 스파크(Muse Spark)'로 에이전트 작업을 돌릴 때, 달러당 성능에서 현행 최상위 랙인 GB300 NVL72보다 최대 2.2배 앞선다고.

**인퍼런스X가 뭐야?**

세미애널리시스가 운영하는 추론 성능 비교판이에요. 같은 모델을 칩·랙마다 돌려서 초당 처리 토큰 수와 비용을 나란히 보여 주는데요. 새 칩은 처음엔 소프트웨어가 덜 다듬어져 제 성능을 못 내는 경우가 많아, 몇 주 사이 숫자가 크게 바뀌기도 해요. 이번 수치도 정식 등록 전 '프리뷰' 제출이에요.

**어떻게 빨라졌나?**

세미애널리시스에 따르면 이번 제출엔 엔비디아의 추론 서버 다이나모(Dynamo)와 TRT-LLM, 대화 기록 캐시(KV 캐시)를 기계 사이에 옮기는 무니케이크(Mooncake), 입력 처리와 답 생성을 다른 GPU에 나눠 맡기는 'PD 분리' 같은 기법이 들어갔어요. 세미애널리시스는 엔비디아가 강한 이유 중 하나가 이런 개발자 생태계라고 짚었어요.

같은 날 메타 엔지니어링 계정은 첫 베라 루빈 NVL72 랙이 실제 서비스에 들어갔고, 엔비디아와 함께 파이토치(PyTorch)를 루빈에 맞게 최적화했다고 밝혔어요.

다만 '최대 2.2배'는 특정 모델·작업에서 가장 유리한 설정의 값이고, 프리뷰 결과라 정식 저장소에 올라간 뒤 다시 확인할 필요가 있어요.
