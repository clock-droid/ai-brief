---
title: "NSA \"AI 회사들이 암호 영향 발견 알려와\"…양자내성 '즉시' 전환"
date: 2026-12-03T06:00:00+09:00
category: safety
post: 2026-11-27-1313-ai-lab-crypto-rumor-roundup
sources:
  - name: The Record — NSA·CISA·ONCD 공동 성명 보도
    url: https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance
    published: 2026-12-02T19:00:42+00:00
  - name: Nextgov/FCW — NSA urges faster shift to quantum-resistant encryption
    url: https://www.nextgov.com/cybersecurity/2026/12/nsa-urges-faster-shift-quantum-resistant-encryption-national-security-systems/417516/
    published: 2026-12-02T18:42:00+00:00
  - name: Scott Aaronson — Facts only
    url: https://scottaaronson.blog/?p=10430
    published: 2026-12-02T19:50:53+00:00
  - name: X (@kimzetter) — CISA 경보 문구 인용
    url: https://x.com/kimzetter/status/2128186762917007380
    published: 2026-12-02T17:57:18.734000+00:00
  - name: X (@alexstamos)
    url: https://x.com/alexstamos/status/2128178977751859535
    published: 2026-12-02T17:26:22.606000+00:00
---

미국 정부가 처음으로 'AI 회사가 실제 쓰이는 암호에 영향을 주는 발견을 했다'고 공식 확인했어요. 국가안보국(NSA)·사이버보안·인프라보안국(CISA)·국가사이버국장실(ONCD)은 12월 2일(미국 시각) 공동 성명에서 AI 회사들이 "현재 쓰이는 일부 암호 체계의 안전성에 영향을 주는 최근 발견"을 정부에 책임 있게 알려 왔다고 밝혔어요. 다만 이 발견이 그 암호에 "즉각적이고 광범위한 위협은 아니다"라는 평가도 함께 붙였어요.

**두 개의 발표, 온도 차가 있어**

같은 날 NSA는 따로 보도자료를 냈어요. 기밀·군사망 같은 국가안보 시스템의 소유자·운영자·납품업체에 양자내성 암호(PQC)로의 전환을 "즉시 가속하라"는 내용이에요. 적들이 지금 암호문을 모아 뒀다가 나중에 풀려 한다는 '지금 수집, 나중에 해독' 위험도 다시 짚었어요. 성명은 AI 회사를 '프런티어 SI(초지능) 회사'라고 복수로 불렀고, 어느 회사인지는 밝히지 않았어요. 반면 CISA 경보는 "기술 회사들과 협의한 현재 평가로는 최근 SI 발전이 즉각적인 위협은 아니다"라고 훨씬 차분하게 썼어요.

**무엇을 하라는 거야?**

NSA는 정부 사용이 승인되지 않은 암호 방식을 찾아 없애고, 새 양자내성 표준으로 옮기라고 했어요. 당장 바꿀 수 없는 시스템에는 3,072비트 RSA처럼 기존 알고리즘의 더 큰 버전을 임시로 쓰라고 권했어요. 장비를 살 때 양자내성 알고리즘(CNSA 2.0)을 계약에 넣으라는 요구도 있어요. 예전 일정은 2027년부터 새 국가안보 시스템이 양자내성 알고리즘을 지원하고, 2030년까지 못 하는 낡은 시스템을 퇴출하는 것이었는데요. 넥스트거브(Nextgov)는 이번 공지에 새 마감일은 없다고 전했어요.

**앤트로픽 결과를 말하는 걸까?**

이틀 전 앤트로픽(Anthropic)이 내부 클로드 모델이 찾았다는 격자 암호 이론 결과를 공개했지만, 더레코드(The Record)는 이번 경고가 그 연구를 가리키는지는 분명하지 않다고 썼어요. 이번 지침도 격자 기반 양자내성 표준은 그대로 두었어요. 지난 2주 'AI 연구소 암호 돌파' 소문을 처음 크게 퍼뜨린 스콧 애런슨(Scott Aaronson)은 이번엔 블로그에 성명만 옮기고 "정확히 무슨 뜻인지 추측하지 않겠다"고만 적었어요. 보안 전문가 알렉스 스타모스(Alex Stamos)는 "NSA 보도자료의 행간을 읽는 다항 시간 풀이가 필요하다"고 꼬집었어요. 성명이 말하는 발견이 무엇인지, 어떤 암호가 영향을 받는지는 아직 공개되지 않았어요.
