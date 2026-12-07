---
title: "베이커 연구실 NA-MPNN, 네이처 메서드 게재…DNA·RNA까지 다루는 AI"
date: 2026-12-08T00:00:00+09:00
category: science
sources:
  - name: Nature Methods — Nucleic acid sequence design and protein–DNA specificity prediction with NA-MPNN
    url: https://www.nature.com/articles/s41592-026-03313-5
    published: 2026-12-07T11:27:25+00:00
  - name: bioRxiv — RNA sequence design and protein–DNA specificity prediction with NA-MPNN (2025년 10월 사전 공개본)
    url: https://www.biorxiv.org/content/10.1101/2025.10.03.679414.full.pdf
  - name: GitHub — baker-laboratory/NA-MPNN
    url: https://github.com/baker-laboratory/NA-MPNN
---

2024년 노벨 화학상을 받은 데이비드 베이커(David Baker) 연구실의 AI 모델 'NA-MPNN'이 12월 7일 학술지 네이처 메서드(Nature Methods)에 실렸어요. 단백질뿐 아니라 DNA·RNA 같은 핵산까지 한 모델에서 다루는 딥러닝 도구로, 2025년 10월 사전 공개본이 나온 뒤 정식 논문이 된 거예요.

예전 도구들은 대개 단백질 쪽에 집중했는데요. NA-MPNN은 단백질·DNA·RNA를 하나의 그래프로 묶어 다루고, 쓰임새별로 두 모델을 따로 학습시켰어요. 하나는 원하는 3차원 모양에 맞는 핵산 서열을 제안하고, 다른 하나는 어떤 단백질이 어떤 DNA에 얼마나 골라 붙는지(특이성)를 예측해요. 연구진은 RNA 서열 설계와 단백질–DNA 특이성 예측 두 과제에서 기존 방법보다 나았다고 밝혔어요. 코드는 깃허브에 공개돼 있어요.

다만 이번 실행에서는 네이처 메서드 본문이 로그인 벽에 막혀 사전 공개본과 공개 저장소 기준으로 확인했고, 결과는 컴퓨터 예측 성능 비교 단계예요.
