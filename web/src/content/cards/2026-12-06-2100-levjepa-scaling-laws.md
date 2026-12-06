---
title: "비디오 JEPA 스케일링 법칙 \"데이터보다 모델 크기\""
date: 2026-12-06T21:00:00+09:00
category: models
sources:
  - name: arXiv — Scaling Laws for End-to-End LeVJEPA Pretraining (2612.06223)
    url: https://arxiv.org/abs/2612.06223
    published: 2026-12-03T00:00:00+00:00
  - name: X (@askalphaxiv)
    url: https://x.com/askalphaxiv/status/2129425067302178844
    published: 2026-12-06T03:57:53+00:00
  - name: arXiv — LeJEPA (2511.08544, 배경)
    url: https://arxiv.org/abs/2511.08544
tweet:
  author: alphaXiv
  handle: askalphaxiv
  text: "This new research suggests that JEPA models might follow a very different scaling law from LLMs, where increasing model size could be much more important than increasing training data. This paper study LeVJEPA, which a video-based JEPA that learns by matching representations of… pic.twitter.com/AIUyZvhEsg"
  url: https://x.com/askalphaxiv/status/2129425067302178844
---

영상으로 배우는 JEPA 모델은 언어 모델과 다른 '키우는 법칙'을 따를 수 있다는 논문이 나왔어요. 계산을 더 쓸 수 있다면 데이터보다 모델 크기를 키우는 데 더 많이 쓰는 편이 낫다는 결론이에요. 12월 3일 arXiv에 올라왔고, 논문 공유 사이트 알파카이브(alphaXiv)가 6일 소개하며 퍼졌어요.

**JEPA가 뭐야?**

JEPA(Joint-Embedding Predictive Architecture)는 얀 르쿤(Yann LeCun)이 밀어 온 학습 방식이에요. 언어 모델이 다음 글자를, 영상 생성 모델이 다음 화면의 픽셀을 맞히는 것과 달리, JEPA는 입력을 압축한 '표현' 공간에서 예측해요. 같은 영상의 서로 다른 장면을 보여 주고 둘의 표현이 맞아떨어지게 배우는 식이에요. 이번에 다룬 LeVJEPA는 랜들 발레스트리에로(Randall Balestriero)와 르쿤이 2025년 11월 낸 LeJEPA 학습 방식을 영상에 적용한 모델이에요.

**뭘 찾았어?**

연구진은 인코더를 550만 개에서 10억 1,000만 개 매개변수까지 여러 크기로 만들어 약 17만 시간 분량의 영상으로 학습시키고, 크기·데이터·성능의 관계를 식으로 맞췄어요. 같은 데이터를 여러 번 도는 경우와, 늘 새 데이터를 보는 경우 두 가지 법칙을 따로 구했는데요. 새 데이터 쪽에서는 계산 최적의 데이터 양이 모델 크기의 제곱근 정도로만 늘어났다고. 언어 모델의 '친칠라' 법칙에서는 모델과 데이터를 거의 같은 비율로 늘리는 게 최적인데, 그보다 훨씬 데이터를 덜 먹는 셈이에요. 알파카이브에 따르면 이 법칙은 학습하지 않은 손실값을 평균 오차 1.3%로 맞혔고, 손실이 낮을수록 이미지 인식·영상 이해·로봇 조작 성능도 좋아졌어요.

**어디까지 믿어도 돼?**

모델이 10억 개 매개변수 수준까지라 언어 모델 법칙이 검증된 규모보다 훨씬 작아요. 한 모델 계열, 한 종류의 데이터(영상)에서 얻은 결과이고, 손실과 실제 성능의 관계도 상관관계로 보인 것이에요. 더 큰 규모에서 같은 기울기가 유지되는지가 다음 확인거리예요.
