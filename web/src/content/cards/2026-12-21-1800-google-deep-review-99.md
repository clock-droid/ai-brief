---
title: "구글 딥 리뷰 \"STOC 저자 15%, 큰 수학 오류 발견\""
date: 2026-12-21T18:00:00+09:00
category: science
post: 2026-12-21-1800-google-deep-review-podcast-summary
sources:
  - name: 유튜브 — Google Research
    url: https://www.youtube.com/watch?v=BvZiQMHNfzc
    published: 2026-12-18T15:59:29+00:00
  - name: Google Research — Analyzing technical documents with Deep Review
    url: https://research.google/blog/analyzing-technical-documents-with-deep-review/
    published: 2026-10-14
---

구글 리서치(Google Research)의 논문 검토 도구 '딥 리뷰(Deep Review)'를 만든 연구자 라지(Raj)가 12월 18일 구글 리서치 팟캐스트에서, 이론 컴퓨터과학 학회 STOC 시범 때 응답한 저자 15%가 "고치는 데 1시간 넘게 걸린 큰 수학 오류"를 이 도구로 찾았다고 밝혔어요. 비제이 바지라니(Vijay Vazirani) 교수는 논문 결과를 무효로 만들 오류를 잡았다고 했다고.

딥 리뷰는 새 모델이 아니라 여러 에이전트가 문서를 나눠 동시에 검증하고 한 에이전트가 결과를 합치는 '하네스(harness)'예요. 예전엔 저자 스스로와 바쁜 심사위원이 오류를 잡아야 했는데, AI 3대 학회 제출이 올해 7만 4,000건을 넘어 2023년(2만 3,000건)의 세 배가 되면서 심사가 따라가지 못한다는 게 구글의 설명이에요. 라지는 단일 모델이 79%를 잡고 하네스가 99%로 끌어올린다면 사람이 다시 확인하지 않아도 되는 "패러다임 전환"이라고 주장했어요(영상 16:49).

다만 79%·99%는 그가 설명용으로 든 가정이고, STOC 15%도 응답한 저자 기준이에요. 새로움 같은 주관적 평가는 하지 않는다고 했어요.
