---
title: "\"앤트로픽 래틀, ML 연구 막게 설계\" 감사 보고서 주장"
date: 2026-12-21T18:00:00+09:00
category: agents
post: 2026-12-20-0600-anthropic-research-block-roundup
sources:
  - name: X (@macintogdev)
    url: https://x.com/macintogdev/status/2134722652149358923
    published: 2026-12-20T18:48:36+00:00
  - name: Rattle ML audit (macintog)
    url: https://macintog.github.io/rattle-ml-audit/
    published: 2026-12-20
  - name: GeekNews — "Anthropic은 머신러닝 연구를 막기 위해 Rattle을 설계했다"
    url: https://news.hada.io/topic?id=39413
    published: 2026-12-21T05:37:41+00:00
  - name: GitHub — anthropics/rattle
    url: https://github.com/anthropics/rattle
tweet:
  author: macintog
  handle: macintogdev
  text: "Anthropic designed Rattle to prevent ML research. Less than 36 hours after Anthropic open-sourced its new Rattle language, it announced Opus would actively hinder external LLM pretraining research, on top of weight-level capability caps active since Fable 5.2. This source audit…"
  url: https://x.com/macintogdev/status/2134722652149358923
---

앤트로픽(Anthropic)이 공개한 검증 언어 '래틀(Rattle)'이 처음부터 머신러닝(ML) 작업을 돌리기 어렵게 짜여 있다는 감사 보고서가 12월 20일 나왔어요. 클로드가 요청을 거절하지 않아도 언어 설계 자체가 길을 막는다는 주장인데요. 다만 같은 보고서가 숨은 장치는 찾지 못했다고 적었고, 단순히 덜 만든 연구용 미리보기일 뿐이라는 반론도 나와요.

**무슨 주장이야?**

래틀은 앤트로픽이 12월 18일께 깃허브에 올린 러스트(Rust)식 언어예요. 함수가 맞게 동작한다는 증명을 실제 x86 실행 파일까지 이어 붙이는 게 특징이죠. 감사 보고서는 래틀·증명 검사기 AnTT·x86 모델 저장소의 파일 5만 9,147개를 "적대적 의도가 있다"고 가정하고 훑었다고 밝혔어요. 결론은 ML·GPU 작업을 늦추거나 막는 설계상 '윤곽' 7가지가 서로 맞물려 있다는 것. 양자화에 쓰는 16비트·8비트 소수 형식(f16·bf16·fp8)을 하나도 지원하지 않고, 가중치를 불러올 때 쓰는 mmap 같은 시스템 호출이 막혀 있으며, 아주 작은 수를 0으로 처리하는 설정(FTZ/DAZ)을 금지해 수치 연산이 10~100배 느려진다고 했어요. 큰 텐서를 다루면 64GiB 근처에서 메모리가 터진다는 측정도 넣었어요.

**왜 지금 화제야?**

앤트로픽은 래틀 공개 직후인 12월 18일, 다음 오퍼스부터 클로드가 외부의 LLM 사전학습 연구를 돕지 못하게 막겠다고 발표해 반발을 샀어요. 보고서는 이 시점을 엮어 "장애물이 언어 설계에 박혀 있다"며 이를 '설계상 윤곽 만들기(architectural contouring)'라고 불렀어요.

**어디까지 믿어도 돼?**

보고서 스스로 라이선스는 손대지 않은 아파치 2.0이고, 기본으로 네트워크를 끄며, 외부로 몰래 접속하거나 숨은 프롬프트를 심은 흔적은 없다고 적었어요. 적대적 의도는 감사를 위해 세운 가정이라는 것. 작성자 이름도 밝히지 않았어요. 긱뉴스가 소개한 해커뉴스 토론에서는 이런 빈틈이 의도적 방해가 아니라 유지보수하지 않는 연구용 미리보기의 미완성 기능일 수 있다는 반론이 많았고, 래틀 공동 개발자도 제한 상당수가 지원 범위를 정한 결과라고 답했다고 해요. 래틀 README도 처음부터 x86-64 리눅스만 지원하고 보안 감사를 받지 않았다고 밝혀 두었어요. 앤트로픽의 공식 입장은 아직 없어요.
