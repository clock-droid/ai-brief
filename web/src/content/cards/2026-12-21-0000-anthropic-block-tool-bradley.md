---
title: "앤트로픽 트래픽 막는 도구 등장…브래들리 \"경쟁사 늦추기\""
date: 2026-12-21T00:00:00+09:00
category: safety
post: 2026-12-20-0600-anthropic-research-block-roundup
sources:
  - name: X (@herbiebradley)
    url: https://x.com/herbiebradley/status/2134411151958278615
    published: 2026-12-19T22:10:48+00:00
  - name: GeekNews — 웹사이트에서 Anthropic 트래픽 차단하기
    url: https://news.hada.io/topic?id=39354
    published: 2026-12-20T13:33:17+00:00
tweet:
  author: Herbie Bradley
  handle: herbiebradley
  text: "Obviously AI will have some capabilities that are natsec relevant, like bio, cyber, cryptography, etc and need to be held back. But ML R&D capabilities are further steps removed from most threat models—Opus 6 won't even know any of Anthropic's frontier secrets! So I view this particular move as more aimed at preventing other (mainly US) AI companies from moving faster."
  url: https://x.com/herbiebradley/status/2134411151958278615
---

앤트로픽이 다음 오퍼스부터 클로드의 LLM 사전학습 연구 지원을 막겠다고 한 데 대한 반발이 실제 행동으로 이어지고 있어요. 12월 20일 긱뉴스에는 앤트로픽이 등록한 자율 시스템 번호(ASN)와 공개한 크롤러·서비스 IP 주소를 기준으로 서버에 들어오는 앤트로픽 트래픽을 통째로 막는 도구 'Robotic'이 소개됐어요. 리눅스 방화벽(nftables)과 클라우드플레어 방화벽(WAF) 규칙을 제공하고, 만든 이는 자체 연구 모델엔 제한이 없으면서 외부 사용자의 AI 연구만 막는 정책에 반발해 만들었다고 밝혔어요. 전날엔 앤트로픽만 권리에서 빼는 'MITNC' 라이선스가 나왔어요.

비판 논리도 하나 더해졌어요. 허비 브래들리(Herbie Bradley)는 X에서 생물·사이버·암호처럼 국가안보와 직결된 능력은 막아야 하지만, ML 연구 능력은 대부분의 위협 시나리오에서 한 단계 떨어져 있다고 썼어요. 다음 오퍼스는 앤트로픽의 최첨단 비밀을 알지도 못하니, 이번 조치는 다른(주로 미국) AI 회사를 늦추는 쪽에 가깝다는 것. 발표 글에 비용·편익 비교가 없다는 점을 근거로 들었고, 이런 기준은 캘리포니아 주법이 아니라 연방 행정부가 정해야 한다고 했어요.

앤트로픽은 아직 반발에 따로 답하지 않았어요. 차단 도구를 실제로 쓰는 사이트가 얼마나 되는지도 알려지지 않았어요.
