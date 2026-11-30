---
title: "도어대시, LLM 검색비 98% 줄이고 정확도 유지"
date: 2026-12-01T09:00:00+09:00
category: agents
sources:
  - name: DoorDash Engineering — How DoorDash reduced LLM search costs by 98% without losing accuracy
    url: https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/
  - name: GeekNews
    url: https://news.hada.io/topic?id=38152
    published: 2026-11-30T22:10:07+00:00
---

미국 배달 플랫폼 도어대시(DoorDash)가 AI 모델의 웹 검색 비용을 98% 넘게 줄이면서도 정확도는 거의 그대로 지켰다고 엔지니어링 블로그에서 밝혔어요. 비결은 모델 회사가 붙여 주는 '내장 검색'을 쓰지 않고, 검색을 따로 떼어 내 직접 관리한 것이에요.

**뭘 떼어 냈다는 거야?**

요즘 AI 모델은 답하기 전에 웹을 찾아보는 검색 기능을 기본으로 달고 나와요. 편하지만 모델을 바꾸면 검색도 같이 바뀌고, 두 에이전트가 같은 질문을 하면 검색값을 두 번 내고, 질문마다 비용이 얼마 들었는지 보기 어려웠다고 해요. 도어대시는 '분리형 검색 근거(Decoupled Search Grounding, DSG)'라는 관문을 만들었어요. 모델은 이 관문에 도구로 검색을 요청하고, 관문이 검색 업체(Serper·BrightData·Exa 등)를 고르고, 실패하면 다음 업체로 넘기고, 같은 질문이나 뜻이 비슷한 질문은 저장해 둔 결과를 재사용하는 식이에요.

**얼마나 아꼈어?**

실제 업무인 상품 검색어 의도 파악 7,988건에서 제미나이 플래시와 DSG+Serper 조합은 93.90%로 내장 검색(93.40%)과 비슷했고, 검색 비용은 98% 넘게 줄었어요. 저장 결과가 쌓여 재사용률이 6.2%에서 99.4%까지 오르자 평균 응답 시간은 68% 줄었다고. 다만 이 비용은 검색 업체 요금만 센 것이고 모델 사용료는 빠져 있어요. 최신 정보가 중요한 질문(FreshQA)에서는 다섯 모델 모두 내장 검색이 더 정확했고, 도어대시도 그런 경우엔 내장 검색이 여전히 낫다고 인정했어요.
