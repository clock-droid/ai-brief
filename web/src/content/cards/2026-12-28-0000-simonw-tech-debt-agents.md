---
title: "사이먼 윌리슨 \"코딩 에이전트 쓰고 기술 부채 참을성 확 줄었다\""
date: 2026-12-28T00:00:00+09:00
category: agents
sources:
  - name: Simon Willison — My comment on You Can't Force People to Fix Things
    url: https://simonwillison.net/2026/Dec/27/hn-51072289/
    published: 2026-12-27T10:05:56+00:00
  - name: "Hacker News — You Can't Force People to Fix Things: An Interview with Colin Percival"
    url: https://news.ycombinator.com/item?id=51035138#51072289
---

개발자 사이먼 윌리슨(Simon Willison)이 12월 27일, 코딩 에이전트를 본격적으로 쓰면서 기술 부채(technical debt)를 참는 한도가 "확 내려갔다"고 밝혔어요. FreeBSD 개발자 콜린 퍼시벌(Colin Percival) 인터뷰를 두고 해커뉴스에 단 댓글을 자기 블로그에 옮긴 글이에요.

기술 부채는 당장 빨리 만들려고 대충 짠 코드가 나중에 고칠 일로 쌓이는 것을 빚에 빗댄 말이에요. 윌리슨은 예전엔 이 빚이 개발 시간을 두고 하는 거래였다고 설명했어요. 지금 이득을 보는 대신 나중에 갚는 것. 그런데 이제는 "이 메서드를 새 클래스로 옮기고 테스트·문서·호출하는 곳을 모두 고쳐"라는 한 줄 지시가 곁가지 작업으로 돌아가고, 몇 분 뒤 결과만 검토하면 된다는 거예요. 갚는 비용이 거의 사라지니 빚을 질 이유도 줄었다는 것.

같은 날 아르민 로나허(Armin Ronacher)가 연말 회고에서 개발의 병목이 사람에서 검증 시스템으로 옮겨 갔다고 쓴 것과 같은 방향의 관찰이에요. 다만 윌리슨 개인의 작업 경험이고, 에이전트가 고친 결과를 사람이 검토한다는 전제가 붙어 있어요.
