---
title: "엔비디아, 경쟁자 세레브라스와 추론 협력…주가 20%↑"
date: 2026-12-02T03:00:00+09:00
category: infra
sources:
  - name: Investing.com — Cerebras soars 22% on multiyear AI inference deal with Nvidia
    url: https://www.investing.com/news/stock-market-news/cerebras-soars-22-on-multiyear-ai-inference-deal-with-nvidia-5058106
    published: 2026-12-01T11:41:00+00:00
  - name: MarketWatch — Cerebras's stock soars toward best day ever following Nvidia partnership
    url: https://www.marketwatch.com/story/cerebrass-stock-soars-toward-best-day-ever-following-nvidia-partnership-96e0d121
    published: 2026-12-01T15:24:00+00:00
  - name: Cerebras — Cerebras launches disaggregated inference (배경)
    url: https://cerebras.ai/blog/cerebras-launches-disaggregated-inference
---

엔비디아가 AI 칩 경쟁사 세레브라스(Cerebras)와 다년 추론 협력을 맺었어요. 한 데이터센터 안에서 엔비디아 GPU가 질문을 읽고, 세레브라스 칩이 답을 써 내려가도록 일을 나누는 설계예요. 12월 1일 발표 뒤 세레브라스 주가는 장 전 22% 가까이 뛰었어요.

**왜 일을 나눠?**

AI가 답을 낼 때는 두 단계가 있어요. 긴 질문·문서를 한꺼번에 읽어 들이는 단계와, 답을 한 토큰씩 이어 쓰는 단계인데요. 앞은 계산량이 많아 GPU가 잘하고, 뒤는 메모리에서 데이터를 얼마나 빨리 꺼내느냐가 속도를 정해 웨이퍼 한 장을 통째로 칩으로 쓰는 세레브라스가 강하다는 게 세레브라스의 설명이에요. 이렇게 둘을 떼어 돌리는 걸 '분리형 추론(disaggregated inference)'이라고 불러요. 세레브라스는 11월 17일 이 방식을 상용화하면서 GPU 쪽 짝으로 AMD를 먼저 내세웠는데, 2주 만에 엔비디아와도 손잡은 것.

**구체적으로는?**

첫 구성은 엔비디아 GB300 NVL72가 읽기, 세레브라스 CS-3가 쓰기를 맡고, 엔비디아의 공개 소프트웨어 다이너모(Dynamo)가 둘 사이 작업을 배분해요. 2027년엔 엔비디아 베라 루빈과 세레브라스 CS-4·CS-5로 넓힌다고. 엔비디아 이언 벅(Ian Buck) 부사장은 이 조합이 "긴 문맥을 아주 짧은 지연으로" 처리해 에이전트 서비스 시장을 넓힌다고 했어요.

다만 "메가와트당 처리량이 높다"는 성능 주장은 두 회사 발표일 뿐 수치나 제3자 측정은 아직 없어요. 마켓워치는 세레브라스 주가가 이번 급등 뒤에도 상장 가격보다 한참 아래라고 전했어요.
