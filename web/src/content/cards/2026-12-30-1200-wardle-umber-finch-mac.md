---
title: "워들 \"클로드 기기 검사, 스파이웨어는 아니다\""
date: 2026-12-30T12:00:00+09:00
category: safety
sources:
  - name: "Objective-See — Umber Finch: Reverse engineering Claude Desktop anti-fraud code on macOS"
    url: https://objective-see.org/blog/blog_0x8B.html
    published: 2026-12-28
  - name: Techmeme
    url: https://www.techmeme.com/261229/p23#a261229p23
    published: 2026-12-29T23:50:01+00:00
  - name: X (@objective_see)
    url: https://x.com/objective_see/status/2137775491386093746
tweet:
  author: Objective-See Foundation
  handle: objective_see
  text: "The initial analysis of @AnthropicAI 's Umber Finch focused on Windows. 🐦 But just how nosy was Claude on macOS? 🍎❔ We did a little reversing to see what Claude's hidden device check could learn about your Mac 👀 https://t.co/pcFwINeDkK"
  url: https://x.com/objective_see/status/2137775491386093746
post: 2026-12-29-1200-claude-desktop-device-check-roundup
---

맥 보안 연구자 패트릭 워들(Patrick Wardle)이 클로드 데스크톱의 숨은 기기 검사 '엄버 핀치(Umber Finch)'를 맥에서 뜯어본 결과, 수집할 수 있는 정보는 많았지만 "전통적 의미의 스파이웨어로 분류하진 않겠다"고 결론 냈어요. 비영리 재단 오브젝티브-시(Objective-See) 블로그에 12월 28일 올린 분석이에요.

**무엇을 볼 수 있었나?**

지금까지 퍼진 분석은 윈도판이었고, 맥에서도 같은지는 빈칸이었는데요. 워들은 서버가 내려 주는 열쇠가 없어 암호화된 본체는 풀지 못했지만, 암호화되지 않은 자바스크립트에서만 기기 정보 37개 항목을 찾았어요. 맥OS 버전, CPU·메모리·GPU, 화면, 시간대·언어, 배터리 여부, 자리 비움 시간, 화면 잠금 여부 같은 것들이에요. 요청이 오면 5초 동안 키보드·마우스 입력 '횟수'도 셌지만 어떤 키인지는 기록하지 않았다고. 서버가 요청한 항목만 골라 보내는 구조였어요.

**핵심은 보안 칩에 묶인 열쇠**

앱은 맥의 보안 칩 시큐어 엔클레이브(Secure Enclave)에 열쇠를 만들어 앤트로픽이 낸 문제에 서명할 수 있었어요. 일련번호 없이도 '전에 본 그 맥'인지 알아볼 수 있는 방식인 것. 워들은 같은 공개 키가 계정 100개에서 나온다면 계정 농장을 의심할 만하다며, 앤트로픽 설명이 "꽤 그럴듯하다"고 봤어요. 코드가 빠졌다는 새 버전 20.3155.2에서 관련 파일이 실제로 사라진 것도 확인했어요.

다만 암호화된 부분이 맥에서 무엇을 요청했는지, 사용자 이름이 들어간 폴더 경로가 실제로 전송됐는지는 확인할 수 없었다고 밝혔어요.
