---
title: "MS 연구진 \"팀장 없는 AI 에이전트팀, 비용 43% 덜 쓰고 더 잘해\""
date: 2026-12-29T21:00:00+09:00
category: agents
sources:
  - name: arXiv — Self-Managing Agent Teams Achieve Collective Intelligence (alphaXiv)
    url: https://www.alphaxiv.org/abs/2612.34628
    published: 2026-12-21T00:00:00+00:00
  - name: The Decoder — AI coding agents work better and cheaper when you fire their boss, Microsoft tests suggest
    url: https://the-decoder.com/ai-coding-agents-work-better-and-cheaper-when-you-fire-their-boss-microsoft-tests-suggest/
    published: 2026-12-29T10:16:13+00:00
---

AI 코딩 에이전트 여럿을 팀으로 묶을 때, 팀장이 일을 나눠 주는 것보다 누구든 필요할 때 동료를 불러오게 두는 편이 더 잘하고 더 싸다는 실험 결과가 나왔어요. 마이크로소프트 리서치 아시아와 화중과기대·푸단대 연구진이 12월 21일 arXiv에 올린 'SMAT(Self-Managing Agent Teams)' 논문이에요.

**예전 방식은 뭐가 문제였어?**

지금까지 다중 에이전트는 보통 사람이 역할을 미리 정하거나, 지휘 에이전트(오케스트레이터)가 일을 쪼개 나눠 주는 구조였어요. The Decoder가 소개한 사례가 그 한계를 보여 주는데요. 영상 도구 FFmpeg를 다시 만드는 과제에서 한 에이전트가 영상 출력 코드가 빠졌다는 걸 알아챘지만 아무도 맡지 않았고, 다른 팀에선 팀원이 오디오 코드 공백을 지적해도 지휘 에이전트가 담당을 정하지 않았어요.

**이번엔 뭐가 달라졌어?**

SMAT에선 모든 구성원이 동료를 뽑고, 기다릴 땐 쉬고, 다른 동료를 깨우고, 일이 끝나면 물러날 수 있어요. 새로 들어온 동료도 같은 권한을 가져요. 프로그램 다섯 개를 다시 만드는 과제에서 3시간 동안 평균 16.5명으로 움직인 SMAT는, 32명으로 고정된 팀보다 테스트 통과율이 8.91%포인트 높고 비용은 43.2% 적었다고 해요. 같은 예산으로 따로 16번 시도해 가장 좋은 결과를 모은 방식과 비교하면 통과율 71.40% 대 63.04%였어요. FFmpeg만 보면 독립 시도를 8번에서 16번으로 늘려도 17.76%→18.68%에 그쳤는데 SMAT는 48.67%였다고.

빈 저장소에서 SMT 솔버(논리식이 참이 될 수 있는지 판정하는 프로그램)를 만드는 과제에선 에이전트가 1명에서 최대 147명까지 늘며 3시간 동안 약 12만 5천 줄을 썼고, 연구진 자체 평가에서 SMT-COMP 2026 다섯 부문 우승 솔버를 모두 앞섰다고 해요.

**어디까지 믿어도 돼?**

동료 검토 전 논문이고, SMT 비교도 공식 대회 결과가 아니라 연구진이 같은 기계에서 돌린 자체 측정이에요. 실험마다 한 번씩 돌린 결과라 편차도 알 수 없어요. The Decoder는 에이전트 팀을 쓰는 게 애초에 값어치가 있는지부터 아직 논쟁 중이라고 짚었어요.
