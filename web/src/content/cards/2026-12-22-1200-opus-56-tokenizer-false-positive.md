---
title: "오퍼스 5.6, '토크나이저 짜 줘'에 막혔다 풀렸다"
date: 2026-12-22T12:00:00+09:00
category: safety
post: 2026-12-20-0600-anthropic-research-block-roundup
sources:
  - name: GeekNews — Claude, BPE 토크나이저 작성 도중 "안전 분류기가 응답을 막았다"
    url: https://news.hada.io/topic?id=39467
    published: 2026-12-22T00:37:30+00:00
  - name: Hacker News — Claude Opus 5.6 tokenizer refusal
    url: https://news.ycombinator.com/item?id=50999400
  - name: Anthropic — Introducing Claude Opus 5.6 and Claude Sonnet 5.6
    url: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
    published: 2026-12-21T19:37:50+00:00
---

클로드 오퍼스 5.6(Claude Opus 5.6)이 출시 하루 만에 "토크나이저 하나 짜 줘" 같은 평범한 요청을 안전 분류기로 막은 사례가 해커뉴스에 올라왔어요. 그런데 거의 같은 요청이 다른 대화에서는 그대로 통과해, 앤트로픽(Anthropic)의 LLM 사전학습 연구 차단이 실제로 어디에 선을 긋는지 혼란이 커지고 있어요.

한 사용자가 "Write me a tokenizer."라고만 입력하자, 클로드는 스스로 바이트 단위 BPE 방식을 골라 짜기 시작했다가 안전 분류기가 응답을 멈췄다고 설명했어요. 오탐일 수 있다고 인정하면서, 대신 소스 코드를 쪼개는 렉서(lexer)는 써 줄 수 있다고 제안했다고. 토크나이저는 글을 모델이 읽는 단위(토큰)로 쪼개는 프로그램인데, BPE는 자주 붙어 나오는 글자 쌍을 하나로 합쳐 가며 단위를 만드는 대표 방식이에요. 반면 마침표만 뺀 같은 요청에선 순수 파이썬 BPE 토크나이저를 짜고 테스트까지 돌려 파일을 건넸어요. 중간 추론 설정에서는 된다는 경험담과, 최고 설정 오퍼스에서만 막혔다는 경험담이 섞여 있어요.

앤트로픽은 출시 발표문에서 사전학습 데이터·토크나이저·모델 구조·옵티마이저·스케일링 관련 요청을 오퍼스 5.5로 돌린다고 밝히고, 분류기가 보수적이라 처음엔 오탐이 있을 수 있다고 미리 적었어요. 이번 사례에 대한 앤트로픽의 답은 아직 없어요. 공개된 대화만으로는 실제로 모델이 바뀌었는지, 무엇이 차이를 만들었는지 확인할 수 없다는 지적도 토론에서 나왔어요.
