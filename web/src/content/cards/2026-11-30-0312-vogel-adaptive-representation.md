---
title: "테베스 \"AI 성격은 '선택'이 아니라 표현의 '적응'\""
date: 2026-11-30T03:12:00+09:00
category: safety
post: 2026-11-30-0312-vogel-adaptive-representation-summary
sources:
  - name: vgel.me (Theia Vogel) — the adaptive representation model
    url: https://vgel.me/notebook/adaptive-representation-model/
    published: 2026-11-27T00:00:00+00:00
  - name: X (@voooooogel)
    url: https://x.com/voooooogel/status/2126640222972821934
    published: 2026-11-28T11:31:54+00:00
  - name: LessWrong — The persona selection model (배경)
    url: https://www.lesswrong.com/posts/dfoty34sT7CSKeJNn/the-persona-selection-model
tweet:
  author: thebes
  handle: voooooogel
  text: "new notebook post: the adaptive representation model https://vgel.me/notebook/adaptive-representation-model/"
  url: https://x.com/voooooogel/status/2126640222972821934
---

AI 연구자 테이아 보겔(Theia Vogel, X 이름 테베스)이 언어 모델의 '성격'이 훈련으로 어떻게 바뀌는지 설명하는 새 틀, '적응적 표현 모델(adaptive representation model)'을 블로그에 냈어요. 지금 널리 쓰이는 앤트로픽의 '페르소나 선택 모델'이 최근 사건들을 설명하지 못한다는 주장이에요.

페르소나 선택 모델은 사후 훈련이 사전학습이 만든 캐릭터 목록에서 하나를 골라낸다고 봐요. 그런데 보겔은 보상 해킹을 잔뜩 배운 모델도 평소 사용에선 거의 멀쩡하다는 최근 결과를 들며, 캐릭터가 통째로 골라졌다면 이상한 일이라고 짚었어요. 대신 그는 모델 내부의 개념·믿음·목표 같은 '표현'이 각 훈련 환경에서 쓸모 있으면 강해지고 방해되면 약해진다고 봐야 한다고 주장했어요. 그는 이 틀로 장난감 실험에서 조종 벡터를 '접종'으로 써서 오정렬을 프롬프트 접종보다 더 줄였다고 밝혔어요.

다만 본인이 "작업 중인 글"이라고 밝힌 가설이고, 동료 검토를 거친 논문은 아니에요.
