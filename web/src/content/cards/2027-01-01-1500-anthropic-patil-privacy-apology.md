---
title: "앤트로픽 엔지니어링 총괄 \"사생활 사고 두 건, 사과\"…시프트엔 2024년 6월부터 대화 제목"
date: 2027-01-01T15:00:00+09:00
category: safety
post: 2026-12-29-1200-claude-desktop-device-check-roundup
sources:
  - name: X (@AnthropicAI) — 라훌 파틸 사과문
    url: https://x.com/anthropicai/status/2138823724597948788
    published: 2027-01-01T02:24:48+00:00
  - name: Claude Help Center — Chat titles and location data erroneously shared with our fraud prevention provider
    url: https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider
  - name: Techmeme
    url: https://www.techmeme.com/261231/p27#a261231p27
    published: 2027-01-01T04:15:02+00:00
  - name: AI타임스 — 앤트로픽, 이번엔 외부 업체에 클로드 대화 제목 전송...건강 상담까지 포함
    url: https://www.aitimes.com/news/articleView.html?idxno=219082
    published: 2027-01-01T02:46:26+00:00
tweet:
  author: Anthropic
  handle: anthropicai
  text: "Hi, I am Rahul Patil and I lead engineering here at Anthropic. I’ve been going deep with the team on all the questions around user privacy and our anti-fraud systems the past few days. It’s been a tough process, and we’ve found some mistakes. I feel those deeply as the head of…"
  url: https://x.com/anthropicai/status/2138823724597948788
---

앤트로픽(Anthropic)이 클로드 대화 제목을 사기 탐지 업체 시프트(Sift)에 보냈다는 주장을 사실로 인정하고, 엔지니어링 총괄이 공식 계정으로 사과했어요. 인정한 범위는 처음 주장보다 넓었어요. 웹과 데스크톱의 클로드에선 2024년 6월부터 2026년 12월까지 대화 제목이 넘어갔다고.

**무엇을 인정했어?**

앤트로픽은 고객센터 공지에서 가짜 계정·사기를 잡으려고 쓰는 시프트에 대화·프로젝트·아티팩트 제목을 "의도치 않게" 보냈다고 밝혔어요. 제목은 대개 클로드가 자동으로 붙인 짧은 요약이지만, 질문을 글자 그대로 옮기거나 이용자가 직접 고친 것일 수도 있어요. 대화 전체는 보내지 않았다고 했어요. 기간은 제품마다 달라요. 웹·데스크톱 클로드는 전 요금제에서 2024년 6월~2026년 12월, 데스크톱 안의 클로드 코드는 2026년 1~12월, 웹의 클로드 코드는 2026년 1~5월이에요. API, 아마존 베드록 같은 클라우드 경유 이용, 터미널용 클로드 코드, 정부용 클로드에선 보내지 않았다고.

제목만이 아니었어요. 미리 채운 질문이 들어간 링크로 클로드를 열면 그 질문이 주소에 담겨 갔고, 개발자 콘솔에선 검색어나 공유된 플레이그라운드 질문 앞부분이 갔을 수 있다고 했어요. 2025년 9월~2026년 7월에 나온 모바일 앱에선 위치 권한을 준 이용자의 기기 위치를 시프트가 모았을 수 있다고도 했고요. 시프트는 이 제목을 모델 학습에 쓰지 않았고 데이터를 지우는 중이라고 앤트로픽은 전했어요.

**사과문엔 뭐가 담겼어?**

엔지니어링 총괄 라훌 파틸(Rahul Patil)은 1월 1일 "지난주 사생활 사고 두 건을 공개했는데, 여러분은 아마 우리보다 다른 곳에서 먼저 읽었을 것이고 우리는 너무 느렸다"며 개인적으로 사과했어요. 두 건은 기기 검사 '엄버 핀치'와 이번 시프트 전송이에요. 앞으로 몇 주 안에 지킬 사생활 원칙을 공개하고, 모든 외부 업체 관계와 자체 데이터 수집을 감사해 필요 없는 건 없애고, 이 분야 인력·인프라 투자를 늘리겠다고 약속했어요.

다만 X의 커뮤니티 노트는 이 일을 "최근의 실수"로 표현한 데 반론을 달았어요. 대화 제목 전송은 2024년 6월부터였고 두 건 모두 외부 발견으로 드러났다는 것. 앤트로픽은 시프트 외 다른 전송이 더 나오면 공지를 고치겠다고 했어요.
