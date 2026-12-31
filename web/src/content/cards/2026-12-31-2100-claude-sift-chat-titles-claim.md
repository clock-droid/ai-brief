---
title: "\"클로드, 사기 탐지업체 시프트에 대화 제목 보내\" 주장"
date: 2026-12-31T21:00:00+09:00
category: safety
post: 2026-12-29-1200-claude-desktop-device-check-roundup
sources:
  - name: X (@davidrbellamy)
    url: https://x.com/davidrbellamy/status/2138458339247833340
    published: 2026-12-31T02:12:53+00:00
  - name: X (@kimmonismus) — 독립 확인과 반론
    url: https://x.com/kimmonismus/status/2138591005092024606
    published: 2026-12-31T11:00:03+00:00
  - name: Techmeme
    url: https://www.techmeme.com/261231/p7#a261231p7
    published: 2026-12-31T10:45:01+00:00
  - name: Anthropic Trust Center — Subprocessors (배경)
    url: https://trust.anthropic.com/subprocessors
tweet:
  author: David Bellamy
  handle: davidrbellamy
  text: "I had already stopped using Claude, but I just found a third-party fraud tracker that Claude installed unknown to me - Sift Science - disguised under an anthropic domain ( https://t.co/3qJLBN2gly ). My Mac’s local cache proves that across hundreds of background requests, Sift was…"
  url: https://x.com/davidrbellamy/status/2138458339247833340
---

클로드 데스크톱(Claude Desktop)의 기기 검사 '엄버 핀치' 논란이 가라앉기도 전에, 이번엔 앤트로픽(Anthropic)이 외부 사기 탐지 업체 시프트(Sift)의 추적 스크립트를 앤트로픽 주소 아래 숨겨 돌렸고, 여기에 비공개 대화 제목까지 넘어갔다는 주장이 나왔어요. 다만 아직 앤트로픽의 공식 답은 없고, 두 번째로 확인에 나선 이용자는 대화 제목은 찾지 못했다고 했어요.

**무엇을 주장했어?**

연구자 데이비드 벨라미(David Bellamy)는 12월 31일 X에서, 자기 맥에 남은 클로드 앱 캐시를 보면 s-cdn.anthropic.com이라는 앤트로픽 하위 주소로 시프트 스크립트가 실렸다고 주장했어요. 그에 따르면 수백 건의 백그라운드 요청에 클로드 계정 ID, 맥의 상세한 하드웨어 지문, 특정 대화 주소, 그리고 건강 상담처럼 민감한 내용이 드러나는 비공개 대화 제목이 평문으로 담겼다고. 시프트 자체는 숨은 업체가 아니에요. 앤트로픽 신뢰 센터의 하위 처리자 목록에 '사기·악용 탐지' 용도로, 정부용을 뺀 모든 제품에 쓰인다고 올라 있어요. 쟁점은 업체가 있었느냐가 아니라 무엇까지 보냈느냐인 것.

**다른 사람도 확인했어?**

X 이용자 키모니스무스(@kimmonismus)가 자기 맥을 따로 조사해 일부를 확인했어요. 9월 27일부터 12월 30일까지 시프트로 간 요청 14건을 찾았고, 12월 요청 11건 모두에 자기 계정 고유번호가, 94일 동안 같은 오디오·GPU 지문이, 화면 해상도·CPU 스레드 수·메모리·시간대와 페이지 제목·주소가 담겼다고 했어요. 하지만 자기 캐시에선 비공개 대화 제목이나 개별 대화 주소를 못 찾았다고 했는데요. 클로드 앱 코드에서 대화 페이지에 'titleCarriesUserContent'라는 표시를 붙여 시프트 페이지 조회 기록을 막는 장치를 찾았다는 거예요. 벨라미가 공개한 기록은 9월 11일 것이고, 이 장치는 그가 12월 30일 살펴본 코드에 있었어요.

**어디까지 믿어도 돼?**

두 사람 모두 자기 기기 캐시를 근거로 한 개인 분석이에요. 대화 제목 전송이 예전 버전에서만 있었던 일인지, 몇 명이 해당되는지, 이미 보낸 제목은 지웠는지는 키모니스무스도 앤트로픽에 묻고 싶은 질문으로 남겼어요. 앤트로픽의 답이 나오는지가 다음에 볼 대목이에요.
