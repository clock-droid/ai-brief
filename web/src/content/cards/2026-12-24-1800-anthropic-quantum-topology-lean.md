---
title: "앤트로픽·수학자, 양자 위상수학 통째로 Lean에…7,700만 줄"
date: 2026-12-24T18:00:00+09:00
category: science
sources:
  - name: Anthropic — Tools for a golden library (David Jordan)
    url: https://www.anthropic.com/research/tools-for-a-golden-library
    published: 2026-12-23
  - name: X (@AnthropicAI)
    url: https://x.com/AnthropicAI/status/2135847190467641383
  - name: Techmeme — 헤드라인 (Anthropic)
    url: https://www.techmeme.com/261224/p10#a261224p10
    published: 2026-12-24T07:30:01+00:00
tweet:
  author: Anthropic
  handle: AnthropicAI
  text: "Mathematician David Jordan has been working with us to formalize his field, quantum topology (which used to be almost entirely unrepresented in Lean). In this post, he describes the methods that produced this library of high-quality formal mathematics. https:/"
  url: https://x.com/AnthropicAI/status/2135847190467641383
---

양자 위상수학자 데이비드 조던(David Jordan) 에든버러대 교수가 앤트로픽과 함께 자기 분야 전체를 증명 검사 언어 Lean으로 옮긴 과정을 12월 23일 앤트로픽 블로그에 공개했어요. 핵심 정리 421개와 정의 2만 4,957개를 담은 약 7,700만 줄짜리 라이브러리예요. 앤트로픽은 양자 위상수학이 그동안 Lean에 "거의 없던" 분야라고 했어요.

**무엇을 만들었어?**

Lean은 컴퓨터가 증명이 맞는지 한 줄씩 기계적으로 검사하는 언어예요. 예전엔 사람이 몇 년씩 들여 정리 하나를 옮기는 게 보통이었는데요. 이번엔 분야를 대표하는 '정점(pinnacle)' 결과 421개(정리 385개, 추측 36개)를 고르고, 이를 받치는 정리 1,819개까지 담았어요. 코보디즘 가설(cobordism hypothesis)은 진술을 적는 데만 1만 5,661줄이 들었다고. 첫 시험 파일은 10월 6일 썼고, 사실상 분야 전체를 최종 컴파일하는 데 2주쯤 걸렸다고 해요.

방식은 클로드에게 역할을 나눠 맡기는 거예요. 원문 구절과 시험을 모으는 '목록 작성자', Lean을 쓰는 '저자', 원문에 충실한지 보는 '심사자', 실패와 흔한 함정을 찾는 '감사자'가 기본이고, 일정을 짜는 '지휘자'와 정의 다툼을 판정하는 '재판부'도 뒀어요. 일부러 오류를 심어 두고 검사 장치가 잡아내는지도 확인했다고 해요.

**어디까지 믿어도 돼?**

조던은 초기 결과물을 "쓰레기!"라고 불렀어요. 정의가 텅 비어 있거나 그럴듯한데 약한 증명이 많았고, 나중에도 일부 정의가 앞뒤는 맞지만 뜻이 틀어지는 일이 있었다고. 클로드가 일주일 동안 코보디즘 가설을 증명된 정리로 다룬 일도 있었어요. 그는 다른 AI 생성 라이브러리 6곳을 표본 검사했더니 약 1%가 치명적·중대한 오류였다며, 자기 라이브러리에선 확인된 중대 오류가 없지만 오류가 의심되면 사라질 때까지 고치는 방식이라 조심해서 봐 달라고 했어요. 조던은 7~12월 앤트로픽의 유급 자문이었다고 밝혔어요.
