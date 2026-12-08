---
title: "미국 연방법 30만 조항 Lean으로 옮겨 \"논리 오류 2,365건\""
date: 2026-12-08T12:00:00+09:00
category: tech
sources:
  - name: Lexifina — Formally detecting logical errors in US law (앨런 야히야)
    url: https://lexifina.com/blog/logical-errors-in-us-law
    published: 2026-12-05T00:00:00+00:00
  - name: X (@lexifinadotcom)
    url: https://x.com/lexifinadotcom/status/2129733723381706938
tweet:
  author: Lexifina
  handle: lexifinadotcom
  text: "We formalised US federal law in Lean. 302,443 sections of the Constitution, the US Code and the Code of Federal Regulations. 1.2 million cross-references and 2.2 million rules were used to identify logical errors, each traced to the law that introduced it. We also demonstrated https://t.co/KyEPlZK8yD"
  url: https://x.com/lexifinadotcom/status/2129733723381706938
---

법률 AI 회사 렉시피나(Lexifina)가 지금 효력이 있는 미국 연방법 전체를 증명 검사 언어 Lean으로 옮겨, 서로 어긋나는 조항 2,365건을 찾았다고 밝혔어요. 헌법·연방법전(US Code)·연방규정집(CFR)의 30만 2,443개 조항과 260만 개 하위 항목이 대상이에요.

Lean은 원래 수학 증명을 기계로 검사하는 데 쓰이는데요. 렉시피나는 조항 사이 상호 참조 121만 4,903개가 모두 실제로 있고 효력 있는 조항을 가리키는지 Lean으로 검사했고, 조항 문장을 의무·허용·정의·처벌 같은 규칙 217만 5,207개로 바꿔 충돌을 찾았어요. 찾은 오류의 대부분(2,290건)은 숫자·규칙·정의가 서로 동시에 성립할 수 없는 경우였어요. 충돌 테스트 인형의 가슴 변형 한도가 38.0mm로 적혀 있는데 인치 환산은 1.50과 1.46 두 가지로 나오는 식이고, 한 돼지 항생제의 도축 전 휴약 기간이 5일과 24시간으로 엇갈리기도 했어요. 2014년 국립공원 법을 다른 편으로 옮긴 뒤 옛 번호를 가리키는 참조가 286개 남았다고.

다만 Lean으로 '증명'된 건 없는 조항 참조나 겹친 번호 같은 구조 오류뿐이에요. 규칙끼리의 충돌은 사람이 읽고 다시 읽어 확인한 것이라 회사 자체 판단이고, 외부 검증은 없어요. 법률 소프트웨어를 파는 회사의 '의견' 글이고, 어떤 AI를 썼는지도 밝히지 않았어요.
