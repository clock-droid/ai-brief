---
title: "\"Lean으로 증명\" 꼬리표의 함정…앤트로픽 암호 노트 222편 검토"
date: 2026-12-24T18:00:00+09:00
category: safety
post: 2026-12-24-1800-symbolic-anthropic-crypto-dump-summary
sources:
  - name: Symbolic Software — Making sense of Anthropic's crypto dump
    url: https://symbolic.software/blog/2026-12-23-anthropic-crypto-dump/
    published: 2026-12-23
  - name: X (@kaepora)
    url: https://x.com/kaepora/status/2135606145607766458
  - name: Techmeme — 헤드라인 (Symbolic Software)
    url: https://www.techmeme.com/261224/p8#a261224p8
    published: 2026-12-24T07:20:01+00:00
tweet:
  author: Nadim Kobeissi
  handle: kaepora
  text: "I audited Anthropic’s viral Claude crypto-note claiming \"public-key encryption from Goldreich’s one-way function,\" including compiling and verifying all 1,406 files of the Lean 4 proof. 1. The encryption scheme doesn’t even use Goldreich’s function. The actual encryption scheme… pic.twitter.com/VhukKYWSUC"
  url: https://x.com/kaepora/status/2135606145607766458
---

파리의 응용 암호 컨설팅 회사 심볼릭 소프트웨어(Symbolic Software)가 앤트로픽이 이번 달 공개한 클로드 작성 암호·수학 노트 222편을 모두 검토하고, 제목이 내세운 결과 상당수가 부풀려졌다는 글을 12월 23일 올렸어요. 응용 암호학자 나딤 코베이시(Nadim Kobeissi)도 하루 앞서 X에 노트 하나의 Lean 증명 파일 1,406개를 직접 컴파일해 검증했다며 같은 문제를 짚었어요.

비판의 뼈대는 하나예요. Lean 같은 증명 검사기는 '정해 둔 정의와 가정에서 결론이 나온다'는 것만 보증할 뿐, 그 정의가 실제 하드웨어와 맞는지, 가정이 참인지, 실제 키 크기에서 의미 있는 수치인지는 알려 주지 않는다는 것. 글이 꼽은 최악의 사례 10개 중엔 "골드라이히 일방향 함수로 만든 공개키 암호"라는 노트가 정작 그 함수를 쓰지 않고 키가 관측 가능한 우주에 저장할 수 없을 만큼 크다는 지적, 표준 88개를 형식화한 노트에서 일부러 심어 둔 누락의 49%를 검토가 놓쳤다는 지적, 7% 이득을 얻으려고 253GB를 주고받는 키 합의 방식이 있었어요. 마지막 건엔 "7%는 보호 수단으로서 가치가 없다"고 했어요.

다만 글은 범위가 잘 정해진 순수 수학·복잡도 노트는 "깔끔하게 맞아떨어진다"고 했고, 저장소의 자체 문서가 한계를 솔직히 적어 둔 점도 인정했어요. 그 단서가 제목과 '증명됨' 표시까지 올라오지 않는다는 게 불만이라는 것. 심볼릭 소프트웨어는 검증 분야에서 일하는 회사로 자기 작업을 여러 번 인용하고 있어, 이해관계가 있는 쪽의 평가로 봐야 해요.
