---
title: "LLM, 뇌 영상 분석서 공개 도구 0.83 → 0.88로 앞서"
date: 2026-12-25T15:00:00+09:00
category: science
post: 2026-12-25-1500-offpolicy-llm-neuroscience-summary
sources:
  - name: off policy — LLMs in Systems Neuroscience
    url: https://offpolicyinc.com/work/ai-in-neuro/
    published: 2026-12-23T00:00:00+00:00
  - name: X (@BrainsAndTennis)
    url: https://x.com/BrainsAndTennis/status/2135968063904440360
    published: 2026-12-24T05:17:25+00:00
  - name: GitHub — offpolicyinc/sysneurobench
    url: https://github.com/offpolicyinc/sysneurobench
tweet:
  author: Peter Wang
  handle: BrainsAndTennis
  text: "lost some sleep over this i initially wanted to create some valuable scientific tasks for systems neuroscience, because i saw a need for open-sourced, high-quality, realistic, and complex scientific tasks to evaluate/train models, and because i was curious how much ai have upended my previous life. how hard could it be?…"
  url: https://x.com/BrainsAndTennis/status/2135968063904440360
---

최신 LLM들이 쥐 뇌 영상 분석에서 연구자들이 써 온 공개 도구를 넘었다는 실험 결과가 나왔어요. 신경과학 박사 출신 피터 왕(Peter Wang)이 12월 23일 자기 회사 오프 폴리시(off policy) 사이트에 보고서를 올리고, 이튿날 X에 "잠을 좀 설쳤다"고 적으며 화제가 됐어요.

**무슨 시험이었어?**

2광자 현미경은 뉴런이 신호를 낼 때 빛나는 단백질을 심어 살아 있는 뇌를 찍는 방법이에요. 깜빡임만 보이고 실제 전기 신호(스파이크)는 숨어 있어서, 이를 뽑아내는 도구가 그동안 논문으로 여럿 나왔어요. 첫 과제에서 모델들은 정답이 붙은 세포 3개만 보고 처음 보는 쥐 16마리의 스파이크를 찾았는데, 7개 중 5개가 0.85~0.88점을 받았어요. 가장 나은 공개 도구 조합(Suite2p+OASIS)은 0.83이었어요.

두 번째 과제는 같은 쥐의 뇌를 살아 있을 때 찍은 영상과 죽은 뒤 전자현미경으로 찍은 영상에서 같은 뉴런을 짝짓는 일이에요. MICrONS 컨소시엄이 사람 손으로 몇 달 걸려 한 작업인데요. 정답을 하나도 주지 않았는데도 클로드 오퍼스(Claude Opus) 5.6, GPT-6.2·6.3 아스트라가 1시간 안에 모든 시험 구간을 풀었고, 사람 판정과 77~85% 일치했어요. 기존 영상 정합 도구는 모두 0점이었어요.

**어디까지 믿어도 돼?**

저자들이 직접 만든 벤치마크이고 동료 검토 전이에요. 실행마다 편차가 커서 오퍼스 5.6의 첫 과제 점수가 0.71~0.95를 오갔어요. 다만 과제와 채점 코드를 GitHub에 공개해 다른 연구자가 다시 돌려 볼 수 있어요.
