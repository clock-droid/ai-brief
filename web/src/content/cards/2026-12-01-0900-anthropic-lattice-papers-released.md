---
title: "앤트로픽, 격자 암호 논문 4편 공개…\"실제 영향 없다\""
date: 2026-12-01T09:00:00+09:00
category: safety
post: 2026-11-27-1313-ai-lab-crypto-rumor-roundup
sources:
  - name: X (@AnthropicAI)
    url: https://x.com/anthropicai/status/2127538548119339339
    published: 2026-11-30T23:01:32.283000+00:00
  - name: GitHub — anthropics/formal-math (lattices)
    url: https://github.com/anthropics/formal-math/tree/main/lattices
    published: 2026-11-30T22:47:00+00:00
  - name: CIRG — Initial Assessment of Anthropic's Findings on Lattice Cryptography
    url: https://cirg.org/statements/1/
    published: 2026-11-30T00:00:00+00:00
  - name: Techmeme
    url: https://www.techmeme.com/261130/p49#a261130p49
    published: 2026-11-30T23:24:48+00:00
  - name: MLQ.ai — Anthropic's quantum lattice attack is out
    url: https://mlq.ai/news/anthropics-quantum-lattice-attack-is-out-and-it-falls-far-short-of-ml-kem/
  - name: 앤트로픽 — 클로드 미토스 프리뷰 암호해독 연구 (2026년 7월, 배경)
    url: https://www.anthropic.com/research/discovering-cryptographic-weaknesses
tweet:
  author: Anthropic
  handle: anthropicai
  text: "Today, we released a set of theoretical papers on lattice cryptography—a method of protecting data with extremely complex encryption, using math problems thought to be unsolvable even by quantum computers. This is part of our ongoing work on evaluating our models and on making…"
  url: https://x.com/anthropicai/status/2127538548119339339
---

2주 넘게 소문만 돌던 앤트로픽(Anthropic)의 암호 결과가 11월 30일(미국 시간) 실물로 나왔어요. 격자 암호에 관한 이론 논문 4편과, 그 정리를 컴퓨터로 검사하는 Lean 코드예요. 결론부터 말하면 앤트로픽 스스로 "결과는 점근적이고, 알고리즘은 ML-KEM·ML-DSA의 매개변수에서는 실용적이지 않다"고 못 박았어요. 오늘 쓰는 암호를 깨는 결과는 아니라는 것.

**무엇을 풀었다는 거야?**

격자 암호는 아주 많은 차원의 점 격자에서 '가장 짧은 벡터' 같은 것을 찾기 어렵다는 데 기대는 방식이에요. 양자컴퓨터로도 풀기 어렵다고 여겨져, 미국 표준기술연구소(NIST)가 양자 시대용 표준(ML-KEM·ML-DSA)으로 골랐어요. 이번 첫 논문 「은하적(galactic) 준다항 시간 양자 알고리즘」(283쪽)은 이 중 '구조가 있는' 격자, 즉 2의 거듭제곱 원분환 위의 랭크(rank)가 작은 모듈 격자에 대해 양자 알고리즘으로 준다항 시간에 근사해를 찾을 수 있다고 주장해요. 예전엔 이 문제가 양자컴퓨터에도 지수적으로 어렵다고 믿었는데, 이론상으론 그보다 훨씬 빨라진다는 그림이에요. 나머지 3편은 반대로 구조가 없는 일반 격자 암호의 안전성 근거를 보강하는 결과예요.

결과를 찾은 건 앤트로픽의 "내부 연구용 클로드 모델"이고, Lean 형식화도 AI가 썼다고 밝혔어요. 주요 정리 132개가 형식화됐고, 추측이나 다른 논문의 정리를 가정하지 않는다고 해요. 앤트로픽은 7월에도 클로드 미토스 프리뷰(Claude Mythos Preview)로 NIST 후보 서명 방식 HAWK의 약점을 찾았다고 발표한 적이 있어요.

**어디까지 믿어도 돼?**

외부 검토는 이미 한 번 거쳤어요. 앤트로픽은 11월 16일 암호학자 모임 CIRG 일부 위원에게 결과를 넘겼고, CIRG는 공개 당일 첫 성명에서 이 공격이 가장 작은 표준 매개변수(ML-KEM-512·ML-DSA-44)에서도 2^1000번의 양자 연산으로도 모자랄 만큼 비싸다고 평가했어요. 표준은 링 차수를 256으로 묶고 모듈의 랭크를 키워 보안을 올리는데, 이번 속도 향상은 그 방향에 바로 적용되지 않는다는 이유예요. 다만 CIRG는 공격이 앞으로 개선될 수 있다며, 양자내성 암호 전환은 계속하되 여러 수학에 기댄 방식을 섞어 쓰라고 권했어요. Lean 코드 전체를 외부에서 다시 빌드해 확인한 결과는 아직 나오지 않았어요.
