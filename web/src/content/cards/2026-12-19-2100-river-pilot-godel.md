---
title: "바부슈킨 \"에이전트 팀으로 새 언어 '괴델' 만들어 clang -O3 앞섰다\""
date: 2026-12-19T21:00:00+09:00
category: agents
sources:
  - name: X (@ibab)
    url: https://x.com/ibab/status/2134050033662333058
    published: 2026-12-18T22:15:51+00:00
  - name: X (@ibab) — 리버 파일럿 공개
    url: https://x.com/ibab/status/2133991188344791462
    published: 2026-12-18T18:22:01+00:00
  - name: X (@river_ai_inc)
    url: https://x.com/river_ai_inc/status/2133990482133037533
    published: 2026-12-18T18:19:13+00:00
  - name: X (@ibab) — 증명 시스템 설명
    url: https://x.com/ibab/status/2134051724306649271
    published: 2026-12-18T22:22:34+00:00
  - name: TechCrunch — General Catalyst leads $1.1B round into 2-month-old River AI (배경)
    url: https://techcrunch.com/2026/08/11/general-catalyst-leads-1-1b-round-into-2-month-old-river-ai/
    published: 2026-08-11T00:00:00+00:00
tweet:
  author: Igor Babuschkin
  handle: ibab
  text: "River Pilot allows you to create \"alien technology\" in record time:\nAfter seeing Anthropic's Rattle today I set up this repo for a new programming language and compiler called Gödel. It decisively beats highly optimized C code compiled with clang -O3 on a large suite of 500 https://t.co/jGEzLZSY7U"
  url: https://x.com/ibab/status/2134050033662333058
---

xAI 공동창업자 출신 이고르 바부슈킨(Igor Babuschkin)이 세운 리버 AI(River AI)가 12월 18일, 여러 AI 에이전트를 팀으로 묶어 굴리는 도구 '리버 파일럿(River Pilot)'을 앱째 오픈소스로 공개했어요. 바부슈킨은 같은 날 이 도구로 하루 만에 새 프로그래밍 언어·컴파일러 '괴델(Gödel)'을 만들었고, 큰 벤치마크 모음에서 clang -O3로 최적화한 C 코드를 "확실히 앞선다"고 주장했어요.

**에이전트 '하니스'가 뭐야?**

하니스(harness)는 AI 모델을 감싸서 파일을 읽고 명령을 실행하고 작업을 나누게 해 주는 틀이에요. 클로드 코드나 코덱스 같은 코딩 도구가 대표적이죠. 리버 AI는 직원마다 매일 에이전트 수천 개를 돌리는데, 여러 팀을 동시에 조율하기에 맞는 하니스가 없어 직접 만들었다고 밝혔어요. 바부슈킨은 클로드·코덱스·제미나이·키미 모델을 섞어 쓰고 에이전트를 팀으로 조직해 "전에는 불가능했던 큰 프로젝트"를 한다고 했어요.

**괴델은 어떤 언어야?**

바부슈킨은 앤트로픽이 같은 날 내놓은 검증 언어 '래틀(Rattle)'을 보고 시작했다고 해요(카드: 2026-12-19-0600-anthropic-rattle-verified-language). 괴델에는 컴파일할 때 더 많은 실수를 잡는 증명 시스템이 들어 있고, 증명 결과를 써서 LLVM·gcc보다 더 깊이 최적화한다고 설명했어요. 저장소와 언어 교재도 함께 공개했어요.

**어디까지 믿어도 돼?**

성능 비교는 바부슈킨 본인의 측정이고, 트윗 원문이 잘려 있어 벤치마크 모음의 구성과 차이 폭은 확인되지 않아요. 리버 AI는 8월 제너럴 캐털리스트 주도로 11억 달러를 유치하며 '열린 AI 스택'을 내걸었던 회사예요.
