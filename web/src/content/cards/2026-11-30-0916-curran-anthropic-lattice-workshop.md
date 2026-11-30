---
title: "커런 \"앤트로픽, MIT 비공개 워크숍서 암호해독 돌파 발표\" 주장"
date: 2026-11-30T09:16:00+09:00
category: safety
post: 2026-11-27-1313-ai-lab-crypto-rumor-roundup
sources:
  - name: X (@AndrewCurran_)
    url: https://x.com/andrewcurran_/status/2127127873802911864
    published: 2026-11-29T19:49:39+00:00
  - name: MLQ.ai — MIT 암호 워크숍, 'Anthropic results' 세션 이름 바꿔
    url: https://mlq.ai/news/mit-crypto-workshop-renamed-its-anthropic-results-panel/
    published: 2026-11-29T23:14:00+00:00
  - name: X (@vinod_mit)
    url: https://x.com/vinod_mit/status/2127039884200468856
    published: 2026-11-29T14:00:01+00:00
  - name: Techmeme (CyberScoop)
    url: https://www.techmeme.com/261129/p15#a261129p15
    published: 2026-11-29T22:25:00+00:00
  - name: X (@dok2001)
    url: https://x.com/dok2001/status/2127167771930743196
    published: 2026-11-29T22:28:12+00:00
  - name: NIST — FIPS 203 (ML-KEM, 격자 기반 키 캡슐화 표준) (배경)
    url: https://csrc.nist.gov/pubs/fips/203/final
tweet:
  author: Andrew Curran
  handle: AndrewCurran_
  text: "Anthropic has made a major breakthrough in theoretical cryptanalysis. The results were presented less than two weeks ago, on November 17th, at an invitation-only gathering called the Lattice Frontier Workshop - convened behind closed doors at MIT CSAIL, with NIST’s post-quantum… pic.twitter.com/QoZZ8YAsyc"
  url: https://x.com/andrewcurran_/status/2127127873802911864
---

'AI 연구소가 암호 돌파를 쥐고 있다'는 소문에 처음으로 회사 이름과 날짜가 붙었어요. AI 소식을 전해 온 앤드루 커런(Andrew Curran)이 11월 29일 X에서, 앤트로픽(Anthropic)이 '이론 암호해독'의 큰 돌파를 11월 17일 MIT 컴퓨터과학·AI 연구소(CSAIL)의 초청제 비공개 모임에서 발표했다고 주장했어요. 다만 앤트로픽은 아무 발표도 하지 않았고, 무엇이 발표됐는지는 공개된 자료가 없어요.

**무엇을 근거로 댔어?**

커런이 든 근거는 워크숍 일정표예요. '래티스 프런티어 워크숍(Lattice Frontier Workshop)'의 둘째 날 정오에 "앤트로픽 결과 이해하기(Understanding the Anthropic results)"라는 30분 세션이 있었는데, 지금은 "토론(Discussion)"으로 바뀌었다는 것. MLQ.ai가 워크숍 사이트의 GitHub 기록을 확인해 보니, 주최자 중 한 명인 자코모 펜치(Giacomo Fenzi)가 11월 16일 "미정" 자리를 그 제목으로 바꿨고 29일 "토론"으로 다시 바꿨어요. 두 번 다 설명 없는 커밋이었고, 발표자 이름은 없었어요. 커런은 또 일정표에 이름이 오른 학계 주최자·발표자 14명이 모두 하루 전 출범한 '암호 사고 검토 그룹(CIRG)' 창립 회원이라고 짚었어요.

**전문가들은 뭐라고 해?**

워크숍을 연 MIT 비노드 바이쿤타나탄(Vinod Vaikuntanathan) 교수는 같은 날 X에서 소문 중 "일부는 부풀려졌고 일부는 완전히 틀렸다"고 썼어요. 그러면서도 지금까지 암호의 안전을 받친 큰 근거가 "사람들이 깨려다 실패해 왔다는 사실"이었다며, 이제는 그것만 믿을 수 없다고 했어요. 커런은 이를 격자 암호 쪽에서 최신 기록을 바꿨지만 실제 시스템을 공격할 수준은 아닌 결과로 읽었어요. 클라우드플레어(Cloudflare) CTO 데인 크네히트(Dane Knecht)는 지난 12개월 사람이 보낸 HTTPS 요청의 72%가 이미 양자내성 키 합의를 썼다며, 서버 인증서 쪽도 2027년 첫 적용을 목표로 바꾸고 있다고 밝혔어요.

다만 격자 문제는 RSA가 아니라 새 양자내성 표준(ML-KEM 등)이 기대는 바탕이라, 머스크가 언급한 'RSA 해독' 소문과는 다른 이야기예요. 앤트로픽 엔지니어 스티브 와이스(Steve Weis)는 CIRG가 앤트로픽과 무관한 독립 모임이라고 했어요. 커런은 발표가 이르면 월요일(미국 시각 30일) 나올 거라고 내다봤어요.
