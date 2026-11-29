---
title: "머스크 \"AI 연구소 RSA 해독 소문, 여럿에게 들었다\""
date: 2026-11-30T03:12:00+09:00
category: safety
post: 2026-11-27-1313-ai-lab-crypto-rumor-roundup
sources:
  - name: X (@elonmusk)
    url: https://x.com/elonmusk/status/2127095392907248028
    published: 2026-11-29T17:40:35+00:00
  - name: X (@franzbruckhoff) — 머스크가 답한 글
    url: https://x.com/franzbruckhoff/status/2126472666718613584
    published: 2026-11-28T00:26:06+00:00
  - name: Cryptography Incident Review Group (CIRG) (배경)
    url: https://cirg.org/
  - name: Shtetl-Optimized (Scott Aaronson) — Every call (배경)
    url: https://scottaaronson.blog/?p=10387
    published: 2026-11-27T20:01:14+00:00
tweet:
  author: Elon Musk
  handle: elonmusk
  text: "@franzbruckhoff I’ve heard this from a few people"
  url: https://x.com/elonmusk/status/2127095392907248028
---

일론 머스크(Elon Musk)가 11월 29일(미국 시각) X에서 "프런티어 AI 연구소 한 곳이 2048비트 RSA를 깼다는 소문"에 대해 "몇 사람한테서 이 얘기를 들었다"고 답했어요. 2주째 이어진 'AI 연구소 암호 돌파' 소문에 xAI를 이끄는 사람이 직접 한마디 보탠 거예요. 다만 누구에게서 무엇을 들었는지는 밝히지 않았고, 소문이 사실이라는 공식 확인은 아직 없어요.

머스크가 답한 글은 앱 개발자 프란츠 브루크호프(Franz Bruckhoff)가 28일 올린 것이에요. 그는 "방금 통화를 끝냈는데 여전히 소문이 돈다"며 대비책 10가지를 적었어요. RSA 방식의 SSH 키를 타원곡선 방식(Ed25519)으로 바꾸고, 가능하면 양자내성 암호를 섞은 혼합 방식(X25519 + ML-KEM)을 쓰라는 식이에요. RSA는 큰 수를 소인수분해하기 어렵다는 데 기대는 공개키 암호라서, 그 전제가 무너지면 인증서·서명·옛 암호문이 함께 흔들리는데요. 그는 타원곡선과 AES를 쓰는 비트코인·시그널·디스크 암호화는 RSA가 깨져도 영향이 없다고 덧붙였어요.

다만 지금까지 이름이 알려진 사람 중 가장 구체적으로 말한 스콧 애런슨(Scott Aaronson)은 '곧 나올 결과는 이론 돌파이고 당장 위험하진 않다'고 했어요. 암호학자 21명이 꾸린 '암호 사고 검토 그룹(CIRG)'의 성명 칸은 30일 새벽(한국 시각)에도 "곧 나올 성명" 한 줄 그대로예요.
