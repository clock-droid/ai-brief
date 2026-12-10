---
title: "퀀텀 머신스 '콴타', AI 에이전트가 21큐비트 양자칩 처음부터 보정"
date: 2026-12-10T18:00:00+09:00
category: frontier
sources:
  - name: Quantum Computing Report — Quantum Machines Launches Quanta Agentic AI System for Autonomous Quantum Processor Bring-Up and Calibration
    url: https://quantumcomputingreport.com/quantum-machines-launches-quanta-agentic-ai-system-for-autonomous-quantum-processor-bring-up-and-calibration/
    published: 2026-12-10T05:00:00+00:00
  - name: Quantum Computing Report — Quantum Machines Releases Open-Source QUAM and QUAlibrate Framework for Silicon Spin-Qubits
    url: https://quantumcomputingreport.com/quantum-machines-releases-open-source-quam-and-qualibrate-framework-to-automate-silicon-spin-qubit-tune-up-and-calibration/
---

양자컴퓨터 제어 장비 회사 퀀텀 머신스(Quantum Machines)가 12월 9일, 처음 보는 양자 프로세서를 사람 손 없이 깨워 게이트 연산이 가능한 상태까지 보정한다는 AI 에이전트 '콴타(Quanta)'를 공개했어요. 시카고 양자 서밋(Q2B26)에서 발표했어요.

**보정이 뭐길래?**

양자 프로세서는 칩마다, 식혔다 데울 때마다 특성이 조금씩 달라서 큐비트를 다룰 펄스의 세기·주파수·모양을 일일이 맞춰야 해요. 예전엔 물리학자가 측정 결과를 보며 순서대로 손봐야 했고, 정해진 기준에 못 미치면 작업이 멈췄어요. 콴타는 추론형 AI 모델(공개 가중치 270억 매개변수 구성 포함)을 펄스 수준 장비 제어와 묶어, 기준을 못 넘으면 원시 측정값을 직접 분석하고 도중에 펄스 순서를 바꿔요. 예를 들어 큐비트 근처의 결함을 찾아내 다른 펄스 모양으로 바꾸자 정확도가 99.70%에서 99.76%로 올랐다고 해요.

**성능은?**

처음 보는 퀀트웨어(QuantWare)의 21큐비트 칩을 설계값만으로 보정해 단일 큐비트 게이트 정확도 중앙값 99.92%, 두 큐비트 CZ 게이트 98.75%를 냈다고 회사는 밝혔어요. 제안된 변경은 안전 범위와 시험 컴파일을 거친 뒤에만 반영되고, 새 보정 절차는 물리학자 검토를 받도록 제안해요. 이스라엘 IQCC, 시카고 IQMP, 대만 중앙연구원에서 쓰이고 서울대는 12월부터 쓴다고. 같은 날 실리콘 스핀 큐비트용 보정 도구(QUAM·QUAlibrate)도 오픈소스로 공개했어요.

다만 숫자는 회사 발표 기준이고, 보정에 걸리는 시간이 얼마나 줄었는지는 밝히지 않았어요. 일반 고객 공급은 2027년 초예요.
