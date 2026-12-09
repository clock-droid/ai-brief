---
title: "메타, 뇌파·fMRI 등 5종 읽는 '범용 뇌 모델' 공개"
date: 2026-12-10T09:00:00+09:00
category: science
tweet:
  author: Jean-Rémi King
  handle: JeanRemiKing
  text: "We're very happy to release Universal Brain Model 🧠 A single foundation model to scale with human brain activity: trained on >100k hours of EEG, MEG, intracranial, fMRI & fNIRS recordings, it ranks first on every device of NeuralBench."
  url: https://x.com/JeanRemiKing/status/2130621090518974743
sources:
  - name: X (@JeanRemiKing)
    url: https://x.com/JeanRemiKing/status/2130621090518974743
    published: 2026-12-09T11:10:00+00:00
  - name: GitHub — facebookresearch/universal-brain
    url: https://github.com/facebookresearch/universal-brain
  - name: "CellCog — Meta Universal Brain Model: One AI, Five Brain Devices"
    url: https://cellcog.ai/blog/meta-universal-brain-model/
  - name: Meta AI — NeuralBench (배경)
    url: https://ai.meta.com/research/publications/neuralbench-a-unifying-framework-to-benchmark-neuroai-models/
---

메타(Meta) 기초 AI 연구소(FAIR)의 장레미 킹(Jean-Rémi King) 연구팀이 12월 9일, 서로 다른 다섯 가지 뇌 측정 장비의 신호를 하나의 모델로 읽는 '범용 뇌 모델(Universal Brain Model)'을 공개했어요. 킹은 X에서 이 모델이 뇌 AI 평가 묶음 뉴럴벤치(NeuralBench)의 모든 장비 부문에서 1위를 했다고 밝혔어요.

**뭐가 새로워?**

뇌 신호는 장비마다 생김새가 달라요. 두피에 붙이는 뇌파(EEG), 자기장을 재는 뇌자도(MEG), 수술 중 뇌에 직접 대는 두개내 뇌파(iEEG), 혈류를 찍는 fMRI, 빛으로 혈류를 재는 fNIRS인데요. 예전엔 장비·과제마다 모델을 따로 만들었고, 메타가 5월 내놓은 뉴럴벤치 첫 결과에서는 뇌파 '기초 모델'이 과제 전용 모델보다 조금 나은 정도였어요. 이번 모델은 장비별 입력층만 따로 두고 하나의 트랜스포머 인코더로 묶었고, 공개된 기록 11만 3,000시간으로 사전학습했어요. 신호 일부를 가리고 맞히게 하면서, 그 사람이 보거나 들은 글·소리·그림의 특징까지 예측하게 했다고.

**얼마나 잘해?**

새 뉴럴벤치는 장비 5종에 걸친 74개 과제에서 기존 모델 60개와 견줬어요. CellCog 정리에 따르면 MEG로 타이핑한 글자 맞히기 71%(전용 모델 63%), 수면 단계 판정 79%(69%), 처음 보는 환자의 발작 감지 75%(전용 검출기 60~63%)였고, 뇌·컴퓨터 연결(BCI) 동작 해독에서는 1위가 아니었어요.

다만 최고 점수를 낸 3억 800만 매개변수 '라지' 모델은 "곧 공개" 상태예요. 지금 허깅페이스에 올라온 8,500만 매개변수 이하 네 가지는 학습 데이터 일부로만 만든 0.1판이고, 가중치는 비상업 용도(CC BY-NC 4.0)로만 쓸 수 있어요. 점수는 메타 자체 측정이에요.
