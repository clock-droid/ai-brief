---
title: "구글도 제미나이로 '암호 깨기' 막는다…카본·네온에 차단 장치"
date: 2026-12-28T03:00:00+09:00
category: safety
post: 2026-11-27-1313-ai-lab-crypto-rumor-roundup
sources:
  - name: Google DeepMind — Dedicated cryptanalysis safeguards for Gemini
    url: https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/
    published: 2026-12-27T14:50:31+00:00
  - name: Techmeme — Google is rolling out safeguards to stop Gemini Carbon and Neon from helping break widely used cryptography
    url: https://www.techmeme.com/261227/p9#a261227p9
  - name: Google — Post-quantum cryptography statement (공동 성명)
    url: https://blog.google/innovation-and-ai/technology/safety-security/post-quantum-cryptography-statement/
---

구글 딥마인드(Google DeepMind)가 12월 27일, 최신 제미나이 모델(지금은 카본·네온)에 널리 쓰이는 암호를 깨는 데 쓰지 못하게 하는 전용 차단 장치를 깔기 시작했다고 밝혔어요. 생성형 AI 금지 사용 정책에도 "널리 쓰이는 암호의 안전을 떨어뜨리는 데 모델을 쓰는 것"을 더 분명하게 금지 항목으로 넣겠다고 했어요. 12월 8일 앤트로픽이 클로드에 같은 성격의 금지를 건 지 약 3주 만에 구글이 뒤따른 거예요.

**무엇을 막고, 무엇은 그대로야?**

막는 건 세 가지예요. 널리 쓰이는 암호 체계를 깨는 것, 암호가 기대는 '어려움 가정'(어떤 수학 문제는 컴퓨터로도 풀기 어렵다는 전제)을 약하게 만드는 것, 그리고 암호에 영향을 줄 만큼 계산 복잡도 등급 사이의 틈을 좁히는 것이에요. 마지막 항목은 P 대 NP 같은 이론 컴퓨터과학 질문까지 걸릴 수 있다는 뜻이라, X에서는 "이제 제미나이는 P 대 NP를 풀면 안 된다"는 농담이 돌았어요.

반대로 방어 작업은 그대로 열어 둔다고 했어요. 코드를 양자내성 암호로 옮기는 일, 암호 라이브러리로 소프트웨어를 지키는 일, 보안 검토와 방어 운영은 예전처럼 된다는 것. 교과서 수준의 암호·암호해독 공부와, 딥마인드가 해 온 시그널(Signal) 프로토콜 형식 검증 같은 증명 생성·검토도 계속 돕는다고 했어요.

**왜 지금이야?**

딥마인드는 최근 암호해독 연구가 보여 준 결과를 이유로 들었어요. 몇몇 널리 쓰이는 암호가 AI나 양자컴퓨터를 쓰는 공격자 앞에서 생각보다 안전하지 않고, 특히 AI가 위험을 빠르게 키우고 있다는 것. 12월 2일 미국 국가안보국(NSA)·사이버보안·인프라보안국(CISA)·국가사이버국장실(ONCD)이 양자내성 암호로 서둘러 옮기라고 권고했고, 구글은 다른 AI 연구소·인터넷 기업 7곳과 함께 그 전환을 돕겠다는 공동 성명을 냈어요. 이번 조치는 방어자들과의 논의, 미국 정부와의 협의를 거쳐 나왔다고 해요.

딥마인드는 이런 차단이 "아주 구체적인 일부 요청"에만 걸릴 거라고 보면서도, 쓰임이 양쪽으로 갈리는 분야라 불필요한 거절이 가끔 생길 수 있다고 인정했어요. 오탐을 줄이도록 계속 고치겠다는 것. 다만 차단 기준이 얼마나 넓은지, 몇 %의 요청이 걸리는지 같은 수치는 밝히지 않았어요. 12월 11일 암호학자 약 141명이 연구자에게 최신 모델 접근을 열어 달라고 요구했던 만큼, 학계가 이번 조치를 어떻게 받아들일지가 다음으로 볼 대목이에요.
