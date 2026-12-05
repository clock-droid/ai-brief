---
title: "OpenAI·앤트로픽 공동 성명 \"미공개 모델이 암호 약점 찾았다\" 확정"
date: 2026-12-06T06:00:00+09:00
category: safety
post: 2026-11-27-1313-ai-lab-crypto-rumor-roundup
sources:
  - name: OpenAI — Joint statement from OpenAI and Anthropic on recent advances in cryptography
    url: https://openai.com/index/joint-statement-recent-advances-cryptography
    published: 2026-12-05T09:00:00+00:00
  - name: Anthropic — Joint statement from Anthropic and OpenAI on recent advances in cryptography
    url: https://www.anthropic.com/news/joint-statement-cryptography
    published: 2026-12-05
  - name: X (@AnthropicAI)
    url: https://x.com/AnthropicAI/status/2129264898932899987
  - name: The Decoder
    url: https://the-decoder.com/openai-and-anthropic-confirm-unreleased-ai-models-found-weak-spots-in-internet-encryption-prompting-a-mid-2027-upgrade/
    published: 2026-12-05T20:04:56+00:00
  - name: Scott Aaronson — BQP lives another day!
    url: https://scottaaronson.blog/?p=10454
    published: 2026-12-05
  - name: X (@markchen90) — 마크 첸, OpenAI 최고연구책임자
    url: https://x.com/markchen90/status/2129274484528136675
  - name: Techmeme (뉴욕타임스 헤드라인) — NSA asked OpenAI and Anthropic to pause cryptography research (배경)
    url: https://www.techmeme.com/261203/p57#a261203p57
    published: 2026-12-03T19:50:01+00:00
tweet:
  author: Anthropic
  handle: AnthropicAI
  text: "Joint statement from Anthropic and OpenAI on recent advances in cryptography https://t.co/LLcLRz2ghQ"
  url: https://x.com/AnthropicAI/status/2129264898932899987
---

OpenAI와 앤트로픽(Anthropic)이 12월 5일 공동 성명을 내고, 두 회사 연구진이 출시 전 모델을 시험하다가 인터넷을 지키는 일부 암호에서 각각 약점을 찾았다고 처음으로 회사 이름을 걸고 확인했어요. 2주 넘게 '연구소가 암호 돌파를 쥐었다'는 소문과 정부·업계의 간접 신호만 있었는데, 이제 당사자가 발견 자체는 사실이라고 못 박은 것. 다만 어느 알고리즘인지, 어떻게 찾았는지는 여전히 밝히지 않았어요.

**성명에 뭐가 담겼어?**

두 회사는 약점이 암호 밑에 깔린 수학에 있고 처음부터 존재해 온 것이라고 했어요. 그러면서 "이 발견은 NIST의 양자내성 표준에 영향을 주지 않으며, 대중에게 당장의 위협도 아니다"라고 적었어요. 발견은 곧바로 미국 정부에 알렸고, 무엇을 언제 공개할지도 정부와 함께 정해 왔다고 해요. 12월 2일 NSA 발표가 언급한 발견이 바로 이것이라는 것. 또 앤트로픽이 11월 30일 낸 격자 암호 논문들과는 관련이 없다고 선을 그었어요.

일정도 바뀌었어요. 두 회사는 자사 시스템의 양자내성 암호 전환 목표를 몇 년 뒤에서 2027년 상반기로 당기고, 핵심 시스템은 그보다 먼저 끝내겠다고 했어요. 양자내성 표준은 다른 수학 원리에 기대고 있어 이번 약점을 공유하지 않는다는 설명이에요. 발견 내용은 접근을 제한하고, 방법과 정확한 발견 시점은 공개하지 않으며, 가장 강한 모델의 보안을 높이고 상용·내부 모델이 널리 쓰이는 암호를 공격하는 데 쓰이지 않도록 막는 장치를 더하겠다고 했어요.

**왜 공개 연구를 멈추지 않아?**

두 회사는 출시 전 모델의 암호 능력을 시험하는 게 방어하는 쪽에 고칠 시간을 주기 위해서라고 했어요. "시스템은 깨려는 시도를 거듭 견디면서 신뢰를 얻는다"는 게 암호학의 관행이라는 것. 튜링상 수상자인 암호학자 샤피 골드바서(Shafi Goldwasser)가 이번 주 '정당한 연구를 늦춰도 적대 세력이 비슷한 발견을 하는 걸 막지 못한다'고 쓴 글도 인용했고, AI 연구를 하는 곳이 미국 연구소만이 아니라는 점도 덧붙였어요. 앞서 뉴욕타임스는 NSA가 두 회사에 암호 연구를 멈추라고 요청했다고 보도한 바 있어요.

**반응은 어때?**

양자 복잡도 이론가 스콧 애런슨(Scott Aaronson)은 같은 날 블로그에서, 마틴 셰크렐리(Martin Shkreli)가 퍼뜨린 'OpenAI가 P=BQP를 증명했다'는 말은 틀렸지만 연구소들이 의미 있는 암호 결과를 쥐고 있었다는 자신의 11월 말 발언은 맞았다고 정리했어요. 그는 영향받는 쪽이 타원곡선 암호, RSA, 디피-헬먼 중 일부일 가능성이 높다고 봤는데, 이건 성명에 없는 그의 추정이에요. OpenAI 마크 첸(Mark Chen) 최고연구책임자는 X에 앤트로픽 경영진과 소통 채널이 탄탄하다며 "우리 회사들을 넘어서는 문제"를 함께 다루겠다고 썼어요.
