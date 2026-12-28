---
title: "앤트로픽 \"계정 팜 잡으려던 시험\"…클로드 데스크톱 탐지 테스트 중단"
date: 2026-12-28T15:00:00+09:00
category: safety
sources:
  - name: X (@addyosmani)
    url: https://x.com/addyosmani/status/2137276318526148657
    published: 2026-12-27T19:55:57+00:00
  - name: Hacker News — Anthropic engineer confirms putting a trojan in Claude Desktop
    url: https://news.ycombinator.com/item?id=51080837
    published: 2026-12-28T02:32:15+00:00
  - name: GeekNews — Anthropic이 Claude Desktop에서 이용 권한 재판매를 탐지하는 테스트를 종료함
    url: https://news.hada.io/topic?id=39849
    published: 2026-12-28T03:46:47+00:00
tweet:
  author: Addy Osmani
  handle: addyosmani
  text: "This was a test on some Claude Desktop accounts to help us catch account farms and people who resell access to Claude, which is against our policy. It didn’t read your chats and we’ve turned off the test. We’ll share more about how it works if we decide to make this part of our…"
  url: https://x.com/addyosmani/status/2137276318526148657
---

앤트로픽(Anthropic)이 클로드 데스크톱(Claude Desktop) 일부 계정에서 돌리던 탐지 시험을 껐어요. 앤트로픽의 애디 오스마니(Addy Osmani)는 12월 27일 X에 이 시험이 계정을 대량으로 만들어 돌리는 '계정 팜'과 클로드 이용 권한을 되파는 사람을 잡기 위한 것이었고, 대화 내용은 읽지 않았다고 밝혔어요. 정식 악용 방지 수단으로 쓰기로 하면 작동 방식을 공개하겠다고 했고요.

해명이 나온 건 앱 안에서 정체를 알 수 없는 기능이 발견돼 반발이 커졌기 때문이에요. 해커뉴스에선 이 글이 "트로이 목마를 심었다고 확인했다"는 제목으로 680점 넘게 받았는데요. 이용자들은 앱에 암호화된 파일이 들어 있었고 복호화 키는 서버가 기능을 켤 때만 내려보내며, 앤트로픽에 돌려보내는 보고서도 암호화돼 무엇이 전송되는지 확인할 수 없었다고 주장했어요. 반면 사기 방지용 기기 식별(핑거프린팅) 수준이라 트로이 목마는 과장이라는 반론도 같은 토론에 나왔어요.

다만 무엇을 수집했는지는 앤트로픽이 아직 밝히지 않았고, 파일 구조에 대한 설명은 해커뉴스 이용자들의 분석이에요. 앤트로픽은 이달 사전학습 연구 차단 등으로 연구자 사이에서 신뢰 논란을 겪고 있어, 탐지 방식을 정식으로 공개할지가 다음에 볼 대목이에요.
