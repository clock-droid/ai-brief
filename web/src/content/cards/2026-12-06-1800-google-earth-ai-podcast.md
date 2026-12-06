---
title: "구글 \"지구에 묻는 AI\", 나이지리아 774개 구 굶주림 추정"
date: 2026-12-06T18:00:00+09:00
category: science
post: 2026-12-06-1800-google-earth-ai-podcast-summary
sources:
  - name: 유튜브 — Google Research (Answering Planet-Scale Questions with Google Earth AI)
    url: https://www.youtube.com/watch?v=ANZAzSXMeRs
    published: 2026-12-04T16:00:13+00:00
  - name: Google Research — Planetary Prediction Engine (배경)
    url: https://research.google/blog/planetary-prediction-engine-automating-global-models-via-earth-ai/
    published: 2026-08-27T00:00:00+00:00
---

구글 리서치가 12월 4일 공개한 팟캐스트에서 '어스 AI(Earth AI)'를 만드는 연구자 둘이, 위성·지도·인구 데이터를 엮어 "지구에 질문하는" 에이전트가 어디까지 왔는지 설명했어요. 구글 디스팅귀시드 엔지니어 슈라비야 셰티(Shravya Shetty)는 나이지리아의 주(州) 단위 식량 설문을 774개 지역구 단위로 쪼개 추정하는 일을 연구 과제로 미뤄 두려다, 시험 삼아 물어봤더니 몇 분 만에 쓸 만한 답이 나왔다고 했어요.

**어스 AI가 뭐야?**

구글이 그동안 따로 만들어 온 홍수 예보, 날씨 예측, 위성 영상 모델, 인구 동태 모델과 구글 지도·어스 엔진(Earth Engine)·데이터 커먼스(Data Commons) 자료를 한 에이전트로 묶은 거예요. 질문을 받으면 계획을 세우고, 필요한 데이터를 골라 합치고, 추론한 뒤 스스로 검증하는 순서로 움직인다고. 미래를 묻는 질문이면 그 안의 '행성 예측 엔진(Planetary Prediction Engine)'이 데이터를 모아 작은 예측 모델을 여러 개 직접 학습시키고, 가장 나은 것을 골라요. 예전엔 데이터 과학자가 몇 주씩 데이터를 찾고 다듬어야 했던 일이에요.

**얼마나 잘 맞아?**

구글이 8월 공개한 논문 기준으로, 나이지리아 식량 지표 세분화에서 설명력(R²) 66.1%로 기존 방식 31.5%의 두 배를 넘었고, 2026년 콩고 에볼라 유행 때 새로 번질 보건 구역을 맞힌 비율은 83.3%로 기존 모델(약 73%)보다 높았다고 해요. 다만 두 결과 모두 구글 자체 평가예요. 연구진도 팟캐스트에서 자료가 촘촘한 샌프란시스코와 달리 나이지리아 같은 곳은 모델이 더 많이 짐작해야 해서, 잘게 쪼갤수록 오차가 쌓일 수 있다고 인정했어요. 지금은 내부 연구 에이전트로 일부 시험 파트너만 쓰고, 앞으로 구글 어스와 제미나이 엔터프라이즈로 내놓을 계획이라고 밝혔어요.
