---
title: "구글, 텐서플로 신기능 개발 중단…\"버그만 고친다\""
date: 2026-12-12T03:00:00+09:00
category: tech
sources:
  - name: The Register — Pour one out for TensorFlow as Google stops working on its groundbreaking ML library
    url: https://www.theregister.com/ai-and-ml/2026/12/10/pour-one-out-for-tensorflow-as-google-stops-working-on-its-groundbreaking-ml-library/5315937
    published: 2026-12-10T23:26:00+00:00
  - name: Techmeme
    url: https://www.techmeme.com/261211/p13#a261211p13
---

구글이 딥러닝 붐을 연 머신러닝 라이브러리 텐서플로(TensorFlow)에 더는 새 기능을 넣지 않기로 했어요. 12월 9일 낸 2.22 버전과 함께 '유지보수 모드'에 들어간다고 밝힌 것. 구글 엔지니어 로드니 위처(Rodney Witcher)는 발표 글에서 이번과 앞으로의 버전은 "치명적 버그 수정과 의존성 업데이트에만" 자원을 쓴다고 했어요.

텐서플로는 2015년 11월 제프 딘(Jeff Dean) 등이 공개했어요. 계산 순서를 그래프로 미리 짜 두고 휴대폰부터 데이터센터까지 같은 방식으로 돌리게 한 설계였는데요. 1년 뒤 페이스북(현 메타)이 만든 파이토치(PyTorch)가 코드를 실행하면서 바로 그래프를 만드는 방식으로 연구자들을 끌어갔어요. 구글이 2019년 같은 방식을 기본값으로 바꿨지만 이미 늦었다는 게 더 레지스터의 평가예요. 올해 1월엔 허깅페이스(Hugging Face)가 트랜스포머 라이브러리에서 텐서플로 지원을 뺐어요.

구글은 새 AI 개발엔 케라스 3(Keras 3)과 잭스(JAX)를 쓰거나, 파이토치 코드를 구글 TPU에서 돌리는 토치TPU(TorchTPU)를 쓰라고 권했어요. 텐서플로 라이트 사용자는 라이트RT(LiteRT)로 옮기라고. 이미 돌아가는 서비스를 위해 보안·버그 수정은 계속하지만, 언제까지 할지는 밝히지 않았어요.
