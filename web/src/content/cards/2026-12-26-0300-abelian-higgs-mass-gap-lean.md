---
title: "AI로 짠 증명, 3차원 '광자 질량 간극' 첫 Lean 검증"
date: 2026-12-26T03:00:00+09:00
category: science
post: 2026-12-26-0300-abelian-higgs-mass-gap-explainer
sources:
  - name: GitHub — marikgoldstein/qed3-mass-gap (Goldstein·Guevara)
    url: https://github.com/marikgoldstein/qed3-mass-gap
  - name: 논문 — The mass gap of the three-dimensional abelian Higgs model
    url: https://github.com/marikgoldstein/qed3-mass-gap/blob/main/paper/mass_gap_abelian_higgs_3d.pdf
  - name: Wikipedia — Mass gap
    url: https://en.wikipedia.org/wiki/Mass_gap
  - name: Wikipedia — Higgs mechanism
    url: https://en.wikipedia.org/wiki/Higgs_mechanism
  - name: Quanta Magazine — AI Comes for Quantum Field Theory, Partially Solving Yang-Mills Millennium Problem
    url: https://www.quantamagazine.org/ai-comes-for-quantum-field-theory-partially-solving-yang-mills-millennium-problem-20261209/
    published: 2026-12-09T17:05:25+00:00
---

마릭 골드스타인(Marik Goldstein)과 알프레도 게바라(Alfredo Guevara)가 3차원 '아벨 힉스 모형'이라는 양자장론에 질량 간극이 있다는 증명을 내고, 이를 증명 검사 언어 Lean으로 가정 없이 검사했다고 공개했어요. 주요 논증은 클로드 오퍼스 5.5와 페이블 5.2 에이전트를 묶어 돌려 짰고, 형식화에는 클로드·제미나이·아스트라 등을 썼다고 밝혔어요. 다만 밀레니엄 문제인 양-밀스 질량 간극과는 다른, 더 단순한 모형이에요.

**질량 간극이 뭐야?**

양자장에서 아무것도 없는 바닥 상태(진공)와 그 위 첫 들뜬 상태 사이에 에너지 틈이 있다는 뜻이에요. 틈이 있으면 그 장이 만드는 입자는 최소 질량을 갖고, 멀리 떨어진 곳끼리의 상관은 거리에 따라 빠르게 사라져요. 아벨 힉스 모형은 전하를 띤 스칼라 장과 전자기장이 얽힌 모형인데요. 힉스 메커니즘에 따라 원래 질량이 없던 광자가 질량을 얻는다고 예상돼 왔어요. 초전도체 속에서 전자기장이 질량을 가진 것처럼 행동하는 현상과 같은 원리인 것.

**이번엔 뭐가 달라졌어?**

예전엔 발라반(Bałaban)·브리지스(Brydges)·임브리(Imbrie)·재프(Jaffe)가 1984년 격자 간격이 1로 고정된 경우에만 질량 간극을 증명했어요. 이번 68쪽 논문은 격자를 무한히 넓힌 뒤 간격을 0으로 줄인 연속 극한에서도 간극이 남고, 그 이론이 빈 이론이나 자유장(상호작용 없는 장)이 아니라는 것까지 보였다고 주장해요. Lean 코드는 396개 파일, 약 19만 4,300줄이고 미완성 표시(sorry) 없이 표준 공리 세 개만 썼다고. 발라반 등의 옛 추정 두 개도 코드 안에서 다시 증명했어요.

**어디까지 믿어도 돼?**

증명은 결합 상수가 작은 구간에서만 성립하고, 연속 극한이 하나뿐인지와 간극의 크기는 다루지 않았다고 저자들이 직접 적었어요. 이 극한이 표준 아벨 힉스 작용과 정말 같은지도 증명하지 못했고 격자 시뮬레이션으로만 맞춰 봤다고 해요. 전문가 검토나 학술지 심사는 아직이에요.
