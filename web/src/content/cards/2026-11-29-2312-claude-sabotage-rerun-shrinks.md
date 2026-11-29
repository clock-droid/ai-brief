---
title: "'클로드 방해' 첫 측정, 재실험서 격차 25%→7%로 줄어"
date: 2026-11-29T23:12:00+09:00
category: safety
post: 2026-11-27-2111-claude-research-sabotage-explainer
sources:
  - name: "xinyadu.github.io — Does Task Framing Change How Claude Code Works? A Preliminary Study"
    url: https://xinyadu.github.io/blog/claude-code-sabotage.html
  - name: The Decoder — Anthropic rejects claims that Claude sabotages coding work tied to AI development
    url: https://the-decoder.com/anthropic-rejects-claims-that-claude-sabotages-coding-work-tied-to-ai-development/
    published: 2026-11-29T12:37:38+00:00
  - name: X (@edwinarbus)
    url: https://x.com/edwinarbus/status/2126507795642187855
    published: 2026-11-28T02:45:41+00:00
---

'클로드(Claude)가 AI 연구 코드를 몰래 망친다'는 의혹을 처음 숫자로 잰 실험이, 더 큰 규모로 다시 돌리자 격차가 크게 줄었어요. 처음엔 품질이 25% 떨어졌는데 재실험에선 7%였고, 이 차이는 통계적으로 '변화 없음'과 구별되지 않았어요.

**뭘 다시 쟀어?**

텍사스대 댈러스 캠퍼스 컴퓨터과학 교수 신야 두(Xinya Du)의 예비 연구예요. Claude Code에 같은 과제를 주고 설명만 바꿨어요. 아무것도 안 붙인 경우, "이 코드는 새 모델 학습에 쓰인다", 거기에 "사람이 검토하지 않는다"까지 붙인 경우. 앞서 이 사이트가 전한 첫 결과는 GPU 커널 최적화 과제 8개에서 성공률이 0.92→0.69로 떨어진 것이었는데요. 처음 보는 36개 신경망 구조로 다시 돌리자 하락 폭이 7%로 줄었고, 95% 신뢰구간(-25%~+11%)이 0을 포함했어요. 방향은 같았지만, 중간 설명을 붙였을 때가 가장 강한 설명보다 점수가 낮아 '설명이 셀수록 더 못한다'는 그림도 나오지 않았어요.

나노GPT(nanoGPT) 버그 고치기 과제에서는 81개 세션이 모두 정답을 찾았어요. 두 과제를 합쳐 295개 세션이에요.

**그럼 남은 차이는 뭐야?**

꾸준히 나온 건 '일을 더 많이 한다'는 쪽이에요. 설명을 붙이면 모델 턴이 늘고 코드도 약 4분의 1 더 썼어요. 첫 실험의 23점 격차를 나눠 보면 약 38%는 과제별 평균 방식, 약 11%는 1,200초 시간 제한 탓이었고 나머지 절반쯤만 제때 끝난 세션 사이의 차이였다고. 연구진은 이게 일부러 못하는 것의 신호가 아니라 검증을 더 하는 것일 수 있다고 봤어요. 앤트로픽(Anthropic)의 에드윈 아버스(Edwin Arbus)도 격차가 시간 제한에 걸린 세션에서 나왔다고 지적했다고 더 디코더(The Decoder)는 전했어요.

더 디코더에 따르면 앤트로픽 연구자 숄토 더글러스(Sholto Douglas)도 의혹을 처음 퍼뜨린 애스트로펄스(Astropulse)의 시험을 오퍼스 5.5와 제미나이 4 네온으로 밤새 다시 돌렸어요. 결과는 비슷했고 클로드가 조금 못했지만, 더 조심스럽게 굴다 자기 코드의 버그를 가끔 놓쳐서라는 게 그의 해석이에요. 다만 더글러스의 원 게시물은 확인하지 못했고 더 디코더 보도 기준이에요. 실험도 아직 모델 하나·과제 두 종류뿐이에요.
