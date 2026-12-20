---
title: "타오의 Lean 커널 대회 1단계, 우승 알고리즘 최대 1,000배 빨라"
date: 2026-12-20T15:00:00+09:00
category: science
post: 2026-12-20-1500-lean-kernel-challenge-explainer
sources:
  - name: Terence Tao — Lean kernel challenge – stage 1 report
    url: https://terrytao.wordpress.com/2026/12/19/lean-kernel-challenge-stage-1-report/
    published: 2026-12-20T03:44:46+00:00
  - name: "Terence Tao — SAIR competition: Lean kernel challenge"
    url: https://terrytao.wordpress.com/2026/09/16/sair-competition-lean-kernel-challenge/
  - name: GitHub — SAIRcompetition/lean-kernel-challenge
    url: https://github.com/SAIRcompetition/lean-kernel-challenge
figure:
  src: https://terrytao.wordpress.com/wp-content/uploads/2026/12/image.png
  alt: "메르텐스 함수 과제에서 입력 크기별 명령어 수를 로그 눈금으로 비교한 선 그래프. 기준 알고리즘은 1억~수백억 개, 우승 알고리즘은 50만~2천만 개 수준"
  caption: "메르텐스 함수 과제의 입력별 명령어 수. 우승작이 기준 알고리즘보다 수백~수천 배 적게 씀"
  credit: SAIR / Terence Tao
  url: https://terrytao.wordpress.com/2026/12/19/lean-kernel-challenge-stage-1-report/
  width: 2045
  height: 1041
---

테렌스 타오(Terence Tao)가 공동 주최한 'Lean 커널 챌린지(Lean Kernel Challenge)' 1단계 결과가 나왔어요. 타오는 12월 19일 블로그에 우승작들이 기준 알고리즘보다 "최대 세 자릿수(약 1,000배)" 빠른 계산을 해냈다고 적었어요. 알고리즘은 AI가 만들어도 되지만, 답이 모든 입력에서 맞다는 증명을 Lean으로 함께 내야 하는 대회예요.

과제는 여덟 개였어요. 피보나치 수, 정수 분할 수, 메르텐스 함수(뫼비우스 함수의 누적합), n 이하 소수 개수, 0/1 행렬의 퍼머넌트, 셀룰러 오토마타 '규칙 110', SHA-256 반복 해시, 24차 다항식의 판별식이에요. 참가자는 더 빠른 알고리즘과 그 정확성 증명을 파일 하나로 내고, 순위는 Lean 커널이 이 계산을 검사할 때 쓴 명령어 수로 매겼어요. 정답을 미리 계산해 넣는 꼼수는 금지됐어요.

공개된 메르텐스 함수 그래프를 보면 차이가 체감돼요. 입력이 3,000을 넘는 구간에서 기준 알고리즘은 수백억 개 명령어를 썼지만 우승작은 2천만 개 안팎이었어요. Lean 개발 조직 Lean FRO와 타오가 이사장인 SAIR 재단이 함께 열었고, 다음 단계는 수학·과학의 더 복잡한 계산을 다룬다고 해요.

다만 타오의 글은 짧은 공지라 우승자가 누구인지, 사람 팀인지 AI 에이전트인지, 참가 규모는 밝히지 않았어요. 댓글에서도 같은 질문이 나왔지만 답은 아직 없어요.
