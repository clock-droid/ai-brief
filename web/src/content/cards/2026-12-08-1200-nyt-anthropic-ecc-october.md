---
title: "NYT \"앤트로픽 10월 타원곡선 약점 발견, OpenAI 11월 재현\""
date: 2026-12-08T12:00:00+09:00
category: safety
post: 2026-11-27-1313-ai-lab-crypto-rumor-roundup
sources:
  - name: "Techmeme — Sources: Anthropic found a weakness in elliptic curve cryptography in October, and OpenAI largely replicated it (NYT)"
    url: https://www.techmeme.com/261207/p61#a261207p61
    published: 2026-12-07T23:26:00+00:00
  - name: Gizmodo — Those weaknesses in cryptography due to AI? Here's where they reportedly are
    url: https://gizmodo.com/those-weaknesses-in-cryptography-due-to-ai-heres-where-they-reportedly-are-2000850087
    published: 2026-12-08T02:09:00+00:00
  - name: New York Times (원문, 유료)
    url: https://www.nytimes.com/2026/12/07/us/politics/nsa-encryption-ai.html
    published: 2026-12-07T23:26:00+00:00
  - name: X (@firstadopter)
    url: https://x.com/firstadopter/status/2130105988246089849
---

AI 연구소들이 찾았다는 암호 약점이 타원곡선 암호(ECC)라는 보도가 처음 나왔어요. 뉴욕타임스는 12월 7일 사정을 아는 사람들을 인용해, 앤트로픽이 10월에 이 약점을 찾았고 OpenAI가 11월에 거의 같은 결과를 재현했다고 전했어요. 양자컴퓨터 없이 가능한 약점이라고.

예전엔 두 회사의 12월 5일 공동 성명이 "일부 암호의 바탕 수학에서 약점을 찾았다"고만 했는데요. 템포 CEO 맷 황이 하루 전 타원곡선이라고 주장한 것을, 이번엔 매체 취재가 같은 방향으로 받친 셈이에요. 타원곡선 암호는 웹 접속(TLS)의 키 교환, 비트코인 같은 암호화폐 서명에 널리 쓰여요. 두 회사는 논평 요청에 공동 성명을 다시 가리켰다고 해요.

NYT는 중국 같은 국가가 막대한 연산을 쏟아 같은 약점을 찾아내 ECC로 보호된 데이터를 노릴 수 있다는 우려를 전했어요. 기즈모도는 지금 훔쳐 두고 나중에 푸는 '수확 후 해독(harvest now, decrypt later)' 공격과 이어지는 걱정이라고 짚었어요. 투자 필자 태 킴(Tae Kim)은 이 보도를 옮기며 "비트코인은 끝났다"고 X에 썼어요.

다만 원문(NYT, 유료)은 확인하지 못했고 테크밈 헤드라인과 기즈모도 보도 기준이에요. 어떤 곡선이 얼마나 약해졌는지, 수학적 내용은 여전히 공개되지 않았어요.
