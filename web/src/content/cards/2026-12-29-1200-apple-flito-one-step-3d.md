---
title: "애플 FLiTo, 사진 한 장→3D 물체 맥에서 3.2초"
date: 2026-12-29T12:00:00+09:00
category: models
sources:
  - name: Hugging Face — apple/FLiTo
    url: https://huggingface.co/apple/FLiTo
  - name: "arXiv — FLiTo: Fast High-Fidelity 3D Generation via Image Supervision"
    url: https://arxiv.org/abs/2612.29504
  - name: GeekNews — FLiTo
    url: https://news.hada.io/topic?id=39903
    published: 2026-12-29T00:10:02+00:00
---

애플(Apple)이 사진 한 장으로 3D 물체를 한 번의 생성 단계로 만드는 모델 'FLiTo'를 허깅페이스에 공개했어요. 같은 품질을 내던 이전 모델 LiTo는 25단계를 거쳐 M5 맥스 맥에서 물체 하나에 188초가 걸렸는데, FLiTo는 3.2초예요. 약 59배 빨라진 것. 엔비디아 B200에선 5.1초에서 0.2초로 줄었어요(애플이 Objaverse 물체 50개로 잰 평균, 배경 제거·저장 시간 제외).

방법은 '지식 증류'예요. 여러 단계를 거쳐 답을 내는 큰 모델(교사)의 결과를 작은 모델(학생)이 한 번에 흉내 내도록 가르치는 기술인데요. FLiTo는 물체의 모양과 겉모습을 담은 토큰을 한 번에 예측하고, LiTo 디코더가 이를 보는 각도에 따라 색이 달라지는 3D 가우시안이나 메시로 되살려요. 결과는 3D 편집 도구용 GLB 파일로 내보낼 수 있어요.

애플은 1단계 모델과 4단계 모델 두 개, 원래 LiTo 가중치와 학습 설정까지 함께 풀었어요. 애플 실리콘 맥(macOS 14 이상)에선 MLX 기반 데모를, 엔비디아 GPU 리눅스에선 데모와 학습을 돌릴 수 있어요. 다만 애플 머신러닝 연구 라이선스라 비상업적 연구에만 쓸 수 있고, 제품·상업 서비스엔 쓸 수 없어요. 속도 수치도 애플 자체 측정이에요.
