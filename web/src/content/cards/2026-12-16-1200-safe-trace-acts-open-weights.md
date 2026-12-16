---
title: "美 SAFE·TRACE 법안, 오픈 가중치 다운로드 차단·신원 확인까지"
date: 2026-12-16T12:00:00+09:00
category: policy
sources:
  - name: Tom's Hardware
    url: https://www.tomshardware.com/tech-industry/artificial-intelligence/bipartisan-safe-and-trace-bills-target-ai-with-strict-developer-liability-proposals-would-let-the-us-block-open-weight-downloads-and-force-bank-style-id-checks-on-huggingface
    published: 2026-12-14T00:00:00+00:00
  - name: Techmeme
    url: https://www.techmeme.com/261215/p46#a261215p46
  - name: GeekNews — 미국 의회에 보내는 공개서한과 공개 청원
    url: https://news.hada.io/topic?id=39092
    published: 2026-12-16T01:41:18+00:00
  - name: Interconnects AI (Florian Brand, Nathan Lambert) — Latest open artifacts (#26)
    url: https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek
    published: 2026-12-14T13:46:03+00:00
---

미국 의회에 올라온 두 AI 법안이 오픈 가중치(누구나 내려받아 고쳐 쓸 수 있게 공개한 모델) 생태계를 정면으로 겨누고 있어요. 톰스하드웨어(Tom's Hardware)가 12월 14일 정리한 내용을 보면, 초당적 SAFE 법 초안은 위험하다고 판단된 오픈 모델의 다운로드를 즉시 막을 수 있게 하고, TRACE 법은 허깅페이스(HuggingFace) 같은 플랫폼에 은행식 신원 확인을 요구해요.

**SAFE 법은 뭘 바꿔?**

학습에 10의 26제곱 회 이상 연산을 쓰거나 1억 달러 넘게 들였거나 일정 능력 기준을 넘으면 '프런티어 모델'로 보고, 그 파생 모델도 같이 묶어요. 개발사는 개발 30일 전에 상무부 산하 CAISI(AI 표준·혁신 센터)에 알려야 하고, CAISI는 안전하지 않다고 본 모델의 출시를 막을 수 있어요. 출시 뒤 예견 가능한 피해는 개발사가 책임지는데요. 닫힌 모델은 문제가 지적돼도 개선 계획을 낼 때까지 서비스를 이어 갈 수 있지만, 오픈 모델은 CAISI가 해법을 받아들일 때까지 다운로드가 바로 막혀요. 개발사는 자기개선(RSI) 기법도 정기 보고해야 해요. 초안은 12월 2일 공개됐고 정식 발의는 내년 1월 새 의회에서 이뤄질 것으로 보여요.

**TRACE 법은?**

조시 갓하이머(Josh Gottheimer, 민주)·존 물레나(John Moolenaar, 공화) 하원의원이 낸 법안으로, '우려 국가' 기업이 만든 모델과 그 파생 모델을 올리거나 내려받는 사람의 신원을 플랫폼이 수집하게 해요. 매개변수 수, 사이버 공격 능력, 화학·생물·핵무기 도움 여부로 대상을 정하고, 어기면 플랫폼은 건당 최대 5만 달러, 거짓 정보를 낸 이용자는 1만 달러를 물어요.

**반응은 어때?**

연구자·엔지니어들은 의회에 공개서한을 내고 TRACE 법이 익명 표현을 보호한 판례에 비춰 수정헌법 1조에 어긋날 소지가 있다며 반대 청원을 시작했어요. 톰스하드웨어는 매개변수 수가 능력을 재는 데 약한 기준이고, USB로 가중치를 옮기는 식의 오프라인 전달은 다루지 못한다고 짚었어요. 앞서 인터커넥츠(Interconnects) 필자들도 두 법안을 "솔직히 나쁜 초기 시도"라고 불렀어요. 다만 두 법안 모두 통과까지는 거센 반발이 예상되고, 이런 법안이 실제 법이 되는 경우는 드물다고 톰스하드웨어는 봤어요.
