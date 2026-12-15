---
title: "형광 채널 하나에 표지 여러 개…딥러닝이 갈라 보는 '세마플렉스'"
date: 2026-12-16T06:00:00+09:00
category: science
sources:
  - name: Nature Methods — Generative semantic multiplexing (SemaPlex) for accessible and scalable multiplexed fluorescence imaging
    url: https://www.nature.com/articles/s41592-026-03343-z
    published: 2026-12-15T17:27:50+00:00
  - name: bioRxiv — SemaPlex 프리프린트 (Gunawan 외, UNSW 시드니)
    url: https://www.biorxiv.org/content/10.1101/2025.09.15.676186v1
    published: 2025-09-18
  - name: PMC — A flexible open-source processing workflow for multiplexed fluorescence imaging based on cycles (배경)
    url: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10799232/
---

형광 현미경의 채널 하나에 여러 표지를 한꺼번에 담고, 딥러닝으로 다시 갈라내는 방법 '세마플렉스(SemaPlex)'가 12월 15일 학술지 네이처 메서즈(Nature Methods)에 실렸어요. 호주 UNSW 시드니 존 록(John Lock) 연구팀의 연구로, 흔한 형광 현미경으로 한 번에 볼 수 있는 단백질 표지 수를 몇 배로 늘리는 게 목표예요.

세포 속 여러 단백질을 동시에 보려면 색이 다른 형광 표지를 붙이는데, 현미경의 색 채널 수만큼만 표지를 볼 수 있었어요. 더 보려면 염색과 촬영을 여러 차례 되풀이하는 순환 방식을 써야 했던 것. 세마플렉스는 표지마다 세포 안에서 보이는 모양·위치가 다르다는 점(의미 정보)을 이용해요. 학습된 생성형 딥러닝 모델이 한 채널에 섞인 신호를 표지별 영상으로 나누고, 나눈 영상을 다시 합쳐 원래 섞인 영상과 견주는 방식으로 스스로 오류를 잡아요.

프리프린트 기준으로 연구팀은 한 채널에 2~8개 표지를 인위적으로 섞어 분리하는 실험을 했고, 실제 염색에선 채널 4개로 표지 10개를 봤어요. 이렇게 얻은 영상으로 세포 주기와 세포 분열의 흐름을 단일 세포 수준에서 재구성했다고 해요. 다만 2~8개 분리는 인위적으로 섞은 자료로 시험한 것이고, 네이처 메서즈 최종본(유료)은 열어 보지 못해 공개된 프리프린트와 학술지 요약 기준이에요.
