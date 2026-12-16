---
title: "칭화대 연구자 \"GPT로 타원곡선 이산로그 L[1/2] 알고리즘\" 공개"
date: 2026-12-17T06:00:00+09:00
category: science
post: 2026-11-27-1313-ai-lab-crypto-rumor-roundup
sources:
  - name: Kaiyi Zhang — Some Progress on the Discrete Logarithm Problem
    url: https://www.kaiyizhang.com/articles/discrete-logarithms.html
    published: 2026-12-16
  - name: Shtetl-Optimized (스콧 에런슨) — Kaiyi Zhang's (and GPT's) advance on elliptic curve discrete log
    url: https://scottaaronson.blog/?p=10496
    published: 2026-12-16T18:52:00+00:00
  - name: 논문 — Elliptic Curve Discrete Logarithms in L[1/2] Time (GitHub)
    url: https://github.com/kzoacn/math/blob/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/paper.pdf
  - name: Hacker News 토론
    url: https://news.ycombinator.com/item?id=50914594
---

칭화대 이론컴퓨터과학 박사후연구원 카이이 장(Kaiyi Zhang)이 OpenAI의 GPT-6.3 아스트라(Astra)와 함께 타원곡선 이산로그 문제를 기존보다 점근적으로 훨씬 빨리 푸는 알고리즘을 찾았다며 논문과 해설을 12월 16일 공개했어요. 비트코인 서명에도 쓰이는 타원곡선 암호의 '안전 여유'가 이론상 크게 줄었다는 뜻인데, 장 본인은 지금 당장 256비트 키가 뚫리는 수준은 아니라고 선을 그었어요.

**이산로그가 뭐고, 왜 타원곡선이 특별했어?**

이산로그는 "g를 몇 번 곱해야 h가 되나"를 거꾸로 묻는 문제예요. 곱하기는 쉬운데 횟수를 알아내기는 어렵다는 성질 위에 많은 공개키 암호가 서 있어요. 보통의 이산로그와 소인수분해에는 '매끄러운 수(작은 소수들의 곱)'를 모으는 지수 계산법 같은 빠른 공격이 있었지만, 타원곡선에는 그런 지름길이 없어 약 √q번 계산이 드는 폴라드 로(Pollard's rho)가 최선이었어요. 그래서 타원곡선 암호는 RSA보다 훨씬 짧은 키로도 같은 안전도를 낸다는 게 장점이었던 것.

**이번엔 뭐가 달라졌어?**

장의 논문은 실행 시간이 L[1/2]인 알고리즘을 내놨어요. 에런슨(Scott Aaronson)은 이 결과로 타원곡선 이산로그의 난이도가 점근적으로는 소인수분해·일반 이산로그와 꽤 비슷해 보이게 됐다고 설명했어요. 장은 자신이 한 핵심 기여를 "매끄러움을 전혀 쓰지 않는 방법을 찾아 달라"는 요청이었다고 적었어요. 그 방향이 막다른 길이라고 봤기 때문이라고. 12월 11일 아스트라 출시부터 15일 계정이 정지될 때까지 코덱스의 지속 모드와 하위 에이전트 32개를 썼고, 같은 기간 표수 2인 유한체 이산로그의 다항 시간 알고리즘 등 다른 결과도 얻었다고 해요. 증명 일부는 Lean으로 검사할 수 있게 올렸다고.

**어디까지 믿어도 돼?**

장의 대략적 추산으로 256비트 곡선에선 새 알고리즘이 약 2¹⁵¹번 연산이 들어, 폴라드 로(약 2¹²⁸번)보다 아직 느려요. 에런슨은 "얼마나 조금만 더 개선되면 비트코인이 위험해질지 아느냐"며 서명 방식 이전을 서둘러야 한다고 봤어요. 장은 OpenAI·앤트로픽이 이미 더 효율적인 공격을 찾고도 공개하지 않았을 것으로 의심한다며, 당장은 RSA-3072·P-384처럼 긴 키를, 길게는 양자내성 암호로 옮기라고 권했어요. 다만 아직 동료 검토를 거치지 않은 AI 생성 논문이고, 연구소들이 쥐고 있다는 결과와 같은 것인지도 확인되지 않았어요.
