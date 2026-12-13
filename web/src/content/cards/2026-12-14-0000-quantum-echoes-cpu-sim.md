---
title: "구글 '양자 메아리' 65큐비트, CPU 4스레드로 재현"
date: 2026-12-14T00:00:00+09:00
category: frontier
sources:
  - name: Quantum Computing Report — Researchers Reproduce Google's 65-Qubit Quantum Echoes Benchmark on a Standard CPU Using Coherent-Core Simulation
    url: https://quantumcomputingreport.com/researchers-reproduce-googles-65-qubit-quantum-echoes-benchmark-on-a-standard-cpu-using-coherent-core-simulation/
    published: 2026-12-13T04:26:13+00:00
  - name: arXiv — OTOC 벤치마크 논문 (Bermejo, Cerezo)
    url: https://arxiv.org/abs/2612.17283
  - name: arXiv — Coherent-Core Simulation 방법 논문 (Bermejo, Cerezo)
    url: https://arxiv.org/abs/2612.17309
---

구글 퀀텀 AI(Google Quantum AI)가 '검증 가능한 양자 우위'의 핵심 근거로 내세운 65큐비트 실험을 일반 CPU로 재현했다는 논문이 나왔어요. 슈퍼컴퓨터로 회로 하나에 3.2년이 걸린다던 계산을, 4개 CPU 스레드로 회로당 151초 만에 실험 데이터와 맞췄다고 해요.

**무슨 실험이었나**

구글은 2025년 10월 네이처(Nature)에 윌로(Willow) 칩으로 돌린 '양자 메아리(Quantum Echoes)' 실험을 실었어요. 양자 상태를 앞으로 돌렸다가 되감으며 정보가 얼마나 퍼지는지 재는 '시간 순서가 어긋난 상관 함수(OTOC)'라는 값을 쟀는데요. 65큐비트 2차 OTOC 회로를 고전 컴퓨터로 정확히 계산하려면 미국 슈퍼컴퓨터 프런티어(Frontier)로도 회로 하나에 약 3.2년이 걸린다는 추정이 양자 우위 주장의 근거였어요.

**이번엔 뭐가 달라졌어?**

스페인 도노스티아 국제물리센터의 파블로 베르메호(Pablo Bermejo)와 미국 로스앨러모스 국립연구소의 마르코 세레소(Marco Cerezo)는 '결맞음 핵심 시뮬레이션(CCS)'이라는 방법을 냈어요. 전체 양자 상태를 다 계산하는 대신, 측정 결과에 강하게 얽힌 큐비트 24~34개만 정확히 추적하고 나머지는 상관된 무작위 잡음으로 근사하는 방식이에요. 퀀텀 컴퓨팅 리포트(QCR)가 정리한 표에 따르면 65큐비트 실험에서 신호 대 잡음비(SNR) 2.24를 냈고, 이는 구글이 정한 판별 기준 2.0을 넘어요. 40큐비트 1차 OTOC에서는 엔비디아 H100 GPU로 회로당 6일 걸리던 기존 계산(SNR 5.3)보다 높은 SNR 13.93을 CPU로 166.6초에 냈다고 해요.

**어디까지 믿어도 돼?**

두 논문은 아직 동료 검토 전인 arXiv 원고예요. 저자들도 특정 물리량의 양자 상관은 전체 다체 상태보다 고전적으로 흉내 내기 훨씬 쉬울 수 있다는 것이지, 양자 컴퓨터 일반이 쓸모없다는 주장은 아니에요. 대신 40큐비트 실험의 비교 기준이 공개되지 않은 파울리 쌍 20개만으로 추정됐다는 점 등을 들어, 정확한 고전 기준이 없는 양자 우위 주장에는 더 엄격한 검증 절차가 필요하다고 짚었어요. 구글의 반응은 아직 나오지 않았어요.
