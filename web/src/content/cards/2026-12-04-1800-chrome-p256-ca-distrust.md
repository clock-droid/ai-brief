---
title: "크롬, 2027년 3월 15일부터 P-256 인증기관 신뢰 중단"
date: 2026-12-04T18:00:00+09:00
category: safety
post: 2026-11-27-1313-ai-lab-crypto-rumor-roundup
sources:
  - name: Google Security Blog — Keeping HTTPS Connections Safe in Chrome
    url: https://blog.google/security/keeping-https-connections-safe-in-chrome/
    published: 2026-12-03T22:26:00+00:00
  - name: X (@iangcarroll)
    url: https://x.com/iangcarroll/status/2128716458159190202
    published: 2026-12-04T05:02:07+00:00
  - name: Filippo Valsorda — What to make of the NSA advisory
    url: https://words.filippo.io/nsa-advisory/
    published: 2026-12-02
tweet:
  author: Ian Carroll
  handle: iangcarroll
  text: "P-256 certificate authorities will be blocked by Google Chrome starting on March 15, 2027. Uh oh! https://t.co/iFji5fZQUJ pic.twitter.com/HNWrSRfICB"
  url: https://x.com/iangcarroll/status/2128716458159190202
---

구글 크롬이 2027년 3월 15일부터 ECDSA P-256 키를 쓰는 인증기관(CA)을 더는 믿지 않겠다고 밝혔어요. NSA 경고 이틀 만에 나온, 브라우저 쪽의 첫 구체적 일정이에요. 그날 이후 P-256 인증기관으로 이어지는 인증서를 쓰는 사이트에 들어가면 크롬이 화면 전체를 가리는 경고를 띄워요.

**인증기관이 뭐고, 왜 P-256이야?**

웹사이트 인증서는 "이 사이트가 진짜 그 회사 것"이라는 보증서인데요. 그 보증서에 서명하는 곳이 인증기관이에요. 브라우저는 서명이 위조될 수 없다고 믿기 때문에 자물쇠 표시를 띄워요. P-256은 그 서명에 널리 쓰이는 256비트 타원곡선이에요. 암호 엔지니어 필리포 발소르다(Filippo Valsorda)는 지난 2일 NSA 권고문을 근거로, AI 회사들이 알린 발견이 P-256 같은 256비트 타원곡선을 고전 공격으로 약하게 만들었을 가능성이 높다고 해석한 바 있어요. 다만 미국 정부와 구글 모두 어떤 알고리즘이 얼마나 약해졌는지는 밝히지 않았어요.

**사이트는 뭘 해야 해?**

구글은 영향받는 키를 쓰는 인증기관에 모두 연락했다며, 사이트 운영자는 인증서 체인에 P-256 인증기관 키가 있는지 확인하고 그날 전에 새 인증서로 바꾸라고 했어요. 새 인증서는 P-256을 쓰지 않는 인증기관, 되도록 미국 국가안보 암호 기준(CNSA 1.0)을 따르는 곳에서 받으라고 했고요. 서버 자체 키도 P-256에서 옮기고, 키 교환은 기존 방식과 양자내성 방식을 섞은 하이브리드 ML-KEM(X25519MLKEM768)을 쓰라고 권했어요. 예전엔 인증 쪽 전환을 '깨질 때가 오기 전에만' 하면 된다고 봤는데, 이제 날짜가 박힌 것.

**어디까지 정해졌어?**

웹 전체를 양자내성 인증으로 옮기려면 머클 트리 인증서(MTC)가 필요하다고 구글은 썼어요. 크롬은 내년 초 아주 이른 시점에 인증기관들과 MTC를 쓸 수 있게 하겠다고 했고, 상호 운용 시험은 이미 시작했다고 해요. 다만 이번 발표는 크롬의 "의도"로 적혀 있고, 다른 브라우저가 같은 날짜를 따를지는 아직 나오지 않았어요.
