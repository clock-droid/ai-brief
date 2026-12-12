---
title: "OpenAI abc·샤누엘·리만 원고, Lean 형식 증명도 함께 올라"
date: 2026-12-13T09:00:00+09:00
category: science
post: 2026-11-25-1111-ai-math-breakthroughs-month
sources:
  - name: OpenAI Math — Lean 형식화 목록 (lean/formalization.yaml)
    url: https://github.com/openai/math/blob/main/lean/formalization.yaml
    published: 2026-12-12T00:00:00+00:00
  - name: OpenAI Math — README (원고 748편·379개 묶음, 핵심 결과 약 42% 형식화)
    url: https://github.com/openai/math/blob/main/README.md
  - name: "AI타임스 — 오픈AI, 수학 난제 증명 논문 12편 공개…앤트로픽과 다른 해법 제시"
    url: https://www.aitimes.com/news/articleView.html?idxno=218380
    published: 2026-12-12T23:00:59+00:00
  - name: OpenAI Math — history.md (12월 12일 항목)
    url: https://github.com/openai/math/blob/main/history.md
    published: 2026-12-12T00:00:00+00:00
---

OpenAI가 12월 12일 올린 abc 추측·샤누엘 추측·확장 리만 가설 원고에는 컴퓨터로 검사할 수 있는 Lean 형식 증명도 딸려 있었어요. 어제 카드에서는 "열두 편 각각이 형식화됐는지 저장소 기록에 나와 있지 않다"고 썼는데요. 저장소의 형식화 목록을 보면 세 핵심 결과 모두 검사용 설정이 들어가 있어요.

**무엇이 형식화됐나**

형식화 목록(formalization.yaml)에는 고전적인 abc 추측과 명시적 상한을 준 '효과적 abc', 샤누엘 추측, 확장 리만 가설, 보이타(Vojta) 추측 관련 결과, p진 샤누엘 추측의 Lean 정리 이름과 파일이 적혀 있어요. 각 정리마다 '콤퍼레이터(Comparator)' 설정이 붙어 있는데요. 정리의 진술이 미리 정한 문제 진술과 같은지, 증명이 검사기를 통과하는지를 누구나 다시 돌려 볼 수 있게 한 장치예요. 저장소 전체로는 원고 748편, 379개 묶음 가운데 핵심 결과의 약 42%가 형식화돼 있다고 README가 밝혀요.

**어디까지 믿어도 돼?**

AI타임스는 OpenAI가 이번 공개 과정에서 Lean을 직접 실행해 검증하지는 않았다고 명시했다고 전했어요. 형식 코드가 원고의 모든 결과를 덮는 것도 아니고, 코드 속 진술이 실제 난제와 정확히 같은지도 따로 확인해야 해요. 리만 증명 때처럼 외부에서 검사기를 돌려 통과하는지, 그리고 사람 수학자가 논증을 이해하는지가 다음 관문이에요. 다만 이제 abc 추측에는 진술만 공개된 알푀게 발표와 달리, 검사해 볼 수 있는 형식 증명이 처음 나온 셈이에요.
