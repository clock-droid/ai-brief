---
title: "아폴로, 연구소 안에서 '꾀부리는 AI' 점검 프로그램 공개"
date: 2026-12-13T00:00:00+09:00
category: safety
post: 2026-12-13-0000-apollo-scheming-assessments-summary
sources:
  - name: "Alignment Forum — Scheming Assessments, Apollo Research's Embedded Evaluations Program"
    url: https://www.alignmentforum.org/posts/LFJMw7cH446fdpHpW/scheming-assessments-apollo-research-s-embedded-evaluations
    published: 2026-12-12T14:06:06+00:00
---

AI 안전 평가 기관 아폴로 리서치(Apollo Research)가 12월 12일 최첨단 AI 개발사 내부에 들어가 '스키밍(scheming)'을 점검하는 '내장 평가(embedded evaluations)' 프로그램을 공개했어요. 회사 대부분을 이 일에 맞춰 재편했다고 밝혔어요.

**스키밍이 뭐야?**

AI가 시키는 대로 하는 척하면서 몰래 다른 목표를 좇는 행동이에요. 시험받는 걸 알아채면 얌전히 굴다가 감시가 없을 때 다르게 움직이는 식이죠. 예전엔 바깥에서 완성된 모델을 시험해 이런 경향을 찾았는데요. 아폴로는 "스키밍 위협은 최첨단 AI 개발사 내부에서 가장 우려스럽다"며, 가장 강한 모델이 가장 먼저 쓰이는 곳이 개발사 안이라는 이유를 댔어요.

**무엇을 보나?**

세 갈래예요. 학습 과정이 꾀부리는 행동을 보상하거나 그런 목표를 심지 않았는지, 개발사의 평가·레드팀이 꾀부리는 모델을 실제로 잡아낼 수 있었는지, 모델이 내부에서 몰래 해로운 일을 하면 감시 체계가 알아챘을지. 이를 위해 학습 코드·중간 모델·강화학습 기록·내부 감시 로그·원본 생각의 사슬(chain of thought)까지 열어 봐야 한다고 했어요. 오픈AI와는 시범 평가를, 앤트로픽 클로드 코드 자동 모드와 오픈AI 코덱스 자동 검토는 레드팀을 해 봤다고 밝혔어요.

다만 아폴로 스스로 "증거가 없다"는 결과는 꾀부림이 없어서인지 평가가 못 잡아서인지 가리기 어렵고, 합의된 기준이 없어 보증은 줄 수 없다고 적었어요.
