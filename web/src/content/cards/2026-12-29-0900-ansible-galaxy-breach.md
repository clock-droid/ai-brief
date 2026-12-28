---
title: "앤서블 갤럭시 뚫렸다…12월 7일 이후 설치한 컬렉션 점검해야"
date: 2026-12-29T09:00:00+09:00
category: tech
sources:
  - name: Lava — Lava Research Team Uncovers Major Breach of Ansible's Official Registry
    url: https://lava.security/blog/ansible-galaxy-compromise
    published: 2026-12-28T00:00:00+00:00
  - name: X (@yakirkad)
    url: https://x.com/yakirkad/status/2137569814906384634
    published: 2026-12-28T15:22:12+00:00
  - name: X (@geerlingguy)
    url: https://x.com/geerlingguy/status/2137592775579431396
    published: 2026-12-28T16:53:26+00:00
  - name: Techmeme
    url: https://www.techmeme.com/261228/p21#a261228p21
    published: 2026-12-28T20:04:04+00:00
tweet:
  author: Yakir Kadkoda
  handle: yakirkad
  text: "Our @lavasecurity research team uncovered a major breach of Ansible’s official registry. The compromise opens the door to a global supply chain attack targeting infrastructure automation. Red Hat has publicly confirmed the incident and taken the registry offline to contain the… pic.twitter.com/7p8CxYpKrn"
  url: https://x.com/yakirkad/status/2137569814906384634
---

서버 설정 자동화 도구 앤서블(Ansible)의 공식 코드 저장소 '앤서블 갤럭시(Ansible Galaxy)'가 공격자에게 뚫렸어요. 보안 회사 라바(Lava) 연구팀이 12월 28일 블로그에서, 공격자가 아직 알려지지 않은 취약점(제로데이)으로 12월 7일 갤럭시의 운영 인프라에 들어왔다고 밝혔어요. 라바는 26일 침해 흔적을 찾아 레드햇(Red Hat) 제품 보안팀에 알렸고, 갤럭시는 그날부터 내려가 있어요. 레드햇은 신고를 확인하고 조사 중이라고 했어요.

앤서블은 "서버 수백 대에 이 패키지를 깔고 이 설정을 적용하라"는 작업을 코드로 적어 자동으로 돌리는 도구예요. 갤럭시는 그 작업 묶음(컬렉션·롤)을 내려받는 곳인데, 수천 개 컬렉션에 내려받기가 수억 번에 이르러요. 걱정은 여기서 나와요. 믿고 쓰던 컬렉션에 악성 업데이트가 끼어 들어가면, 그걸 내려받은 회사의 운영 서버에서 그대로 실행될 수 있다는 것. 앤서블 컬렉션을 여럿 관리해 온 개발자 제프 기어링(Jeff Geerling)도 "사람들이 갤럭시로 설치한 컬렉션으로 운영 인프라를 배포한다"며 파장을 우려했어요.

라바는 12월 7일 이후 갤럭시에서 직접, 또는 CI 파이프라인·사내 미러·캐시를 거쳐 받은 컬렉션을 모두 찾아 SHA-256 체크섬을 승인 당시 값과 견줘 보라고 권했어요. 버전을 고정해 둔 것만으로는 받은 코드가 검토한 코드와 같다는 보장이 없다고. 설명되지 않는 차이가 있으면 그 컬렉션이 돈 시스템을 침해된 것으로 보고 자격 증명을 바꾸라고 했어요.

다만 라바는 레드햇과 공개 시점을 맞추느라 취약점이 무엇인지, 실제로 바뀐 컬렉션이 있는지는 아직 밝히지 않았어요. 공격 속도가 빨라 AI 도구를 썼을 가능성도 있다고 했지만 확인된 사실은 아니에요.
