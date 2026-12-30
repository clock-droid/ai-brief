---
title: "AI 방어 1달러에 공격 4~57달러…해킹 비용비 첫 측정"
date: 2026-12-30T15:00:00+09:00
category: safety
sources:
  - name: arXiv — Can AI Build What AI Can't Break? Measuring the Offense-Defense Cost Ratio
    url: https://arxiv.org/abs/2612.41524
    published: 2026-12-23T00:00:00+00:00
  - name: X (@maksym_andr)
    url: https://x.com/maksym_andr/status/2137970178482651229
tweet:
  author: Maksym Andriushchenko
  handle: maksym_andr
  text: "New paper with @Reworr_R: Is cybersecurity *now* offense or defense-dominant?\n\nOur results suggest that there is no clear answer: it all depends on the test-time compute (and thus costs) used by the defender and attacker.\n\nMain findings:\n- Using multiple rounds of hardening can https://t.co/vSWkF3XudP"
  url: https://x.com/maksym_andr/status/2137970178482651229
---

AI 시대 사이버 보안은 공격이 유리할까, 방어가 유리할까. 막심 안드리우셴코(Maksym Andriushchenko)와 레워(Reworr)가 이 질문을 돈으로 재 본 논문을 냈는데요. 답은 "정해져 있지 않다, 양쪽이 연산에 얼마를 쓰느냐에 달렸다"예요. 논문은 12월 23일 arXiv에 올라왔고, 저자가 29일 X에 소개했어요.

**어떻게 쟀어?**

AI 방어 에이전트가 웹 애플리케이션의 보안을 일정 금액만큼 손본 뒤, AI 공격 에이전트가 실제 침투 하나를 성공시키는 데 얼마를 쓰는지 쟀어요. AI가 만든 앱과 오픈소스 앱을 크기별로 함께 썼어요. 예전 논쟁이 "AI가 공격을 쉽게 한다"는 사례나 직관에 기댔다면, 이번엔 '방어 1달러 대비 공격 비용'이라는 숫자로 비교한 것.

**결과는?**

방어를 4차례 돌리자 공격 성공 비율이 23~33%에서 2~7%로 떨어졌고, 드는 돈은 앱 하나에 0.43~14.35달러였어요. 가장 크게 줄어든 건 첫 번째 방어 때였어요. 4차례 방어 뒤에는 기본 지시를 받은 공격 에이전트가 방어 1달러당 4~57달러를 써야 침투 하나를 확인했어요. 반대로 공격자가 한 종류의 약점만 파고들게 하면 버그를 더 찾아, 침투 비용이 방어 비용보다 낮아지기도 했어요. 에이전트들은 일부 오픈소스 프로젝트에서 알려지지 않았던 취약점도 찾았다고 해요.

**어디까지 믿어도 돼?**

저자들은 남은 사각지대가 얼마나 되는지 가늠하기 어렵다며 2~7%를 보안 보증으로 읽지 말라고 했어요. 실제로 시험한 오픈소스 앱은 방어 에이전트마다 4차례씩 손본 뒤에도 모두 뚫렸어요. 비용 숫자도 쓴 프롬프트와 에이전트에 따라 달라지는 단일 예비 논문 결과예요.
