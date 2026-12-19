---
title: "日 국책 AI 첫 모델 2종, GPT-OSS·큐원3 소폭 앞서"
date: 2026-12-19T12:00:00+09:00
category: models
sources:
  - name: AI타임스 — 일본, 독자 AI 개발 첫 성과...오픈AI 'GPT-OSS'·알리바바 '큐원3' 앞서
    url: https://www.aitimes.com/news/articleView.html?idxno=218634
    published: 2026-12-19T01:51:57+00:00
  - name: Tom's Hardware — Nvidia and Japan's Noetra consortium to build 140MW Rubin AI factory with 27,500 GPUs
    url: https://www.tomshardware.com/pc-components/gpus/nvidia-and-japans-noetra-consortium-to-build-140mw-rubin-ai-factory-with-27500-gpus
figure:
  src: https://cdn.aitimes.com/news/photo/202612/218634_223320_4919.jpg
  alt: "벤치마크 8개와 종합 점수 막대그래프. 노란 막대가 노에트라-226B이고 GPT-OSS-120B, 큐원3, 젬마 4, GLM-5.3, 키미 K3와 나란히 비교됨"
  caption: "노에트라-226B(노랑)의 종합 점수 0.63은 GPT-OSS-120B(0.60)·큐원3(0.59)보다 높고 키미 K3(0.75)·GLM-5.3(0.71)보다 낮음"
  credit: 노에트라
  url: https://www.aitimes.com/news/articleView.html?idxno=218634
  width: 1280
  height: 1063
---

일본 정부가 돈을 대는 독자 AI 개발 사업에서 첫 대형언어모델 두 개가 나왔어요. 소니·소프트뱅크·NEC·혼다 등 일본 기업 44곳이 출자한 노에트라(Noetra)가 12월 18일, 경제산업성과 신에너지·산업기술종합개발기구(NEDO)의 '프론티어(FRONTia)' 프로젝트 첫 성과로 공개했다고 AI타임스가 전했어요. 7월에 본격 개발을 시작한 지 5개월 만이에요.

**어떤 모델이야?**

둘 다 남의 모델 가중치를 빌리지 않고 처음부터 학습했어요. '노에트라-110B'는 구글 젬마 3의 구조를 바탕으로 설계해 일본어·영어·코드 14조 토큰으로 사전학습한 밀집형(Dense) 모델이에요. 1100억 개 매개변수를 매번 모두 쓰는 방식이라 추가 학습이 쉽다고. '노에트라-226B-A20B'는 전체 2260억 개 중 입력마다 약 200억 개만 켜는 전문가 혼합(MoE) 구조로, 외부 도구를 쓰는 에이전트 능력에 강점이 있다는 설명이에요.

**얼마나 잘해?**

첫해 목표는 사업 시작 때 일본 기업이 가장 많이 쓰던 오픈 모델을 넘는 것이었는데요. 노에트라가 일본어·영어 지시 수행, 지식·추론, 안전성, 에이전트 등 8개 지표를 합친 자체 평가에서 226B는 0.63점, 110B는 0.61점으로 오픈AI GPT-OSS-120B(0.60점)와 알리바바 큐원3-235B 싱킹(0.59점)을 조금 웃돌았어요. 다만 중국 문샷AI 키미 K3(0.75점), 지푸AI GLM-5.3(0.71점)에는 못 미쳤고, 과학 추론 시험 GPQA 다이아몬드에선 GPT-OSS·큐원3보다도 낮았어요. 공개된 그래프에선 구글 젬마 4 31B(0.64점)도 226B와 비슷한 자리예요.

가중치는 일본 안의 기업·기관이 신청·심사를 거쳐 무료로 받아 쓸 수 있지만, 당분간 비상업 용도로만 허용돼요. 이 사업의 최종 목표는 로봇·피지컬 AI용 일본산 멀티모달 모델이고, 엔비디아와 루빈 GPU 2만7500개 규모의 140MW 'AI 팩토리'도 짓기로 했어요. 점수는 모두 노에트라 자체 평가라, 22일 경제산업성·NEDO 성과 보고회에서 더 자세한 내용이 나올 예정이에요.
