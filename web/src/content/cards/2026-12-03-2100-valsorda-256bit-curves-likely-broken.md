---
title: "암호학자 발소르다 \"256비트 타원곡선, 고전 공격에 깨졌을 가능성\""
date: 2026-12-03T21:00:00+09:00
category: safety
post: 2026-11-27-1313-ai-lab-crypto-rumor-roundup
sources:
  - name: Filippo Valsorda — What to make of the NSA advisory
    url: https://words.filippo.io/nsa-advisory/
    published: 2026-12-02
  - name: X (@eastdakota) — 매슈 프린스 클라우드플레어 CEO
    url: https://x.com/eastdakota/status/2128381823898337691
    published: 2026-12-03T06:52:24+00:00
  - name: 이데일리 — 美정부 AI 보안위험 경고에…비트코인 5.5만달러 '급전직하'
    url: https://www.edaily.co.kr/News/Read?newsId=04286966645674912&mediaCodeNo=257
    published: 2026-12-03T08:59:00+00:00
  - name: X (@vitalikbuterin)
    url: https://x.com/vitalikbuterin/status/2128284044098220408
    published: 2026-12-03T00:23:52+00:00
tweet:
  author: Matthew Prince
  handle: eastdakota
  text: "The best advice right now is to follow the NSA guidelines and move to post-quantum cryptographic algorithms. We're not doomed, the researchers have been responsible and we have time before any potential techniques are released, but this is no longer a drill."
  url: https://x.com/eastdakota/status/2128381823898337691
---

암호 엔지니어 필리포 발소르다(Filippo Valsorda)가 NSA 권고문을 한 줄씩 읽고, 가장 널리 쓰이는 256비트 타원곡선(P-256과 X25519·Ed25519)이 고전 컴퓨터 공격으로 깨졌거나 생각보다 훨씬 약해졌을 가능성이 높다고 해석했어요. 정부도 회사도 발견의 내용을 밝히지 않은 가운데 나온, 처음으로 '어느 암호냐'를 짚은 전문가 분석이에요. 다만 본인이 "급히 쓴" 해석이라고 밝혔고, NSA 권고문엔 특정 곡선이 깨졌다는 말이 없어요.

**왜 그렇게 읽었어?**

근거는 세 갈래예요. 첫째, 발견을 알린 쪽이 양자 연구자가 아니라 AI 회사였어요. 양자 알고리즘이라면 양자컴퓨터 발전과 함께 언급됐을 텐데 그렇지 않으니 고전 공격이라는 것. 둘째, 권고문이 승인하지 않는 목록에 'P-384·P-521 외의 곡선', 'EdDSA', '페어링 기반 암호'를 넣었는데, 각각 P-256, Ed25519(NIST 규격의 유일한 EdDSA), 보통 256비트 크기 군을 쓰는 페어링 암호를 가리킨다고 봤어요. RSA는 목록에 없었고요. 셋째, 하이브리드 방식에 반대해 온 NSA가 이번엔 X25519와 ML-KEM을 섞은 하이브리드를 명시적으로 지지했어요.

**그럼 뭘 써야 해?**

발소르다는 RSA 3072와 P-384는 당장 버틸 임시방편일 뿐이고, 양자내성 표준인 ML-KEM·ML-DSA는 건전해 보인다고 했어요. 그래서 TLS 키 교환은 지금 X25519MLKEM768로 옮기고, 인증은 ML-DSA를 준비하며, 공격이 몇 주·몇 달 사이 더 나빠질 경우에 대비하라고 권했어요. 공격이 아직 대규모로 쓸 수준은 아니라는 정부 표현도 그렇게 읽었다고.

같은 날 매슈 프린스(Matthew Prince) 클라우드플레어 CEO는 "우리가 끝장난 건 아니고 연구자들이 책임 있게 행동해 기법이 공개되기 전까지 시간이 있다"면서도 "이제 훈련 상황이 아니다"라고 썼어요. 반대로 비탈릭 부테린(Vitalik Buterin) 이더리움 공동창업자는 지난 일주일 같은 '흘리기식 게시물' 대신 결과를 제대로 된 공개 과학 방식으로 냈어야 했다고 비판했어요. 블록스트림 CEO 애덤 백(Adam Back)은 NSA 권고에 새로운 게 없고 2022년부터 일부 통신에 P-384를 요구해 왔다고 반박했어요(이데일리).
