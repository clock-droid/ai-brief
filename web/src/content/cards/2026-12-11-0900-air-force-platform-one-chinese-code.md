---
title: "美 공군, AI 회사가 中 코드 찾아내자 소프트웨어 플랫폼 잠갔다"
date: 2026-12-11T09:00:00+09:00
category: society
sources:
  - name: Reuters — Air Force locks down software delivery platform after discovery of Chinese code
    url: https://www.reuters.com/technology/air-force-locks-down-software-delivery-platform-after-discovery-of-chinese-code-2026-12-10/
    published: 2026-12-10
  - name: CNA (로이터 기사 게재) — US Air Force restricts software delivery platform after Chinese code discovery, sources say
    url: https://www.channelnewsasia.com/business/exclusive-us-air-force-restricts-software-delivery-platform-after-chinese-code-discovery-sources-say-6708601
    published: 2026-12-10
  - name: "Techmeme — Sources: the US Air Force restricted access to its software delivery platform (Reuters)"
    url: https://www.techmeme.com/261210/p39#a261210p39
    published: 2026-12-10T20:27:25+00:00
---

미국 공군이 핵심 소프트웨어 배포 플랫폼 '플랫폼 원(Platform One)' 접근을 막았다고 로이터가 12월 10일 소식통 두 명을 인용해 단독 보도했어요. 국가안보 분야 AI 회사 아메리칸 인텔리전스(American Intelligence)가 11월쯤 그 안에서 중국 회사 코드를 찾아 군에 알린 뒤 일이에요. 로이터는 잠금이 이 발견 때문인지는 확인하지 못했지만, 한 소식통은 계획에 없던 보안 조치였다고 했어요.

**무엇이 발견됐어?**

플랫폼 원의 핵심은 '아이언 뱅크(Iron Bank)'인데요. 프로그램과 그 실행에 필요한 부품을 미리 검증해 묶어 둔 상자(하드닝된 컨테이너 이미지) 모음이에요. 현장 개발자가 검증 안 된 오픈소스를 쓰지 않고 이 상자를 조립해 쓰라는 취지였던 것. 아메리칸 인텔리전스는 11월 27일 블로그에서 AI로 살펴보니 이 상자 22개가 알리바바·텐센트·화웨이·바이두가 공개한 코드에 기대고 있었다고 밝혔어요. 미국 사이버보안청(CISA)이 '실제 공격에 쓰이는 중'으로 분류한 취약점이 든 부품과 러시아 얀덱스 코드도 있었다고. 이들 회사가 악성 업데이트를 내면 국방부 시스템까지 흘러들 수 있다는 게 회사 주장이에요. 소식통에 따르면 아이언 뱅크는 공개 인터넷에서 내려졌고 일부 협력 업체의 접근권이 취소됐어요.

**어디까지 믿어도 돼?**

국방부는 성명에서 "계획된 업그레이드"이며 핵심 임무엔 영향이 없다고 했어요. 반면 공군 최고소프트웨어책임자 출신 니콜라 샤일란(Nicolas Chaillan)은 "모두가 그게 아니란 걸 안다"고 했어요. 뉴욕대 저스틴 캅포스(Justin Cappos) 교수는 오픈소스에 예상 못 한 의존 코드가 섞이는 건 흔한 일이라 "보이는 것만큼 황당하진 않다"면서도 걷어 내는 편이 낫다고 했어요. 공군이 보안 문제로 큰 IT 시스템을 막은 건 두 달 새 두 번째로, 지난달엔 플랫폼 원을 품은 클라우드 원이 침해로 잠겼어요.
