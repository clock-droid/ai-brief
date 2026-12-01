---
title: "아크 연구소, 세포 80만 개로 '가상 세포' 인과 모델 실험"
date: 2026-12-01T12:00:00+09:00
category: science
sources:
  - name: X (@arcinstitute)
    url: https://x.com/arcinstitute/status/2127558124236386326
    published: 2026-12-01T00:19:19+00:00
  - name: X (@arcinstitute) — 결과 요약
    url: https://x.com/arcinstitute/status/2127558128262918505
    published: 2026-12-01T00:19:20+00:00
tweet:
  author: Arc Institute
  handle: arcinstitute
  text: "A model trained on observational data predicts which genes respond to perturbations, but not how expression changes. Fine-tuning the network with 5 interventions improved response predictions, while larger screens improved predictions of gene-specific effects. https://t.co/e48CjuqXX6"
  url: https://x.com/arcinstitute/status/2127558128262918505
---

미국 비영리 연구소 아크 연구소(Arc Institute)가 세포를 '그냥 관찰한 데이터'와 '유전자를 일부러 건드린 실험 데이터'가 AI 세포 모델에서 서로 다른 역할을 한다는 사전 공개 논문(preprint)을 냈어요. 관찰 데이터만으로 학습한 모델은 어떤 유전자가 반응할지는 맞혔지만, 발현이 얼마나 어떻게 바뀔지는 맞히지 못했다는 게 핵심 결과예요.

연구팀이 만든 CMC-VAE는 세포 하나하나의 RNA와 단백질을 함께 잰 자료 80만 건 이상으로 학습한 딥러닝 모델이에요. 알려진 면역 세포의 작동 방식을 다시 찾아냈고, 전사체와 단백질 사이의 관계를 듬성듬성한 지도로 그려 냈다고 해요. 여기에 유전자를 건드린 실험 결과를 단 5개만 더해 미세조정하자 반응 예측이 좋아졌고, 실험 규모를 키우면 유전자별 효과 예측이 나아졌다고 연구소는 밝혔어요.

AI 업계와 연구소들은 세포의 반응을 컴퓨터로 미리 돌려 보는 '가상 세포(virtual cell)'를 목표로 삼고 있는데요. 아크 연구소는 이번 결과가 두 종류의 데이터를 어떻게 섞어야 인과관계를 담은 가상 세포를 만들 수 있는지 알려 준다고 봤어요. 다만 동료 검토 전 논문이고, 결과는 세포 자료로 한 계산 실험이에요. 연구소의 X 요약 기준으로 썼어요.
