---
title: "애런슨 \"링·모듈 LWE, 더는 양자내성 아냐\""
date: 2026-12-01T06:00:00+09:00
category: safety
post: 2026-11-27-1313-ai-lab-crypto-rumor-roundup
sources:
  - name: Scott Aaronson — Now It Can Be Told
    url: https://scottaaronson.blog/?p=10405
    published: 2026-11-30T18:17:02+00:00
  - name: AI타임스 — 로이터 보도 인용
    url: https://www.aitimes.com/news/articleView.html?idxno=217957
    published: 2026-11-30T20:26:16+00:00
  - name: The Decoder
    url: https://the-decoder.com/anthropic-reportedly-used-claude-to-find-a-potential-flaw-in-encryption-meant-to-withstand-future-quantum-computers/
    published: 2026-11-30T19:10:31+00:00
---

양자컴퓨터 이론가 스콧 애런슨(Scott Aaronson)이 앤트로픽(Anthropic)의 곧 나올 암호 결과가 맞다면 지금 각국이 갈아타고 있는 '양자내성' 암호 일부가 "사실 양자내성이 아니다"라고 정리했어요. 11월 30일 블로그 글 「이제는 말할 수 있다(Now It Can Be Told)」에서예요. 로이터도 같은 날 소식통 3명을 인용해 앤트로픽이 양자내성암호 보안에 관한 발표를 준비 중이며 이르면 그날 늦게 나올 수 있다고 보도했어요.

**무엇이 무너진다는 거야?**

양자내성 암호는 양자컴퓨터로도 풀기 어렵다고 믿는 수학 문제에 기대요. 미국 표준기술연구소(NIST)가 표준으로 정한 방식(ML-KEM 등)은 그중 구조가 있는 격자 문제, 링 LWE(RingLWE)·모듈 LWE(ModuleLWE)를 써요. 애런슨은 논문 제목대로라면 AI가 이 문제를 준다항 시간(입력 크기 n에 대해 n의 polylog n 제곱 정도)에 푸는 양자 알고리즘을 찾은 것이고, 그러면 이 두 문제는 "더 이상 양자적으로 어렵다고 볼 수 없다"고 썼어요. 구조가 없는 일반 LWE 같은 문제는 아직 버티고 있어서 분야가 그쪽으로 물러날 거라고 봤는데요. 다만 그쪽은 키가 커서 실무자들이 꺼려 왔다고. 그는 NIST가 2022년 이 방식으로 표준을 굳힐 때부터 "왜 벼랑 끝에서 춤추느냐"고 물었다며 우려가 맞았다고 했어요.

**당장 위험해?**

애런슨은 지금의 암호에 임박한 위험은 아니라고 봤어요. 공격에 양자컴퓨터가 필요하고, 알고리즘의 상수가 커서 실용적이지 않고, 이런 방식은 단독으로 쓰이지 않는 경우가 많다는 이유예요. 더디코더(The Decoder)가 전한 보안 연구자 잭 케이블(Jack Cable)도 널리 쓰이는 암호는 "당분간 안전하다"며 장기 계획의 문제라고 했어요. 다만 애런슨은 "상수는 개선될 수 있고 실제로 자주 개선된다"고 덧붙였어요. 앤트로픽은 아직 논문을 공개하지 않았어요.
