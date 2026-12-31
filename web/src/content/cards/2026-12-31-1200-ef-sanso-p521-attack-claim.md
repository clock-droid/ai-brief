---
title: "이더리움 재단 연구자 \"AI로 P-521 공격 더 빨라\" 주장"
date: 2026-12-31T12:00:00+09:00
category: safety
post: 2026-11-27-1313-ai-lab-crypto-rumor-roundup
sources:
  - name: Unchained — Ethereum Cryptographer Claims Attack on Curve in Bitcoin's Quantum Upgrade Plans
    url: https://unchainedcrypto.com/ethereum-cryptographer-claims-attack-on-curve-in-bitcoins-quantum-upgrade-plans/
    published: 2026-12-30T14:25:00+00:00
  - name: TokenPost — Ethereum Foundation Researcher Says Team Found Faster Curve Attack
    url: https://www.tokenpost.com/news/technology/84045
    published: 2026-12-30T11:59:00+00:00
  - name: Nextgov/FCW — US officials detail cryptography most at risk from recent AI labs' discoveries
    url: https://www.nextgov.com/cybersecurity/2026/12/us-officials-detail-cryptography-most-risk-recent-ai-labs-discoveries/418028/
  - name: X (@matthew_d_green)
    url: https://x.com/matthew_d_green/status/2138400135889727610
  - name: X (@dnvolz) — 마크 워너 상원의원 성명 전달
    url: https://x.com/dnvolz/status/2138434620274397309
  - name: X (@hosseeb)
    url: https://x.com/hosseeb/status/2138325903377862911
---

이더리움 재단(Ethereum Foundation)의 암호 연구자 안토니오 산소(Antonio Sanso)가 12월 30일 X에서, 자기 연구 모임이 AI와 함께 타원곡선 P-521을 기존 표준 공격보다 적은 계산으로 공격하는 방법을 찾았다고 주장했어요. 같은 날 미국 정부가 "P-384·P-521은 여전히 믿는다"고 밝힌 곡선이라 눈길을 끌었는데요. 다만 방법도, 검증할 증명도 아직 공개되지 않았어요.

**무엇을 찾았다는 거야?**

언체인드(Unchained) 보도에 따르면 산소는 아직 공개되지 않은 AI 모델로 실험하려고 꾸린 '프로젝트 맨해트AI인(Project ManhattAIn)'의 결과라고 밝혔어요. 타원곡선 암호를 깨는 일반적인 방법은 폴라드 로(Pollard's rho)라는 알고리즘인데, 자기들 추정으로는 P-521에서 이 방법을 "넉넉히" 이긴다고 했어요. P-384에선 차이가 훨씬 작고, 가장 널리 쓰이는 P-256도 "조금 더 하면" 비슷한 결과가 나올 수 있다고 봤어요. 토큰포스트는 P-256 쪽은 완성된 결과가 아니라 기대라고 짚었어요.

방법은 내놓지 않고 메모의 해시값만 공개했어요. 원래는 방법을 보여 주지 않고도 맞는지 확인할 수 있는 영지식 증명을 Lean 4(컴퓨터가 증명을 검사하는 언어)로 만들어 낼 계획이었지만, 산소는 그 일을 얕봤고 최첨단 AI 연구소의 도움을 너무 기대했다고 인정했어요.

**정부 발표와는 어떻게 이어져?**

넥스트거브(Nextgov) 보도로는 같은 날 미국 당국자들이 DSA·낡은 디피-헬먼·페어링 기반 암호를 먼저, P-256·Ed25519를 그다음으로 바꾸라고 하면서 P-384·P-521은 목록에서 뺐어요. 암호학자 나딤 코베이시(Nadim Kobeissi)는 산소의 결과가 정부 경고를 부른 돌파와 "아마 같은 것"이라고 봤고, 투자자 하시브 쿠레시(Haseeb Qureshi)도 X에서 그렇게 받아들였지만 둘 다 추측이에요. 매슈 그린(Matthew Green)은 이번 정부 발표에서 정말 새로운 건 DSA와 페어링 기반 암호를 콕 집어 급히 옮기라고 한 순서라고 짚었어요.

워싱턴에서도 반응이 나왔어요. WSJ 더스틴 볼츠(Dustin Volz) 기자가 전한 성명에서 차기 상원 정보위원장 마크 워너(Mark Warner)는 "NSA와 정보기관들이 경보를 울리는 것은 옳다"고 했어요.

다만 이론상 공격이 쉬워졌다는 것과 실제로 키를 깰 수 있다는 건 다른 얘기예요. 산소는 비용 수치도, P-521이 얼마나 약해지는지도 밝히지 않았고, 비트코인·이더리움 지갑이 쓰는 secp256k1은 언급하지 않았어요.
