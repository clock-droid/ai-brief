---
title: "서버 재시작에도 에이전트 대화 이어 가는 터미널 규약 'OSC 7577'"
date: 2026-12-01T18:00:00+09:00
category: agents
sources:
  - name: X (@SemiAnalysis_)
    url: https://x.com/SemiAnalysis_/status/2127531068286742996
    published: 2026-11-30T22:31:48+00:00
  - name: X (@SemiAnalysis_) — 도입 현황
    url: https://x.com/SemiAnalysis_/status/2127531073391218872
    published: 2026-11-30T22:31:50+00:00
tweet:
  author: SemiAnalysis
  handle: SemiAnalysis_
  text: "With agents, a server restart brings back the panes your agents ran in, but not the sessions. tmux, screen, zellij and herdr all stop at the same wall. OSC 7577, a new open terminal protocol from @Superlogical and @herdrdev, is the fix we have been waiting for. (1/5)🧵 https://t.co/R1n2tl7Zqn"
  url: https://x.com/SemiAnalysis_/status/2127531068286742996
---

코딩 에이전트를 터미널 여러 칸에 띄워 돌리는 사람들의 오래된 불편을 고치는 공개 규약이 나왔어요. 반도체 분석사 세미애널리시스(SemiAnalysis)는 11월 30일 X에서, 개발자 슈퍼로지컬(Superlogical)과 터미널 도구 herdr 팀이 낸 'OSC 7577'이 "기다려 온 해법"이라고 소개했어요.

문제는 이랬어요. tmux·screen·zellij 같은 터미널 분할 도구(멀티플렉서)는 서버가 재시작돼도 칸 배치는 되살리지만, 그 안에서 에이전트가 나누던 대화는 되살리지 못해요. 터미널은 칸 안에서 무엇이 돌고 있었는지 모르기 때문이에요. 그래서 재시작할 때마다 칸마다 세션 ID를 찾아 에이전트별 재개 명령을 다시 쳐야 했다고. 도구들은 각자 땜질했어요. tmux-resurrect는 정해진 프로그램 목록만 다시 실행하고, zellij는 돌던 명령을 추측하고, herdr 첫 버전은 에이전트마다 재개 옵션을 손으로 관리하다 자꾸 깨졌다고 해요.

OSC 7577은 반대로 프로그램이 터미널에 "지금 이 대화를 하고 있다"고 알려 주는 방식이에요. 세미애널리시스의 도구 렉스(Rex)에서는 클로드 코드(Claude Code)가 시작할 때 작은 훅이 대화 정보를 터미널에 넘기고, 재시작 뒤 같은 칸에서 같은 대화로 다시 열린다고. pi는 1.7.0에서 지원을 넣었고 herdr가 다음이며, opencode에는 지원 요청(PR)이 올라가 있다고 해요. 다만 세미애널리시스가 자기 도구를 함께 소개한 글이고, OpenAI 코덱스 쪽 지원은 아직 없어요.
