---
title: "바부시킨 \"제미나이 4 네온, 형식 검증 컴파일러 20만 줄 짰다\""
date: 2026-12-01T12:00:00+09:00
category: models
post: 2026-11-29-1914-gemini-4-neon-ten-days
sources:
  - name: X (@ibab)
    url: https://x.com/ibab/status/2127544296966595004
    published: 2026-11-30T23:24:22+00:00
  - name: X (@ibab) — 앞선 글
    url: https://x.com/ibab/status/2127542594989326706
    published: 2026-11-30T23:17:37+00:00
tweet:
  author: Igor Babuschkin
  handle: ibab
  text: "Example: I asked it to write a compiler for a new language where everything needs to be formally verified. It wrote the compiler, formally verified all 200,000 lines of it, and after some prompting it's faster than clang. Almost makes you question reality."
  url: https://x.com/ibab/status/2127544296966595004
---

xAI 공동 창업자 이고르 바부시킨(Igor Babuschkin)이 구글 제미나이 4 네온(Gemini 4 Neon)으로 형식 검증(formal verification)을 거친 컴파일러를 만들었다고 11월 30일(미국 시간) X에 썼어요. 모든 것을 형식 검증해야 하는 새 언어의 컴파일러를 맡겼더니 네온이 컴파일러를 짜고 20만 줄 전부를 검증했으며, 몇 번 더 요청하자 클랭(clang)보다 빨라졌다는 주장이에요.

형식 검증은 프로그램이 명세대로 동작한다는 걸 수학적으로 증명하는 일이에요. 테스트로 몇 가지 경우를 확인하는 것과 달리 모든 입력에 대해 맞다는 걸 보장하려는 방식이에요. 클랭은 C·C++ 코드를 빠른 기계어로 바꾸는 널리 쓰이는 컴파일러예요. 바부시킨은 앞선 글에서 네온이 어려운 소프트웨어·연구 과제에서 "사람이 손으로 짤 수 있는 수준을 훨씬 넘어선다"며 "초지능의 기미를 느낄 수 있다"고도 했어요.

다만 개인 사용 경험이고, 컴파일러 코드나 속도 측정 방법은 공개하지 않았어요. 그는 이틀 전에도 클로드에서 막힌 프로젝트를 네온과 카본으로 풀었다고 쓴 바 있어요.
