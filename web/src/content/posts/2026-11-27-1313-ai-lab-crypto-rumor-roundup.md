---
title: "'AI 연구소가 암호 돌파 쥐었다' 소문 5주 정리 (1월 1일 06시 기준)"
date: 2026-11-27T13:13:00+09:00
updated: 2027-01-01T06:00:00+09:00
category: safety
format: 정리
summary:
  - "11월 중순부터 OpenAI·앤트로픽이 실제 암호를 위협할 수학 결과를 쥐고 있다는 소문이 돌았고, 11월 30일 앤트로픽이 내부 클로드 모델이 찾았다는 격자 암호 이론 논문 4편을 공개했어요. 'RSA 해독'설은 근거가 나오지 않았어요."
  - "앤트로픽·암호학자 모임 CIRG·네이처가 전한 암호학자들 모두 현행 NIST 표준(ML-KEM·ML-DSA)엔 실제 영향이 없다고 봤고, OpenAI는 사내에서 암호 수학에 AI를 함부로 쓰지 말라고 지시했다고 보도됐어요."
  - "12월 2일 NSA·CISA·ONCD가 AI 회사들의 발견을 공식 확인했고, 12월 8일 앤트로픽은 암호 해독 연구에 클로드를 막았어요. 12월 16일 칭화대 연구자 카이이 장이 GPT-6.3 아스트라로 찾았다는 타원곡선 이산로그 알고리즘을 공개했고, 22일 앤트로픽 암호 메모 공개 뒤 비트코인이 약 5% 올랐어요. 23일엔 주요 기업 보안 수장들이 6개월 안에 현행 암호에서 옮겨야 할 가능성에 대비한다는 악시오스 보도가 나왔고, 27일 구글 딥마인드도 제미나이 카본·네온에 암호 해독 차단 장치를 깔기 시작했어요. 30일엔 NSA가 처음으로 약한 알고리즘을 지목했고(DSA·낡은 디피-헬먼·페어링 기반 먼저, 다음 P-256·Ed25519), NIST는 384비트 미만 곡선을 2027년 말부터 새로 쓰지 못하게 했어요. 같은 날 이더리움 재단 연구자 안토니오 산소는 정부가 믿는다고 한 P-521을 폴라드 로보다 빨리 공격하는 방법을 AI와 찾았다고 주장했지만, 방법과 검증용 증명은 내놓지 않았어요. 31일엔 재단의 저스틴 드레이크가 개인 의견이라며 BN254 곡선이 깨졌다고 가정하고 토네이도 캐시·레일건·프라이버시 풀스에서 돈을 빼라고 했지만, 근거는 '날 믿어 달라'뿐이라고 스스로 밝혔어요."
sources:
  - name: X (@drakefjustin)
    url: https://x.com/drakefjustin/status/2138571461627420929
    published: 2026-12-31T09:42:23+00:00
  - name: The Crypto Times — Justin Drake Says $500M Exposed, Urges Tornado Cash & RAILGUN Pool Exits
    url: https://www.cryptotimes.io/2026/12/31/justin-drake-says-500m-exposed-urges-tornado-cash-railgun-pool-exits/
    published: 2026-12-31
  - name: Cointelegraph — Justin Drake urges Tornado Cash users to exit over the coming days
    url: https://cointelegraph.com/news/justin-drake-urges-tornado-cash-users-to-exit-over-the-coming-days
    published: 2026-12-17
  - name: Unchained — Ethereum Cryptographer Claims Attack on Curve in Bitcoin's Quantum Upgrade Plans
    url: https://unchainedcrypto.com/ethereum-cryptographer-claims-attack-on-curve-in-bitcoins-quantum-upgrade-plans/
    published: 2026-12-30T14:25:00+00:00
  - name: Nextgov/FCW — US officials detail cryptography most at risk from recent AI labs' discoveries
    url: https://www.nextgov.com/cybersecurity/2026/12/us-officials-detail-cryptography-most-risk-recent-ai-labs-discoveries/418028/
  - name: Reuters — After weeks of speculation, NSA identifies vulnerable cryptographic algorithms (KELO 전재)
    url: https://kelo.com/2026/12/30/after-weeks-of-speculation-nsa-identifies-vulnerable-cryptographic-algorithms/
    published: 2026-12-30T22:30:00+00:00
  - name: NIST — Crypto Transitions
    url: https://csrc.nist.gov/projects/crypto-transitions
  - name: The Next Web — NSA names encryption at risk from AI, and much of the web relies on it
    url: https://thenextweb.com/news/nsa-encryption-list-ai-p-256-nist-2027
    published: 2026-12-30T23:10:00+00:00
  - name: Google DeepMind — Dedicated cryptanalysis safeguards for Gemini
    url: https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/
    published: 2026-12-27T14:50:31+00:00
  - name: Techmeme (Axios) — security leaders preparing for under six months to move from modern encryption
    url: https://www.techmeme.com/261223/p16#a261223p16
    published: 2026-12-23T12:10:01+00:00
  - name: CoinDesk — Bitcoin jumps to $48,000 as Anthropic's Claude has good things to say on cryptography upgrades
    url: https://www.coindesk.com/markets/2026/12/22/bitcoin-jumps-to-usd48-000-as-anthropic-s-claude-has-good-things-to-say-on-cryptography-upgrades
    published: 2026-12-22T22:04:00+00:00
  - name: GitHub — anthropics/crypto-notes
    url: https://github.com/anthropics/crypto-notes
  - name: Kaiyi Zhang — Some Progress on the Discrete Logarithm Problem
    url: https://www.kaiyizhang.com/articles/discrete-logarithms.html
    published: 2026-12-16
  - name: Shtetl-Optimized (스콧 에런슨) — Kaiyi Zhang's (and GPT's) advance on elliptic curve discrete log
    url: https://scottaaronson.blog/?p=10496
    published: 2026-12-16T18:52:00+00:00
  - name: Statement from Cryptography Researchers
    url: https://cryptography-letter.ai
    published: 2026-12-11T00:00:00+00:00
  - name: Scientific American — Scientists call out Anthropic, OpenAI, saying preventing AI from code breaking is riskier in the long term
    url: https://www.scientificamerican.com/article/scientists-call-out-anthropic-openai-saying-preventing-ai-from-codebreaking-is-riskier-in-the-long-term/
    published: 2026-12-11
  - name: X (@matthew_d_green)
    url: https://x.com/matthew_d_green/status/2131375424819134487
  - name: Gizmodo — The NSA would really like the guys building doomsday machines to lock their doors (악시오스 보도 요약)
    url: https://gizmodo.com/the-nsa-would-really-like-the-guys-building-doomsday-machines-to-lock-their-doors-2000851372
    published: 2026-12-10
  - name: Techmeme — US national security officials warn frontier AI labs are developing potentially dangerous models in loosely secured offices (Axios)
    url: https://www.techmeme.com/261210/p27#a261210p27
    published: 2026-12-10T17:28:17+00:00
  - name: New York Times — How Anthropic's AI Discovery Ignited a Race to Protect the Internet
    url: https://www.nytimes.com/2026/12/09/us/anthropic-ai-encryption-internet-security.html
    published: 2026-12-09T20:08:15+00:00
  - name: Paul Grubbs — AI lab and NSA cryptography restrictions (에세이)
    url: https://web.eecs.umich.edu/~paulgrub/essay.html
    published: 2026-12-08T00:00:00+00:00
  - name: X (@sam_mccandlish)
    url: https://x.com/sam_mccandlish/status/2130348692603597277
    published: 2026-12-08T17:08:02+00:00
  - name: Claude 변경 기록 — Updates to our Usage Policy and cyber safeguards for cryptanalysis
    url: https://claude.com/changelog/cyber-safeguards-cryptanalysis
    published: 2026-12-08T00:00:00+00:00
  - name: Reuters (라파엘 새터) — Anthropic to stop users from developing new or improved code-breaking methods
    url: https://finance.yahoo.com/news/us-nsa-says-collaborating-ai-163647655.html
    published: 2026-12-08T20:32:00+00:00
  - name: "Techmeme — The NSA says it's working with AI labs to fend off foreign actors and denies it asked OpenAI and Anthropic to pause cryptography work (FT)"
    url: https://www.techmeme.com/261208/p35#a261208p35
    published: 2026-12-08T17:55:04+00:00
  - name: X (@thestalwart) — 블룸버그 기사 인용 (OpenAI 암호 연구 전담팀 제한)
    url: https://x.com/thestalwart/status/2130294444297760826
  - name: CNBC — Binance moves $15 billion in bitcoin, early miner shifts $714 million as quantum fears grow
    url: https://www.cnbc.com/2026/12/08/binance-bitcoin-quantum-fears.html
    published: 2026-12-08T02:14:00+00:00
  - name: "Techmeme — Sources: US officials have urged OpenAI and Anthropic to route their AI-driven mathematical discoveries that could affect cryptography through the US government (Bloomberg)"
    url: https://www.techmeme.com/261208/p1#a261208p1
    published: 2026-12-08T05:10:07+00:00
  - name: 한겨레 — 나토 "AI 암호 해독 위협 극도로 심각…예상보다 훨씬 일찍 현실화할 수도"
    url: https://www.hani.co.kr/arti/international/europe/1291017.html
    published: 2026-12-08T05:28:00+00:00
  - name: "Techmeme — Sources: Anthropic found a weakness in elliptic curve cryptography in October, and OpenAI largely replicated it (NYT)"
    url: https://www.techmeme.com/261207/p61#a261207p61
    published: 2026-12-07T23:26:00+00:00
  - name: Gizmodo — Those weaknesses in cryptography due to AI? Here's where they reportedly are
    url: https://gizmodo.com/those-weaknesses-in-cryptography-due-to-ai-heres-where-they-reportedly-are-2000850087
    published: 2026-12-08T02:09:00+00:00
  - name: Don't Worry About the Vase (즈비 모쇼위츠) — AI Research Into Cryptography Is Paused
    url: https://thezvi.substack.com/p/ai-research-into-cryptography-is
    published: 2026-12-07T22:03:00+00:00
  - name: "South China Morning Post — Restricted, closed-source AI may be needed amid encryption concerns: MiniMax safety head"
    url: https://www.scmp.com/tech/tech-trends/article/3377176/restricted-closed-source-ai-may-be-needed-amid-encryption-concerns-minimax-safety-head
    published: 2026-12-07T12:58:14+00:00
  - name: WSJ — Bitcoin's Backers Race to Shore Up Defenses Amid Fears of AI-Powered Attack
    url: https://www.wsj.com/finance/currencies/bitcoins-backers-race-to-shore-up-defenses-amid-fears-of-ai-powered-attack-43086f9f
    published: 2026-12-07T00:00:00+00:00
  - name: 디지털투데이 — 마이클 세일러, 비트코인 양자 대응 3단계 내놨다
    url: https://www.digitaltoday.co.kr/news/articleView.html?idxno=720911
    published: 2026-12-06T23:46:00+00:00
  - name: Techmeme (더블록 헤드라인 — 세일러)
    url: https://www.techmeme.com/261207/p1#a261207p1
    published: 2026-12-07T05:10:01+00:00
  - name: Reuters (라파엘 새터) — US NSA weighing restrictions on AI-powered cryptography work
    url: https://www.reuters.com/world/us-nsa-weighing-restrictions-ai-powered-cryptography-work-2026-12-06/
    published: 2026-12-06T20:40:01+00:00
  - name: CNBC — NSA is weighing restrictions on AI-powered cryptography work (Reuters)
    url: https://www.cnbc.com/2026/12/06/nsa-ai-restrictions-cryptography.html
    published: 2026-12-06T22:41:00+00:00
  - name: Techmeme (악시오스 헤드라인)
    url: https://www.techmeme.com/261206/p10#a261206p10
    published: 2026-12-06T18:35:22+00:00
  - name: Axios (짐 밴더하이)
    url: https://www.axios.com/2026/12/06/ai-encryption-nsa-slow-down-models
    published: 2026-12-06T18:35:22+00:00
  - name: 연합뉴스 — 中 훔쳐갈라…"美안보국, AI기업에 '암호해독' 연구 중단 요청"
    url: https://www.yna.co.kr/view/AKR20261207003200071
    published: 2026-12-07T04:57:00+09:00
  - name: 뉴스1 — "美정부, AI 기업들에 암호 해독 관련 연구 중단 요청"
    url: https://www.news1.kr/world/usa-canada/6377709
    published: 2026-12-06T23:26:00+09:00
  - name: GitHub — jedisct1/minisign 2.0.0 릴리스 노트
    url: https://github.com/jedisct1/minisign/releases
    published: 2026-12-05
  - name: Let's Encrypt — Cryptographic Algorithm Plans and Recommendations
    url: https://letsencrypt.org/2026/12/03/crypto-algorithms
    published: 2026-12-03
  - name: int08h — How cooked are your keys?
    url: https://www.int08h.com/post/how-cooked-are-your-keys/
    published: 2026-12-04
  - name: GitHub — openssh-portable 커밋 "switch default key type generated to ECDSA NISTP384"
    url: https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8
    published: 2026-12-03T08:40:32+00:00
  - name: GeekNews — OpenSSH 기본 생성 키 유형을 ECDSA NISTP384로 변경
    url: https://news.hada.io/topic?id=38426
    published: 2026-12-05T17:34:43+00:00
  - name: Anthropic — Joint statement from Anthropic and OpenAI on recent advances in cryptography
    url: https://www.anthropic.com/news/joint-statement-cryptography
    published: 2026-12-05
  - name: OpenAI — Joint statement from OpenAI and Anthropic on recent advances in cryptography
    url: https://openai.com/index/joint-statement-recent-advances-cryptography
    published: 2026-12-05T09:00:00+00:00
  - name: Scott Aaronson — BQP lives another day!
    url: https://scottaaronson.blog/?p=10454
    published: 2026-12-05
  - name: The Decoder — OpenAI denies Martin Shkreli's unsupported claim of a P=BQP proof
    url: https://the-decoder.com/openai-denies-martin-shkrelis-unsupported-claim-of-a-pbqp-proof-that-could-threaten-rsa-and-bitcoin-encryption/
    published: 2026-12-05T10:50:03+00:00
  - name: X (@ElliotGlazer) — 엘리엇 글레이저
    url: https://x.com/ElliotGlazer/status/2128973046497394854
    published: 2026-12-04T22:01:43+00:00
  - name: X (@LH) — 루크 허치슨
    url: https://x.com/LH/status/2128976424111628778
    published: 2026-12-04T22:15:08+00:00
  - name: X (@danintheory) — 댄 로버츠
    url: https://x.com/danintheory/status/2128996152158904401
    published: 2026-12-04T23:33:32+00:00
  - name: The Block — F2Pool cofounder backs post-quantum Bitcoin upgrade
    url: https://www.theblock.co/news/ecosystems/2026-12-04-f2pool-cofounder-backs-post-quantum-bitcoin-upgrade-developers-target-january-proposals-450176
    published: 2026-12-04T16:28:00+00:00
  - name: 이데일리 — 비트코인 5만달러 붕괴…'양자 공포' 속 관건은 업그레이드 속도
    url: https://www.edaily.co.kr/News/Read?newsId=01430086645675568&mediaCodeNo=257
    published: 2026-12-04T21:33:00+00:00
  - name: Google Security Blog — Keeping HTTPS Connections Safe in Chrome
    url: https://blog.google/security/keeping-https-connections-safe-in-chrome/
    published: 2026-12-03T22:26:00+00:00
  - name: "Decrypt (Yahoo Finance 전재) — Code Red, Coinbase CEO orders quantum security push"
    url: https://finance.yahoo.com/markets/crypto/articles/code-red-coinbase-ceo-orders-211602531.html
    published: 2026-12-03T21:16:00+00:00
  - name: Techmeme (Financial Times 헤드라인) — OpenAI and Anthropic breakthroughs prompted the NSA's encryption alert
    url: https://www.techmeme.com/261203/p58#a261203p58
    published: 2026-12-03T20:35:01+00:00
  - name: Decrypt — Your Coins Are Fine? OpenAI, Anthropic Haven't Broken Encryption
    url: https://decrypt.co/384540/your-coins-are-fine-openai-anthropic-havent-broken-encryption
    published: 2026-12-03
  - name: Techmeme (뉴욕타임스 헤드라인) — NSA asked OpenAI and Anthropic to pause cryptography research
    url: https://www.techmeme.com/261203/p57#a261203p57
    published: 2026-12-03T19:50:01+00:00
  - name: X (@dnvolz)
    url: https://x.com/dnvolz/status/2128549602718884346
  - name: The Motley Fool — Why Anthropic stock is soaring again
    url: https://www.fool.com/investing/2026/12/03/why-anthropic-stock-is-soaring-again/
    published: 2026-12-03T18:15:00+00:00
  - name: Fortune — Bitcoin tumbles as tech giants back NSA call
    url: https://fortune.com/2026/12/03/bitcoin-tumbles-anthropic-tech-giants-nsa-call-quantum-computing/
    published: 2026-12-03
  - name: Cloudflare Blog — Cloudflare will be fully post-quantum in 2027
    url: https://blog.cloudflare.com/project-quantum-leap/
    published: 2026-12-03T12:13:29+00:00
  - name: The Decoder — Germany's BSI joins US agencies in pushing post-quantum encryption
    url: https://the-decoder.com/germanys-bsi-joins-us-agencies-in-pushing-post-quantum-encryption-and-approves-hybrid-tls-1-3-key-exchanges/
    published: 2026-12-03T14:21:39+00:00
  - name: CoinDesk — Four wallets dormant for 17 years move 50 BTC each after NSA quantum alert
    url: https://www.coindesk.com/markets/2026/12/03/four-satoshi-era-wallets-move-50-btc-each-after-nearly-17-years
    published: 2026-12-03T08:56:00+00:00
  - name: X (@fchollet)
    url: https://x.com/fchollet/status/2128458236647059903
    published: 2026-12-03T11:56:03+00:00
  - name: Filippo Valsorda — What to make of the NSA advisory
    url: https://words.filippo.io/nsa-advisory/
    published: 2026-12-02
  - name: 이데일리 — 美정부 AI 보안위험 경고에…비트코인 5.5만달러 '급전직하'
    url: https://www.edaily.co.kr/News/Read?newsId=04286966645674912&mediaCodeNo=257
    published: 2026-12-03T08:59:00+00:00
  - name: X (@eastdakota) — "이제 훈련 상황이 아니다"
    url: https://x.com/eastdakota/status/2128381823898337691
    published: 2026-12-03T06:52:24+00:00
  - name: X (@vitalikbuterin)
    url: https://x.com/vitalikbuterin/status/2128284044098220408
    published: 2026-12-03T00:23:52+00:00
  - name: Anthropic — Joint statement on transition to post-quantum cryptography
    url: https://www.anthropic.com/news/joint-statement-post-quantum-cryptography
    published: 2026-12-02T08:00:00+00:00
  - name: X (@eastdakota) — 매슈 프린스 클라우드플레어 CEO
    url: https://x.com/eastdakota/status/2128329678633287903
    published: 2026-12-03T03:25:12+00:00
  - name: X (@eastdakota) — "RSA나 타원곡선 암호를 쓰는 모든 것"
    url: https://x.com/eastdakota/status/2128333858798186982
    published: 2026-12-03T03:41:49+00:00
  - name: The Record — NSA·CISA·ONCD 공동 성명 보도
    url: https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance
    published: 2026-12-02T19:00:42+00:00
  - name: Nextgov/FCW — NSA urges faster shift to quantum-resistant encryption
    url: https://www.nextgov.com/cybersecurity/2026/12/nsa-urges-faster-shift-quantum-resistant-encryption-national-security-systems/417516/
    published: 2026-12-02T18:42:00+00:00
  - name: Scott Aaronson — Facts only
    url: https://scottaaronson.blog/?p=10430
    published: 2026-12-02T19:50:53+00:00
  - name: X (@kimzetter) — CISA 경보 문구 인용
    url: https://x.com/kimzetter/status/2128186762917007380
    published: 2026-12-02T17:57:18.734000+00:00
  - name: Nature — Anthropic releases quantum code-breaking algorithm — but the Internet is safe for now
    url: https://www.nature.com/articles/d41586-026-03913-3
    published: 2026-12-01T14:27:01+00:00
  - name: Techmeme — OpenAI's Mark Chen told researchers to stop using its AI on math that might break cryptography (The Information)
    url: https://www.techmeme.com/261130/p52#a261130p52
    published: 2026-12-01T00:30:09+00:00
  - name: X (@steph_palazzolo) — 디인포메이션 기자
    url: https://x.com/steph_palazzolo/status/2127563305443307903
    published: 2026-12-01T00:39:54.889000+00:00
  - name: Techmeme — Anthropic's breakthrough… slower than brute force at real-world key sizes (Scientific American)
    url: https://www.techmeme.com/261130/p50#a261130p50
    published: 2026-11-30T23:40:00+00:00
  - name: X (@kimzetter) — 브루스 슈나이어 글 인용
    url: https://x.com/kimzetter/status/2127467753548493042
    published: 2026-11-30T18:20:13.542000+00:00
  - name: X (@AnthropicAI) — 논문 공개
    url: https://x.com/anthropicai/status/2127538548119339339
    published: 2026-11-30T23:01:32.283000+00:00
  - name: GitHub — anthropics/formal-math (lattices)
    url: https://github.com/anthropics/formal-math/tree/main/lattices
    published: 2026-11-30T22:47:00+00:00
  - name: CIRG — Initial Assessment of Anthropic's Findings on Lattice Cryptography
    url: https://cirg.org/statements/1/
    published: 2026-11-30T00:00:00+00:00
  - name: MLQ.ai — Anthropic's quantum lattice attack is out
    url: https://mlq.ai/news/anthropics-quantum-lattice-attack-is-out-and-it-falls-far-short-of-ml-kem/
  - name: X (@kaepora)
    url: https://x.com/kaepora/status/2127356379153211694
    published: 2026-11-30T10:57:39.817000+00:00
  - name: The Block — 코베이시 발언과 제목 해시 확인
    url: https://www.theblock.co/news/ecosystems/2026-11-30-cryptographer-says-forthcoming-anthropic-result-does-not-appear-to-affect-bitcoin-or-ethereum-448079
    published: 2026-11-30T14:18:00+00:00
  - name: X (@jjaron) — 뉴사이언티스트 기자
    url: https://x.com/jjaron/status/2127394332290277796
    published: 2026-11-30T13:28:28.550000+00:00
  - name: X (@elliotglazer) — 11월 30일
    url: https://x.com/elliotglazer/status/2127395591546429725
    published: 2026-11-30T13:33:28.780000+00:00
  - name: X (@PeterShor1)
    url: https://x.com/PeterShor1/status/2127191261425639762
  - name: X (@AndrewCurran_) — 래티스 프런티어 워크숍 주장
    url: https://x.com/andrewcurran_/status/2127127873802911864
    published: 2026-11-29T19:49:39+00:00
  - name: MLQ.ai — MIT 암호 워크숍, 'Anthropic results' 세션 이름 바꿔
    url: https://mlq.ai/news/mit-crypto-workshop-renamed-its-anthropic-results-panel/
    published: 2026-11-29T23:14:00+00:00
  - name: X (@vinod_mit)
    url: https://x.com/vinod_mit/status/2127039884200468856
    published: 2026-11-29T14:00:01+00:00
  - name: X (@dok2001) — 클라우드플레어 CTO
    url: https://x.com/dok2001/status/2127167771930743196
    published: 2026-11-29T22:28:12+00:00
  - name: X (@elonmusk) — "I've heard this from a few people"
    url: https://x.com/elonmusk/status/2127095392907248028
    published: 2026-11-29T17:40:35+00:00
  - name: X (@franzbruckhoff)
    url: https://x.com/franzbruckhoff/status/2126472666718613584
    published: 2026-11-28T00:26:06+00:00
  - name: Cryptography Incident Review Group (CIRG)
    url: https://cirg.org/
  - name: X (@Joi)
    url: https://x.com/Joi/status/2126930542960455867
  - name: X (@sweis)
    url: https://x.com/sweis/status/2126956656768799014
    published: 2026-11-29T08:29:18+00:00
  - name: Hacker News — Cryptography Incident Review Group
    url: https://news.ycombinator.com/item?id=50670137
    published: 2026-11-27T18:31:40+00:00
  - name: Shtetl-Optimized (Scott Aaronson) — Every call
    url: https://scottaaronson.blog/?p=10387
    published: 2026-11-27T20:01:14+00:00
  - name: IACR Cryptology ePrint Archive — A Deterministic Subexponential-time Algorithm for the Discrete Logarithm Problem (2026/3020)
    url: https://eprint.iacr.org/2026/3020
    published: 2026-11-27T00:00:00+00:00
  - name: Shtetl-Optimized (Scott Aaronson) — VP≠VNP 이후 글과 댓글 #23
    url: https://scottaaronson.blog/?p=10362
    published: 2026-11-25T03:48:00+00:00
  - name: X (@AndrewCurran_)
    url: https://x.com/AndrewCurran_/status/2125589468786909510
    published: 2026-11-25T13:56:35+00:00
  - name: Shtetl-Optimized (Scott Aaronson) — HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT
    url: https://scottaaronson.blog/?p=10379
    published: 2026-11-25T19:01:13+00:00
  - name: X (@mustafasuleyman)
    url: https://x.com/mustafasuleyman/status/2125446171909136630
    published: 2026-11-25T04:27:10+00:00
  - name: "Techmeme — Sources: leading AI labs are sitting on major, unreleased algorithmic breakthroughs…"
    url: https://www.techmeme.com/261126/p8#a261126p8
  - name: X (@ElliotGlazer)
    url: https://x.com/ElliotGlazer/status/2125795328280428879
    published: 2026-11-26T03:34:36+00:00
  - name: X (@ElliotGlazer) — 앞선 글
    url: https://x.com/ElliotGlazer/status/2125778598216806404
    published: 2026-11-26T02:28:07+00:00
  - name: AI타임스 — 영국 중앙은행 총재 "미공개 최첨단 AI, 암호화 체계 위협 가능성"
    url: https://www.aitimes.com/news/articleView.html?idxno=217858
    published: 2026-11-27T03:15:03+00:00
  - name: Nature — Has AI just cracked Internet encryption? Rumoured ‘bombshell’ stuns scientists
    url: https://www.nature.com/articles/d41586-026-03875-6
    published: 2026-11-26T00:00:00+00:00
  - name: 위키백과 — RSA cryptosystem (배경)
    url: https://en.wikipedia.org/wiki/RSA_cryptosystem
  - name: Scott Aaronson — Now It Can Be Told
    url: https://scottaaronson.blog/?p=10405
    published: 2026-11-30T18:17:02+00:00
  - name: AI타임스 — 로이터 보도 인용
    url: https://www.aitimes.com/news/articleView.html?idxno=217957
    published: 2026-11-30T20:26:16+00:00
  - name: The Decoder — 잭 케이블 발언
    url: https://the-decoder.com/anthropic-reportedly-used-claude-to-find-a-potential-flaw-in-encryption-meant-to-withstand-future-quantum-computers/
    published: 2026-11-30T19:10:31+00:00
---

"AI 연구소가 지금 쓰이는 암호를 깰 수학 결과를 공개하지 않고 쥐고 있다"는 소문이 열흘 넘게 이어지고 있어요. 11월 27일 기준으로 어느 연구소도 그런 결과를 발표하지 않았고, 소문의 정체도 확인되지 않았어요. 그런데도 이 이야기는 블로그 댓글에서 시작해 중앙은행 기자회견까지 올라갔어요. 흐름을 날짜순으로 정리했어요.

**왜 이게 큰일이야?**

인터넷 결제·메신저·인증서에 널리 쓰이는 RSA 암호는 "큰 수를 소수로 쪼개는 건 엄청나게 어렵다"는 사실에 기대고 있어요. 두 큰 소수를 곱하는 건 순식간이지만, 그 곱만 보고 원래 소수를 찾는 건 지금 알려진 가장 좋은 방법으로도 사실상 불가능한 것. 그래서 '소인수분해를 다항 시간(P)에 할 수 있다'는 결과가 실제로 쓸 만한 속도로 나오면 RSA의 전제가 무너져요. 최근 한 달 사이 AI 연구소들이 수학 난제 결과를 연달아 내놓으면서, "다음은 암호 아니냐"는 질문이 자연스럽게 나온 배경이에요.

1. **소문이 처음 활자로 나옴 (11월 25일, 스콧 애런슨 블로그 댓글)**

   양자컴퓨팅·복잡도 이론가 스콧 애런슨(Scott Aaronson)이 VP≠VNP 증명 소식을 다룬 글 아래 댓글에서, 한두 연구소가 '소인수분해는 P'라는 결과를 쥐고 있다는 소문을 "아주 많이" 들었다고 썼어요. 얼마나 믿어야 할지는 모르겠다면서도, 연구소들이 암호에 관한 폭탄을 하나 이상 갖고 있는 건 거의 확실하다고 했어요. 다만 정확히 무엇인지는 전달 과정에서 왜곡됐을 수 있다고 단서를 달았어요. 같은 날 AI 분석가 앤드루 커런(Andrew Curran)도 X에 같은 소문을 앤트로픽·OpenAI 둘 다에 대해 열흘쯤 들었다고 썼어요.

   ▶ 같은 날 — 구글 리서치의 AI 에이전트 코젠틱(Cogentic)이 '가정 없이 L[1/3] 속도로 소인수분해'를 증명했다는 논문을 공개했어요. 일부 독자는 이것이 소문의 정체일 수 있다고 봤지만, 이 결과는 지금 쓰는 방법의 속도 등급을 수학적으로 정당화한 이론 결과일 뿐 RSA를 더 빨리 깨는 방법이 아니었어요 (이 사이트의 「구글 AI가 증명했다는 '소인수분해 L[1/3]', 무슨 뜻인가」 해설 참고).

2. **애런슨의 두 번째 글 (11월 25일, 'HOLY SHIT…')**

   애런슨은 하루 새 나온 수학 결과들을 묶은 글에서 다시 암호를 언급했어요. 실제로 쓰이는 암호 체계를 깨는 알고리즘 결과가 나올 거라 예상하고, 연구소들이 그런 결과를 쥐고 있다는 믿을 만한 신호가 있지만 검증된 세부가 없어 소문은 퍼뜨리지 않겠다고 했어요. 비트코인이 걱정되는 사람은 다른 곳을 알아보라는 말도 남겼어요. 이 글이 X에서 "애런슨이 거의 확실하다고 했다"는 요약으로 퍼지면서 소문이 크게 번졌어요.

   ▶ 11월 26일 — 테크밈(Techmeme)은 "주요 AI 연구소들이 실제 배포된 암호 체계를 깰 수 있는 미공개 알고리즘 돌파를 쥐고 있지만, 정확한 성격은 알려지지 않았다"는 헤드라인으로 관련 논의를 묶었어요. 이 묶음에는 마이크로소프트 AI 최고경영자 무스타파 술레이만(Mustafa Suleyman)이 25일 X에 쓴 "우리는 문턱을 넘고 있다. 안전과 정렬 연구만이 중요하다"는 글도 함께 걸렸어요. 다만 술레이만의 글은 암호를 직접 언급하지 않았어요.

3. **반론: "숨긴다는 논리부터 의심스럽다" (11월 26일, 엘리엇 글레이저)**

   수학자 엘리엇 글레이저(Elliot Glazer)는 "다른 분야에선 다 돌파하는데 암호만 조용한 게 수상하다"는 주장에 회의적이라고 X에 썼어요. 암호학은 이론 컴퓨터과학과 겹쳐서, 연구소들이 이미 공개한 소인수분해 개선(간신히 지수 미만인 알고리즘)과 '암호 돌파'의 차이는 종류가 아니라 정도라는 것. 소인수분해가 P라는 결과조차 차수·상수가 천문학적이면 당장 암호와는 무관할 수 있다고 했어요. 그는 연구소들이 공격 방법은 숨긴 채 "취약점을 찾았다"고만 빨리 알릴 수도 있어서 대중이 늦게 알 가능성은 낮다고 봤고, 진짜 질문은 그런 공격이 수학적으로 가능한지와 찾기가 얼마나 어려운지라고 정리했어요. 앞선 글에선 지인에게서 '소인수분해'가 아니라 격자 암호(RLWE) 공격 소문을 들었다는 일화도 전했어요. 소문 자체가 사람마다 다르게 전해지고 있다는 뜻이에요.

4. **중앙은행이 움직임 (11월 26일, 영국 중앙은행)**

   앤드루 베일리(Andrew Bailey) 영국 중앙은행 총재는 금융안정 보고서 발표 기자회견에서 이 소문에 관한 질문을 받고 앤트로픽의 미소스(Mythos)를 언급하며 "미소스는 이제 과거의 모델"이라고 답했어요. 모델 세대가 한두 달 만에 바뀌고 개발사들도 최근 성능에 놀라고 있다며, 최신 모델 공개에 신중한 개발사들의 방침을 지지했어요. 미공개 모델의 구체적 능력은 밝히지 않았어요.

   ▶ 같은 보고서에서 영국 중앙은행은 금융기관에 양자컴퓨터뿐 아니라 AI 발전에 따른 암호 위험에도 대비하라고 처음 공식 권고했어요. 암호가 쓰이는 위치와 서비스 간 의존 관계를 파악하고, 우선순위를 정해 교체 계획을 세우라는 것. AI타임스에 따르면 맨체스터대 대니얼 슈 교수도 FT 인터뷰에서 "일부 암호 기술이 예고 없이 빠르게 무력화될 것으로 예상해야 한다"고 말했어요.

**지금 어디까지 왔나 (11월 27일 기준)**

확인된 것은 세 가지예요. AI 연구소들이 소인수분해를 포함한 이론 컴퓨터과학 문제에서 공개적으로 성과를 내고 있다는 것, 그 성과들은 아직 실제 RSA 키를 더 빨리 깨는 수준이 아니라는 것, 그리고 규제 당국이 소문의 진위와 별개로 대비를 서두르기 시작했다는 것. 확인되지 않은 것은 핵심 하나예요. 연구소가 공개하지 않은 '암호 돌파'가 실제로 있는지, 있다면 소인수분해인지 격자 암호인지. 애런슨 스스로 "얼마나 믿어야 할지 모르겠다"고 했고, 글레이저는 그런 결과가 나오면 오래 숨겨지지 않을 거라고 봤어요. 다음 확인 지점은 연구소의 공식 발표나, 베일리 총재가 촉구한 출시 전 안전성 검증 공조가 어떤 형태로 구체화되는지예요.

## 11월 27일 16시

5. **네이처가 소문을 기사로 다룸 (11월 26일, 네이처 해설 기사)**

   과학 저널 네이처(Nature)의 다비데 카스텔베키(Davide Castelvecchi) 기자가 이 소문을 해설 기사로 정리했어요. 블로그와 X에서 돌던 이야기가 주요 과학 매체에 실린 건 처음이에요. 기사에 따르면 애런슨은 블로그에 "여러 믿을 만한 소식통으로부터, AI 연구소들이 지금 하나 이상의 폭탄을 쥐고 있다는 건 거의 확실하다"고 썼지만, 세부를 보거나 연구소 사람에게 직접 듣기 전까지는 그 정체에 대해선 훨씬 덜 확신한다고 덧붙였어요. 소문의 대상은 소인수분해에 기대는 RSA와 그보다 발전된 암호 기술이고, 네이처도 소문을 확인하지는 못했다고 밝혔어요.

   네이처가 짚은 핵심은 '다항 시간'과 '실제로 쓸 수 있는 속도'의 차이예요. 다항 시간 알고리즘은 문제가 커져도 계산량이 n²·n³처럼 비교적 천천히 늘어나는 방법인데요, 이론상 다항 시간이어도 n의 1만 제곱 단계가 필요하면 현실에선 쓸모가 없어요. 다만 기사는 어떤 문제가 다항 시간에 풀린다는 증명이 나오면 대개 개선이 뒤따라 결국 효율적인 방법으로 이어졌다고 설명했어요. 애런슨은 네이처에 "지수 시간이 필요해서 어렵다는 생각 자체가 끝난다는 게 문제"라고 말했어요.

   ▶ 같은 기사 — 반대 방향의 신호도 함께 실렸어요. 모든 공개키 암호가 무너지려면 'P = NP'라는 오래된 난제가 참이어야 하는데, 대부분의 연구자는 그럴 가능성이 낮다고 봐요. 오히려 이번 주 앤트로픽과 OpenAI가 발표한 이론 컴퓨터과학 결과들은 비슷한 문제들이 어렵다는 쪽을 가리킨다고 기사는 전했어요. MIT의 라이언 윌리엄스(Ryan Williams)는 행렬 곱셈 알고리즘의 지수가 너무 작아질 수는 없다는 결과를 꼽으며 "효율적 계산의 한계를 증명하는 완전히 새로운 틀을 주는 것 같다"고 평가했어요.

**지금 어디까지 왔나 (11월 27일 16시 기준)**

소문은 블로그 댓글에서 중앙은행 기자회견을 거쳐 네이처 기사까지 올라왔지만, 확인된 사실은 13시 기준과 같아요. 연구소의 공식 발표는 여전히 없고, 소문의 근거는 애런슨이 말한 익명 소식통이에요. 네이처가 더한 건 두 가지 관점이에요. 소인수분해 다항 시간 결과가 당장은 실용적이지 않더라도 '어렵다'는 전제는 무너질 수 있다는 애런슨의 경고, 그리고 같은 주에 나온 AI 증명들이 오히려 계산의 한계를 보여 준다는 윌리엄스의 평가예요. 다만 네이처 기사 뒷부분은 로그인이 필요해 이 글은 공개된 앞부분 기준이에요.

## 11월 28일 03시

6. **타원곡선 이산로그, '결정론적 준지수' 논문 등장 (11월 27일, IACR ePrint)**

   중국 저장대(Zhejiang University) 류수창(Shuchang Liu)·장빙성(Bingsheng Zhang)·런쿠이(Kui Ren)가 암호학 논문 저장소 IACR ePrint에, 소수체 위 타원곡선과 소수체 곱셈군의 이산로그 문제를 최악의 경우 p^(o(1)) 시간에 푸는 결정론적 알고리즘을 올렸어요. 이산로그는 "g를 몇 번 곱하거나 더해야 h가 되나"를 찾는 문제로, 타원곡선 서명·키 교환의 안전성이 여기에 기대요. 지금까지 RSA 쪽(소인수분해) 이야기가 중심이던 이 소문 흐름에서, 타원곡선 암호의 바탕을 직접 다룬 결과가 나온 건 처음이에요.

   초록에 따르면 가정 없이 증명된 결정론적 방법은 지금까지 p^(1/2) 수준이었고, 10월 지수 시간 가설(ETH) 반증 이후 다른 두 연구(Akshima 외, Kaarelson)가 무작위성을 쓰는 방식으로 타원곡선 이산로그의 준지수 해법을 먼저 냈대요. 이번 논문은 무작위 비트와 일반화 리만 가설(GRH) 없이 같은 수준에 닿았다고 주장해요.

   ▶ 같은 논문 — 다만 결과 전체가 OpenAI가 10월에 낸 '코시-에르미트 불리언 텐서 축약 구성'이 맞다는 가정 위에 서 있어요. 시간 상한 2^(O(b/√(log log b)))도 숨은 상수가 있는 점근식이라, 실제 256비트 곡선을 얼마 만에 깰 수 있는지는 나오지 않아요. 5번 항목에서 네이처가 짚은 '이론상 빠름'과 '실제로 쓸 수 있는 속도'의 차이가 여기에도 그대로 남아 있는 것. 논문은 AI 연구소가 아닌 대학 연구진의 것이고, 다른 연구자의 검토는 아직 없어요.

**지금 어디까지 왔나 (11월 28일 03시 기준)**

연구소가 암호를 깼다는 공식 발표는 여전히 없어요. 새로 생긴 건 공개 논문의 흐름이에요. OpenAI의 10월 결과를 전제로 한 대학 연구진의 원고가 타원곡선 이산로그까지 '이론상 준지수'로 끌어내렸다고 주장하고 있어요. 다만 조건부 정리이고 실전 속도는 밝혀지지 않아, 애런슨이 말한 '어렵다는 전제의 붕괴'가 이론에서 어디까지 왔는지를 보여 주는 단계예요.

## 11월 28일 05시

7. **애런슨 "곧 이론 암호해독 돌파 발표, 다만 당장 위험하진 않아" (11월 27일, 스콧 애런슨 블로그)**

   소문을 처음 활자로 옮겼던 애런슨이 추수감사절 저녁 금융 뉴스레터 기자의 전화를 받는 가상 대화 형식의 글을 올렸어요. "AI 연구소가 RSA를 깼냐"는 질문에, 연구소들이 곧 이론 암호해독(theoretical cryptanalysis)의 큰 돌파를 발표한다는 구체적인 정보가 있다고 답했어요. 다만 그 돌파는 지금 배포된 어떤 암호 체계에도 "임박한 위험"으로 이어지지 않는다고 했고, 더 자세한 건 기록에 남기며 말할 수 없다고 했어요. 1번 항목에서 "폭탄을 쥐고 있다는 건 거의 확실하다"고 했던 그가, 그중 하나에 대해선 '이론 결과이고 실전 위협은 아니다'라고 직접 밝힌 거예요.

   ▶ 같은 글 — 그와 별개로 '진짜라면 당장 위험한' 해독에 관한 소문도 끝없이 들었다고 했어요. 연구소발 수학 돌파 소문이 여러 번 맞았기 때문에 진지하게 받아들일 수밖에 없고, 지금의 암호 규약이 "새로 초인적이 된 AI 수학자들의 공세"를 흠집 없이 견딘다면 놀라운 행운일 거라고 봤어요. 하지만 이쪽은 "구체적이고 행동할 만한 정보는 없다"고 선을 그었어요.

**지금 어디까지 왔나 (11월 28일 05시 기준)**

달라진 건 소문의 결이에요. 소문을 가장 크게 퍼뜨린 애런슨이 '곧 나올 결과는 이론 돌파이고 당장의 위험은 아니다'라고 구체적으로 말했어요. 실제 암호를 위협하는 결과에 대해서는 여전히 소문만 있고 구체적 정보는 없다고 했어요. 연구소의 공식 발표는 아직 없고, 다음 확인 지점은 애런슨이 예고한 발표가 어떤 문제(소인수분해·이산로그·격자)를 다루는지, 6번 항목의 저장대 논문처럼 조건부·점근 결과인지예요.

## 11월 29일 23시

8. **암호학자 21명, '암호 사고 검토 그룹' 결성 (11월 27~29일, CIRG 웹사이트)**

   이름난 암호학자 21명이 '암호 사고 검토 그룹(Cryptography Incident Review Group, CIRG)'을 만들었어요. 사이트는 27일 해커뉴스에 처음 올라왔고, 29일 보안 연구자 스티브 와이스(Steve Weis)와 MIT 미디어랩 전 소장 이토 조이(Joi Ito)가 X에 알리며 퍼졌어요. CIRG는 암호해독의 진전을 검토하고, 암호가 깨졌을 때 어떻게 공개하고 영향받는 쪽과 소통하며 암호 체계를 어떻게 버티게 할지 조언하겠다고 밝혔어요. '성명' 칸에는 "곧 나올 성명"이라는 한 줄만 있어요. 이토는 "최근 암호 진전에 관한 성명"을 지켜보라고 했어요.

   명단에는 스탠퍼드 댄 보네(Dan Boneh), 존스홉킨스 매슈 그린(Matthew Green), MIT 야엘 타우만 칼라이(Yael Tauman Kalai)·비노드 바이쿤타나탄(Vinod Vaikuntanathan), 미시간대 크리스 파이커트(Chris Peikert), IBM 바딤 류바솁스키(Vadim Lyubashevsky)가 있어요. 3번 항목에서 글레이저가 들었다던 격자 암호(RLWE) 쪽의 핵심 연구자들이 상당수인데요. 5번 항목에서 네이처에 'AI 증명들이 계산의 한계를 보여 준다'고 평가했던 MIT 라이언 윌리엄스도 이름을 올렸어요. 회원은 개인 자격이라고 적었어요.

   ▶ 같은 시점 — 7번 항목에서 애런슨이 '곧 이론 암호해독 돌파가 발표된다'고 쓴 날 사이트가 처음 공개됐어요. 다만 CIRG는 어떤 결과를 검토하는지, 특정 연구소와 연락하고 있는지 밝히지 않았어요. 두 일이 이어져 있다는 건 아직 시점이 겹친다는 것뿐이에요.

**지금 어디까지 왔나 (11월 29일 23시 기준)**

연구소의 공식 발표는 여전히 없어요. 달라진 건 대비의 주체예요. 26일엔 영국 중앙은행이 금융기관에 AI발 암호 위험 대비를 권고했고, 이번엔 암호학계 스스로 '깨졌을 때 어떻게 알리고 대응할지'를 다룰 창구를 만들었어요. 보안 업계에서 소프트웨어 취약점을 찾으면 고치기 전에 제조사에 먼저 알리는 '책임 있는 공개' 관행을 암호 수학에 맞춰 준비하는 셈인데요. 다음 확인 지점은 CIRG의 첫 성명이 어떤 문제(소인수분해·이산로그·격자)를 다루는지, 그리고 애런슨이 말한 대로 '이론 결과이고 당장의 위험은 아니다'라는 평가를 붙이는지예요.

## 11월 30일 03시

9. **머스크 "RSA 해독 소문, 몇 사람한테서 들었다" (11월 29일, X)**

   일론 머스크(Elon Musk)가 "프런티어 연구소 한 곳이 2048비트 RSA를 깼다는 소문이 여전히 돈다"는 글에 "몇 사람한테서 이 얘기를 들었다"고 답했어요. 원 글은 앱 개발자 프란츠 브루크호프(Franz Bruckhoff)가 28일 올린 것으로, RSA 키를 타원곡선(Ed25519)이나 양자내성 혼합 방식(X25519 + ML-KEM)으로 바꾸라는 대비책 10가지를 담았어요. 지금까지 소문에 이름을 걸고 말한 사람은 대부분 학자(애런슨·글레이저)나 중앙은행(영국은행)이었는데요. 이번엔 프런티어 연구소 하나(xAI)를 이끄는 사람이 소문을 들었다고 밝힌 거예요.

   ▶ 같은 시점 — 머스크는 누구에게서 무엇을 들었는지 밝히지 않았어요. 7번 항목에서 애런슨은 '진짜라면 당장 위험한' 해독 소문은 끝없이 들었지만 구체적 정보는 없다고 했는데, 머스크의 말도 아직 그 '소문' 쪽에 머물러 있어요. CIRG 사이트의 성명 칸은 30일 새벽(한국 시각)에도 "곧 나올 성명" 한 줄 그대로예요.

**지금 어디까지 왔나 (11월 30일 03시 기준)**

연구소의 공식 발표도, CIRG의 성명도 아직 없어요. 소문을 들었다는 사람의 무게는 커졌지만, 확인된 사실은 그대로예요. 이론 돌파가 곧 발표된다는 애런슨의 말, 저장대의 조건부 이산로그 논문, 그리고 대비에 나선 영국은행과 암호학자 모임까지. 다음 확인 지점은 여전히 CIRG의 첫 성명과 애런슨이 예고한 발표가 무엇을 다루는지예요.

## 11월 30일 09시

10. **커런 "앤트로픽, MIT 비공개 워크숍서 격자 암호해독 결과 발표" (11월 29일, X·MLQ.ai)**

   AI 소식을 전해 온 앤드루 커런(Andrew Curran)이 소문에 처음으로 회사 이름과 날짜를 붙였어요. 앤트로픽이 11월 17일 MIT CSAIL에서 열린 초청제 '래티스 프런티어 워크숍'에서 이론 암호해독 결과를 발표했다는 주장이에요. 근거는 일정표예요. 둘째 날 정오 30분 세션 이름이 "앤트로픽 결과 이해하기"였다가 "토론"으로 바뀌었는데, MLQ.ai가 워크숍 사이트의 GitHub 기록에서 주최자 자코모 펜치(Giacomo Fenzi)가 16일 그 제목을 넣고 29일 바꾼 것을 확인했어요. 커런은 일정표의 학계 주최자·발표자 14명이 모두 CIRG(8번 항목) 창립 회원이라고 짚었어요. 그는 격자 암호에서 최신 기록을 바꿨지만 실제 시스템을 공격할 수준은 아닌 결과로 보고, 이르면 미국 시각 30일 발표가 나올 거라고 내다봤어요 (카드: 2026-11-30-0916-curran-anthropic-lattice-workshop).

   ▶ 같은 날 — 워크숍을 연 MIT 비노드 바이쿤타나탄(Vinod Vaikuntanathan)은 X에서 소문 중 "일부는 부풀려졌고 일부는 완전히 틀렸다"면서도, 암호의 안전 근거가 '사람들이 깨려다 실패해 왔다는 사실'에 기대 왔다며 그것만으론 부족해졌다고 썼어요. 클라우드플레어 CTO 데인 크네히트(Dane Knecht)는 자사로 오는 사람의 HTTPS 요청 72%가 이미 양자내성 키 합의를 쓴다며 서버 인증서 교체도 2027년 첫 적용을 목표로 한다고 밝혔어요. 앤트로픽의 공식 발표는 없고, 앤트로픽 엔지니어 스티브 와이스는 CIRG가 앤트로픽과 무관한 독립 모임이라고 했어요.

**지금 어디까지 왔나 (11월 30일 09시 기준)**

소문의 방향이 좁혀졌어요. 머스크가 들었다는 건 'RSA 해독'이었지만, 이름과 날짜가 붙은 쪽은 '격자 암호'예요. 격자 문제는 RSA가 아니라 새 양자내성 표준(ML-KEM 등)이 기대는 바탕이라, 맞다면 양자 시대에 대비해 갈아타는 중인 암호 쪽을 건드리는 이야기가 돼요. 다만 무엇이 발표됐는지는 여전히 아무도 공개하지 않았어요. 다음 확인 지점은 CIRG의 첫 성명과 앤트로픽의 공식 발표 여부예요.

## 11월 30일 21시

11. **피터 쇼어 "AI가 빠른 소인수분해를 찾았다는 소문, 실제 증거는 못 찾아" (11월 30일, X)**

   1994년 양자컴퓨터로 큰 수를 빠르게 소인수분해하는 알고리즘을 낸 피터 쇼어(Peter Shor) MIT 교수가 처음으로 이 소문에 입을 열었어요. 그는 AI가 (빠른 소인수분해 방법을) 찾았다는 소문이 있지만 "실제 증거는 찾을 수 없다"고 썼어요. 그러면서 AI 회사들이 세부 내용을 하나도 공개하지 않고도 빠른 소인수분해 알고리즘이 있다는 걸 보여 주는 건 꽤 쉽게 할 수 있다고 덧붙였어요.

   ▶ 같은 날 — 머스크가 들었다는 'RSA 해독'(9번)에 대해 RSA를 위협한 원조 연구자가 '보여 줄 방법이 있는데 아무도 보여 주지 않았다'고 짚은 셈이에요. 다만 커런이 이름을 붙인 앤트로픽 결과(10번)는 RSA가 아닌 격자 암호 쪽이라, 쇼어의 글이 그 주장까지 겨냥한 것인지는 분명하지 않아요.

**지금 어디까지 왔나 (11월 30일 21시 기준)**

소문은 두 갈래로 나뉜 채예요. 'RSA를 깼다'는 쪽은 머스크가 여럿에게 들었다고 했지만, 쇼어는 증거를 찾지 못했다고 했어요. '격자 암호 결과'는 워크숍 일정표라는 흔적이 있지만 내용은 여전히 비공개예요. 앤트로픽·OpenAI의 공식 발표와 CIRG의 첫 성명은 아직 나오지 않았어요.

## 12월 1일 00시

12. **코베이시 "앤트로픽 결과 사본 입수, 매우 중요… RSA는 아니다" (11월 30일, X·더블록)**

   응용 암호학자 나딤 코베이시(Nadim Kobeissi)가 앤트로픽이 이번 주 공개할 암호해독 결과의 사본을 입수했다며 "결과는 있다. 그리고 매우 중요하다"고 썼어요. 내용은 앤트로픽 발표 전까지 밝히지 않겠다면서도, RSA와는 관계없고 클로드에게 프롬프트를 주는 것만으로 찾아낸 것으로 보이며, 지금 운영되는 비트코인·이더리움에는 영향이 없을 거라고 했어요. 보안 연구자 마이클 데보노가 내놓은 제목 「2의 거듭제곱 원분환 위의 정수 격자와 작은 계수 모듈 격자에 대한 준다항 시간 양자 알고리즘」은 코베이시가 미리 공개한 해시값과 맞았고, 더블록이 직접 계산해 확인했어요 (카드: 2026-12-01-0000-kobeissi-anthropic-lattice-result).

   ▶ 같은 날 — 뉴사이언티스트의 제이컵 에런은 미국 정부 소식통이 "중요한 양자 이론 결과이지만 실용적 공격은 없다"고 전했다고 썼어요. 10번 항목에서 커런이 예상한 '격자 암호, 다만 실제 공격 수준은 아님'과 같은 방향이에요. 1·2번에서 연구소가 숨긴다는 논리에 회의적이던 엘리엇 글레이저는 이번엔 결과가 이 정도라면 몇 주 비밀로 할 일이 아니었다며 앤트로픽의 '책임 있는 공개'가 쓸데없는 공포를 키웠다고 비판했어요.

**지금 어디까지 왔나 (12월 1일 00시 기준)**

소문의 두 갈래 중 'RSA 해독'은 결과를 봤다는 사람이 직접 부인했고, '격자 암호'가 맞는 쪽으로 좁혀졌어요. 제목대로라면 양자컴퓨터를 전제로 한 이론 알고리즘이라 오늘 쓰는 암호를 당장 깨는 건 아니지만, 양자 시대에 대비해 갈아타는 중인 ML-KEM·ML-DSA의 바탕 구조를 다룬다는 점에서 의미가 커요. 다만 '작은 계수', '2의 거듭제곱 원분환' 같은 조건이 실제 표준 매개변수에 얼마나 들어맞는지는 논문이 나와야 알 수 있어요. 다음 확인 지점은 앤트로픽의 논문 공개와 CIRG의 첫 성명이에요.

## 12월 1일 06시

13. **애런슨 "링·모듈 LWE, 더는 양자적으로 어렵다고 볼 수 없어" (11월 30일, 블로그·로이터)**

   이 소문을 처음 크게 키운 스콧 애런슨(Scott Aaronson)이 블로그 글 「이제는 말할 수 있다」에서 12번의 논문 제목이 무슨 뜻인지 풀었어요. 결과가 맞다면 NIST 표준(ML-KEM 등)이 기대는 구조 있는 격자 문제, 링 LWE·모듈 LWE를 준다항 시간에 푸는 양자 알고리즘이 나온 것이고, 이 문제들은 "더 이상 양자적으로 어렵다고 볼 수 없다"는 것. 양자내성 암호 분야는 키가 커서 실무자들이 꺼리던 일반 LWE 같은 문제로 물러나게 될 거라고 봤어요. 같은 날 로이터는 소식통 3명을 인용해 앤트로픽이 양자내성암호 보안에 관한 공식 발표를 준비 중이며 이르면 그날 늦게 나올 수 있다고 보도했어요 (카드: 2026-12-01-0600-aaronson-ringlwe-quantum).

   ▶ 같은 날 — 애런슨은 지금 쓰는 암호에 임박한 위험은 아니라고 선을 그었어요. 양자컴퓨터가 필요하고, 상수가 커서 실용적이지 않고, 이런 방식은 단독으로 쓰이지 않는 경우가 많다는 이유예요. 더디코더가 전한 보안 연구자 잭 케이블(Jack Cable)도 널리 쓰이는 암호는 "당분간 안전하다"며 장기 계획의 문제라고 했어요. 다만 애런슨은 상수는 개선되곤 한다고 덧붙였고, 연구소들이 지금 암호에 대한 더 큰 위험을 쥐고 있다는 소문은 출처를 확인할 수 없다고 했어요.

**지금 어디까지 왔나 (12월 1일 06시 기준)**

결과의 성격은 '양자컴퓨터를 전제로 한, 구조 있는 격자 문제에 대한 이론 알고리즘'으로 거의 굳어졌어요. 오늘의 인터넷 암호를 깨는 건 아니지만, 각국이 양자 시대를 대비해 갈아타는 중인 표준의 바탕을 흔든다는 점에서 애런슨은 "암호해독의 거대한 진전"이라고 불렀어요. 앤트로픽의 논문과 CIRG의 첫 성명은 아직 나오지 않았어요.

## 12월 1일 09시

14. **앤트로픽, 격자 암호 논문 4편과 Lean 코드 공개 (11월 30일, X·GitHub)**

   소문의 실물이 나왔어요. 앤트로픽은 "내부 연구용 클로드 모델"이 찾은 격자 문제·격자 암호 이론 논문 4편과, 그 정리를 컴퓨터로 검사하는 Lean 4 형식화 코드를 GitHub에 올렸어요. 형식화도 AI가 썼고, 주요 정리 132개와 중간 정리 190개가 담겼다고 해요. 핵심인 첫 논문(283쪽)은 12·13번에서 유출된 제목 그대로, 2의 거듭제곱 원분환 위에서 랭크가 작은 모듈 격자 문제를 양자컴퓨터로 준다항 시간에 근사하는 알고리즘을 주장해요. 나머지 3편은 구조 없는 일반 격자 암호의 안전성 근거를 보강하는 결과예요. 앤트로픽은 스스로 "결과는 점근적이고, 알고리즘은 ML-KEM·ML-DSA의 매개변수에서는 실용적이지 않다"고 적었어요 (카드: 2026-12-01-0900-anthropic-lattice-papers-released).

   ▶ 같은 날 — 9번의 암호학자 검토 그룹 CIRG가 첫 성명을 냈어요. 앤트로픽은 11월 16일 위원 몇 명에게 결과를 넘겼고, CIRG는 이 공격이 가장 작은 표준 매개변수(ML-KEM-512·ML-DSA-44)에서도 2^1000번의 양자 연산으로 모자랄 만큼 비싸다고 평가했어요. 이론상 의미는 링 차수 n을 키워 보안을 올렸다면 양자 보안이 믿던 것보다 천천히 늘었을 거라는 데 있는데, 실제 표준은 n을 256으로 묶고 모듈의 랭크를 키우는 방식이라 바로 적용되지 않는다는 것. 다만 CIRG는 공격이 머지않아 개선될 수 있다고 봤고, 양자내성 암호로의 전환은 계속하되 쓸 수 있는 가장 높은 보안 등급을 고르고 수학적 바탕이 다른 방식을 섞으라고 권했어요. AI 연구소들에는 실패한 공격과 들인 노력까지 공유해 달라고 요청했어요.

## 12월 1일 12시

15. **사이언티픽 아메리칸 "이론상 빠르지만 실제 키 크기에선 무차별 대입보다 느려" (11월 30일, 테크밈)**

   과학 매체도 결과를 정리했어요. 사이언티픽 아메리칸(Scientific American)은 앤트로픽의 알고리즘이 특정 모듈 격자 문제를 이론상 더 빨리 풀지만, 실제로 쓰는 키 크기에서는 모든 경우를 다 대입해 보는 무차별 대입보다도 느리다고 썼어요. 14번에서 앤트로픽과 CIRG가 밝힌 "실용적이지 않다"를 한 문장으로 옮긴 셈이에요. 같은 날 보안 전문가 브루스 슈나이어(Bruce Schneier)는 글에서 "새 양자내성 격자 알고리즘은 RSA나 디피-헬먼처럼 1970년대부터 쓰인 알고리즘보다 공격하기 쉬운 표적"이고 격자 암호 안전성은 아직 비교적 새로운 연구 분야라고 지적했어요(킴 제터 기자의 X 인용 기준). 다만 사이언티픽 아메리칸 원문은 확인하지 못했고 테크밈 헤드라인 기준이에요.

16. **OpenAI 마크 첸, "암호 깨는 수학에 AI 쓰지 말라" 내부 지시 (11월 30일, 디인포메이션)**

   OpenAI 연구 총괄 마크 첸(Mark Chen)이 사내 연구자들에게 암호를 깰 수 있는 수학 문제에 회사 AI를 쓰지 말라고 지시했다고 디인포메이션이 내부 메시지를 근거로 보도했어요. 그런 돌파가 "인터넷을 녹여 버릴" 수 있다는 이유였다고 해요. 기사를 쓴 스테파니 팔라졸로 기자는 X에서 암호 연구 자체를 멈추는 게 아니라 직원들이 제각각 모델에 암호 질문을 하거나 혼자 연구하지 말라는 것이라고 덧붙였어요. 소문이 처음 OpenAI와 앤트로픽 둘을 함께 겨눴던 만큼, OpenAI가 이 문제를 어떻게 다루는지 처음 드러난 대목이에요 (카드: 2026-12-01-1200-openai-chen-crypto-math-halt). 원문은 유료라 확인하지 못했고, OpenAI 모델이 실제로 암호 관련 결과를 낸 적이 있는지는 보도 요약에 나오지 않았어요.

**지금 어디까지 왔나 (12월 1일 12시 기준)**

2주 동안의 소문은 '양자컴퓨터를 전제로 한, 구조 있는 격자 문제에 대한 이론 알고리즘'으로 결론 났어요. RSA나 오늘의 인터넷 암호를 깨는 결과는 아니었고, 앤트로픽과 CIRG, 사이언티픽 아메리칸 모두 현행 표준(ML-KEM·ML-DSA)에 실제 영향은 없다고 봤어요. 이제 관심은 결과 자체에서 AI 연구소가 이런 결과를 어떻게 다루느냐로 옮겨 가고 있어요. 앤트로픽은 공개 2주 전 외부 암호학자들에게 먼저 넘겼고, OpenAI는 사내에서 이런 연구를 함부로 하지 말라고 막았어요. 남은 쟁점은 CIRG가 꼽은 대로 공격이 개선돼 실제 표준의 비용까지 내려올 수 있는지, 그리고 Lean 코드 전체를 외부에서 다시 빌드해 형식 증명이 논문과 맞는지 확인하는 일이에요.

## 12월 2일 00시

17. **네이처 "인터넷은 당분간 안전…결과는 '이론의 나라'에" (12월 1일, 네이처)**

   과학 학술지 네이처(Nature) 뉴스팀이 암호학자들의 반응을 모았어요. MIT 야엘 칼라이(Yael Kalai)는 결과가 "이론의 나라(theoryland)"에 있고 "우리가 사는 세상에서 바뀐 건 아무것도 없다"고 했고, 클라우드플레어(Cloudflare) 연구진도 배포된 암호에 영향이 없다고 성명을 냈어요. 알고리즘이 지금보다 훨씬 큰 양자컴퓨터를 요구하는 데다 '은하적' 비효율 때문에 실제 키를 깨려면 우주적인 시간이 걸린다는 이유예요. 구조 있는 격자 방식의 뿌리인 2005년 격자 암호를 만든 오데드 레게브(Oded Regev)는 "오히려 양자내성 체계의 강점과 약점, 앞으로 어떻게 고쳐야 할지를 더 잘 알게 됐다"고 했고, UCL의 토비 큐빗(Toby Cubitt)은 "소문이 현실보다 훨씬 무서웠다"고 평했어요. 칼라이는 앤트로픽이 공개 전 11월 16일 MIT에서 CIRG와 비공개 회의를 열어 결과를 넘겼다고 확인했어요 (카드: 2026-12-02-0000-nature-anthropic-lattice-theoryland).

   ▶ 같은 날 — 네이처는 OpenAI가 비슷한 결과를 쥐고 있는지는 여전히 불분명하고, AI 회사들이 공개하지 않았거나 미국 정부에만 알린 결과가 더 있을 수 있다는 연구자들의 말도 전했어요. 16번의 마크 첸 지시와 함께, 남은 물음이 '결과가 맞나'에서 '연구소가 무엇을 쥐고 있나'로 옮겨 가고 있다는 대목이에요. 격자 암호 연구자 크리스 파이커트(Chris Peikert)도 X에서 논문이 던지는 "덜 분명한 점과 새 질문"을 짚는 글타래를 올렸는데, 전문은 확인하지 못했어요.

## 12월 3일 06시

18. **NSA·CISA·ONCD "AI 회사들이 일부 암호에 영향 주는 발견 알려와" (12월 2일, 더레코드·넥스트거브)**

   2주 동안 소문과 논문으로만 오가던 이야기에 미국 정부가 처음 공식적으로 입을 열었어요. 국가안보국(NSA)·사이버보안·인프라보안국(CISA)·국가사이버국장실(ONCD)은 공동 성명에서 AI 회사들이 "현재 쓰이는 일부 암호 체계의 안전성에 영향을 주는 최근 발견"을 정부에 책임 있게 알려 왔고, 이것이 기존 양자컴퓨터 우려와 함께 위협이 된다고 밝혔어요. 다만 그 발견이 "즉각적이고 광범위한 위협은 아니다"라는 평가를 붙였어요. 성명은 '프런티어 SI(초지능) 회사들'이라고 복수로 썼고 회사 이름은 밝히지 않았어요. 더레코드는 이 경고가 14번의 앤트로픽 격자 연구를 가리키는지 분명하지 않다고 썼고, 이번 지침은 격자 기반 양자내성 표준을 그대로 두었어요 (카드: 2026-12-03-0600-nsa-cisa-ai-crypto-disclosure).

   ▶ 같은 날 — NSA는 따로 낸 보도자료에서 국가안보 시스템의 양자내성 암호 전환을 "즉시 가속하라"고 했어요. 정부 사용이 승인되지 않은 암호를 찾아 없애고, 당장 못 바꾸는 시스템엔 3,072비트 RSA처럼 더 큰 키를 임시로 쓰라는 권고예요. 넥스트거브는 2027년(새 시스템 지원)·2030년(낡은 시스템 퇴출)이라는 기존 일정에 새 마감일은 붙지 않았다고 전했어요. 반면 CISA 경보는 "기술 회사들과 협의한 현재 평가로는 즉각적인 위협이 아니다"라고 훨씬 차분했어요. 소문을 처음 키운 스콧 애런슨은 이번엔 블로그에 성명만 옮기고 "정확히 무슨 뜻인지 추측하지 않겠다"고 적었어요. 17번에서 네이처가 전한 '정부에만 알린 결과가 더 있을 수 있다'는 물음에, 정부가 '알림은 있었다'까지만 답한 셈이에요. 그 발견이 무엇이고 어떤 암호가 영향을 받는지는 여전히 공개되지 않았어요.

## 12월 3일 15시

19. **빅테크 8곳 "양자내성 암호로 서둘러" 공동 성명…클라우드플레어 CEO "브리핑 받았다, 큰일" (12월 2~3일, 앤트로픽·OpenAI 블로그, X)**

   18번 정부 성명 다음 날, 아마존·앤트로픽·애플·클라우드플레어·구글·마이크로소프트·OpenAI·오라클이 미국 정부 지침대로 NIST 양자내성 암호 표준으로 "가능한 한 빨리" 옮기자는 두 문장짜리 공동 성명을 냈어요. 어떤 발견이 계기인지는 이번에도 없었어요. 대신 매슈 프린스(Matthew Prince) 클라우드플레어 CEO가 X에서 "무언가에 대해 브리핑을 받았고, 큰일이 맞다, 세부는 아직 말할 수 없다"며 양자내성, "어쩌면 '포스트 AI'라 불러야 할" 표준으로의 전환이 시급하다고 썼어요. 어떤 시스템이 해당되느냐는 물음엔 "RSA나 타원곡선 암호를 쓰는 모든 것"이라고 가정하라고 답했고, 다음 날 아침 클라우드플레어의 현황·계획·일정을 공개하겠다고 했어요 (카드: 2026-12-03-1500-big-tech-pqc-joint-statement).

   ▶ 같은 날 — 지금까지 공개된 유일한 결과인 14번 앤트로픽 연구는 양자내성 쪽 격자 문제를 다뤘고 현행 표준엔 영향이 없다는 평가였는데, 프린스는 이번에 기존 RSA·타원곡선을 짚었어요. 그는 12월 1일에도 "양자내성 전략은 여전히 안전하고, 기존 암호에 관해선 더 나올 것"이라고 쓴 바 있어요. 소문이 처음 말한 'RSA'로 이야기가 돌아온 셈이지만, 정부도 8개 회사도 발견의 내용은 밝히지 않았어요. 클라우드플레어가 예고한 일정 공개가 다음 확인 지점이에요.

## 12월 3일 21시

20. **발소르다 "256비트 타원곡선, 고전 공격에 깨졌을 가능성 높다" (12월 2일, 필리포 발소르다 블로그)**

   정부도 회사도 '어느 암호냐'를 밝히지 않자, 암호 엔지니어 필리포 발소르다(Filippo Valsorda)가 18번 NSA 권고문의 문구를 한 줄씩 읽어 답을 추정했어요. 발견을 알린 곳이 양자 연구자가 아니라 AI 회사였으니 고전 컴퓨터 공격이라는 것, 승인되지 않은 목록에 'P-384·P-521 외의 곡선'·'EdDSA'·'페어링 기반 암호'가 들어가고 RSA는 빠진 것이 P-256과 Ed25519를 가리킨다는 것, 하이브리드에 반대해 온 NSA가 X25519와 ML-KEM을 섞은 하이브리드를 지지한 것이 다급함을 보여 준다는 것이 근거예요. 그는 RSA 3072·P-384는 임시방편, ML-KEM·ML-DSA는 건전해 보인다며 TLS 키 교환부터 바로 옮기라고 권했어요. 다만 본인이 "급히 쓴" 해석이라 했고, 권고문엔 특정 곡선이 깨졌다는 말이 없어요 (카드: 2026-12-03-2100-valsorda-256bit-curves-likely-broken).

   ▶ 같은 날 — 19번에서 '브리핑을 받았다'던 프린스는 "끝장난 건 아니고 연구자들이 책임 있게 행동해 시간이 있다"면서도 "이제 훈련 상황이 아니다"라고 썼어요. 비탈릭 부테린은 '흘리기식 게시물' 대신 결과를 공개 과학 방식으로 냈어야 했다고 비판했고, 블록스트림의 애덤 백은 NSA 권고에 새로운 게 없다고 반박했어요(이데일리).

21. **비트코인 하루 8% 급락, 2년 2개월 만의 최저 (12월 3일, 이데일리·뉴스1)**

   비트코인은 거래 서명에 타원곡선 암호를 써요. 20번 해석이 퍼진 3일, 코인마켓캡 기준 오후 6시(한국 시각) 비트코인은 24시간 전보다 8.2% 넘게 내린 5만 5,800달러로 2024년 9월 이후 최저였어요(이데일리). 다만 이번 발견으로 비트코인을 실제로 훔칠 수 있다는 공개 근거는 없고, 미국 3개 기관도 "즉각적이고 광범위한 위협"은 아니라고 했어요. 로이터·WSJ 원문은 확인하지 못했어요 (카드: 2026-12-03-2100-bitcoin-two-year-low-crypto-fears).

   ▶ 같은 날 — 소문이 시작된 뒤 처음으로 암호 이야기가 시장 가격으로 번졌어요. 정부·회사가 내용을 밝히지 않는 동안 해석이 가격을 움직이는 상황이라, 19번에서 클라우드플레어가 예고한 일정 공개와 연구소의 결과 공개 시점이 다음 확인 지점이에요.

## 12월 4일 00시

22. **클라우드플레어, 양자내성 전환 목표 2029→2027년…독일 BSI도 촉구 (12월 3일, 클라우드플레어 블로그·더디코더)**

   19번에서 프린스 CEO가 예고한 일정이 나왔어요. 클라우드플레어는 회사 전체를 양자내성 암호로 옮기는 목표를 2029년에서 2027년으로 2년 당기고, 이유로 양자컴퓨터에 더해 "AI로 빨라진 연구"를 들었어요. 그동안은 녹화해 뒀다 나중에 푸는 공격을 막는 암호화를 먼저 바꾸고, 상대를 확인하는 인증은 깨지기 전에만 바꾸면 된다고 봤는데, 이제 인증 전환에도 "가속 페달을 밟는다"고 했어요. 2027년까지 내부 인증기관과 모든 제품을 바꾸고 주요 협력 업체에도 양자내성 암호를 의무화하겠다고 했고, RSA·타원곡선을 쓰는 모든 시스템이 대상이에요. 같은 날 독일 연방정보보안청(BSI)도 미국 기관들에 이어 빠른 전환을 촉구하고 TLS 1.3 하이브리드 키 교환을 승인했어요(더디코더) (카드: 2026-12-04-0000-cloudflare-pq-2027).

   ▶ 같은 날 — 18번 NSA 지침엔 새 마감일이 없었는데, 기업 쪽에서 처음으로 구체적인 날짜가 나왔어요. 다만 클라우드플레어 글에도 발견의 내용과 영향받는 암호는 없어, 20번 발소르다의 '256비트 타원곡선' 해석은 여전히 해석으로 남아 있어요.

23. **17년 잠든 비트코인 지갑 4개 움직여…숄레 "아주 오래된 지갑들이 조금씩 비워지는 중" (12월 3일, 코인데스크·X)**

   비트코인 첫해 무렵(2009~2010년) 이후 움직이지 않던 지갑 4개가 3일 각각 50BTC, 모두 200BTC(약 1,100만 달러)를 옮겼다고 코인데스크가 웨일 얼러트 자료로 전했어요. 이 초기 지갑들은 공개키가 블록체인에 그대로 드러나는 옛 형식(P2PK)이라 암호가 깨지면 가장 먼저 위험해지는데요. 코인데스크는 새 주소가 돈을 쓸 때까지 키를 감추는 형식(P2WSH)이라, 주인이 키를 숨기려 옮긴 것으로 "보인다"고 해석했어요. 주인이 누구인지, 도난인지는 밝혀지지 않았어요. 같은 날 ARC-AGI를 만든 프랑수아 숄레(François Chollet)는 "여러 사람에게서 BTC는 아마 끝났다는 얘기를 듣는다"고 쓴 뒤, "아마 아무것도 아니겠지만" 아주 오래된 지갑들이 조금씩 비워지고 있다고 덧붙였어요.

   ▶ 같은 날 — 21번 가격 급락 뒤, 시장의 관심이 '실제로 털리는 지갑이 있나'로 옮겨 갔어요. 지금까지 확인된 건 지갑이 움직였다는 사실뿐이고, 클라우드플레어 연구자들은 비트코인 암호를 깰 양자컴퓨터는 지금 없다고 했다고 코인데스크는 전했어요. 미국 정부 지침과 기업 성명에도 비트코인은 나오지 않아요.

## 12월 4일 06시

24. **NYT "NSA, 오픈AI·앤트로픽에 암호 연구 중단 요청" (12월 3일, 뉴욕타임스·X)**

   NSA가 최근 몇 주 사이 두 연구소에 암호 연구를 멈추고, 이어지는 연구는 NSA와 긴밀히 협의하는 소규모 팀에만 맡기라고 요청했다고 뉴욕타임스가 익명 소식통을 인용해 보도했어요. 보도한 더스틴 볼츠 기자는 "연구가 어디로 가는지에 대한 커지는 우려"를 반영한 요청이라고 X에 썼어요. 원문(유료)은 확인하지 못했고 Techmeme 헤드라인과 기자의 글 기준이에요 (카드: 2026-12-04-0600-nsa-asked-labs-pause-crypto).

   ▶ 같은 날 — 18번 공동 성명은 회사들이 발견을 '알려 왔다'고만 했는데, 정부가 연구 자체를 관리하려 한다는 보도가 나왔어요. 오픈AI가 사내에 암호 수학에 모델을 쓰지 말라고 지시했다는 앞선 보도와 같은 방향이에요. 두 회사와 NSA의 공식 확인은 아직 없어요.

25. **앤트로픽 주가 상장 후 최고, 비트코인과 반대로 (12월 3일, 모틀리풀·포천)**

   앤트로픽 주가는 3일 장중 123.20달러까지 올라 상장 후 최고가를 썼고, 6거래일 사이 74달러 안팎에서 120달러 가까이 올랐어요. 모틀리풀은 투자자들이 NSA 경고와 앤트로픽의 암호 연구를 '팔 수 있는 보안 역량'의 증거로 읽었다고 전했어요. 같은 날 비트코인은 8% 넘게 떨어져 약 5만 1,000달러까지 밀렸다가 5만 4,000달러 안팎으로 돌아왔고, 전체 암호화폐 시가총액은 2조 달러 아래로 내려갔어요(포천). 전 NSA 사이버보안국장 롭 조이스(Rob Joyce)는 "전략적 소집령이지 전술적 비상사태는 아니다"라고 했어요 (카드: 2026-12-04-0600-anthropic-stock-record-high).

   ▶ 같은 날 — 21번에서 가격으로 번진 암호 이야기가, 시장에선 '발견한 쪽'과 '위험에 노출된 쪽'을 갈라 반대로 움직이게 했어요. 다만 앤트로픽은 자사 연구가 지금의 보안 시스템엔 실질적인 영향이 없다고 밝혀 왔어요.

## 12월 4일 09시

26. **FT "NSA 경고 부른 건 두 연구소의 미공개 발견…RSA-2048은 무사" (12월 3일, FT·디크립트)**

   파이낸셜타임스는 소식통 2명을 인용해, NSA의 양자내성 암호 전환 경고를 부른 건 앤트로픽이 11월 30일 공개한 격자 암호 논문이 아니라 오픈AI와 앤트로픽이 따로 알린 미공개 발견이었다고 보도했어요. 그 발견으로 RSA-2048이 뚫리진 않았고, 기존 암호가 예상보다 일찍 AI의 위협을 받을 수 있다는 신호였다는 것이에요. 영국 국가사이버보안센터(NCSC)의 올리 화이트하우스 최고기술책임자는 FT에 "그 발견은 유효하다"며 "지금 쓰이는 다른 알고리즘"에 관한 것이지만 "당장의 위협은 아니다"라고 했어요. 원문(유료)은 확인하지 못했고 Techmeme 헤드라인과 디크립트 보도 기준이에요 (카드: 2026-12-04-0900-ft-nsa-alert-not-rsa).

   ▶ 같은 날 — 소문의 한 축이던 'RSA 해독'설은 FT 보도로 한 번 더 부정됐고, 14번 앤트로픽 논문과 18번 정부 경고가 별개라는 점도 처음 드러났어요. 반면 영국 정부 쪽에서 발견이 실재한다는 확인이 나와, 20번 발소르다의 '256비트 타원곡선' 해석처럼 다른 공개키 암호를 가리킨다는 추정은 여전히 열려 있어요. 어느 알고리즘인지는 아직 공개되지 않았어요.

## 12월 4일 15시

27. **코인베이스 CEO, 양자내성 암호 '코드 레드' 선포 (12월 3일, 디크립트·비즈니스인사이더)**

   브라이언 암스트롱 코인베이스 CEO가 18번 NSA 경고 다음 날 사내 메시지로 '코드 레드'를 선포하고 양자내성 암호 전환을 회사 최우선 과제로 올렸어요. "당장의 위협은 없고 코인베이스와 암호화폐는 안전하다"면서도 새 발견이 전환 일정을 앞당길 수 있다며 연말까지 고객 자산 보호를 강화하겠다고 했고, 보관 중인 비트코인 대부분은 공개키가 드러나지 않은 주소에 있다고 했어요. 코인베이스는 전체 비트코인의 약 12%를 보관해요 (카드: 2026-12-04-1500-coinbase-code-red-pq).

   ▶ 같은 날 — 정부 경고와 빅테크 공동 성명에 이어 최대 거래소까지 움직였지만, 비트코인 네트워크 자체의 서명 방식은 거래소가 아니라 개발자 합의로만 바뀐다는 한계는 그대로예요.

## 12월 4일 18시

28. **크롬, 2027년 3월 15일부터 P-256 인증기관 신뢰 중단 (12월 3일, 구글 보안 블로그)**

   구글은 크롬이 2027년 3월 15일부터 ECDSA P-256 키를 쓰는 인증기관(CA)을 더는 믿지 않을 계획이라고 밝혔어요. 그날 이후 P-256 인증기관으로 이어지는 인증서를 쓰는 사이트에는 화면 전체를 가리는 경고가 떠요. 구글은 영향받는 인증기관에 모두 연락했다며, 사이트 운영자에게 그 전에 P-256을 쓰지 않는 인증기관(되도록 CNSA 1.0 기준)에서 새 인증서를 받고, 서버 키도 옮기고, 하이브리드 ML-KEM 키 교환(X25519MLKEM768)을 쓰라고 권했어요. 웹 전체의 양자내성 인증을 위한 머클 트리 인증서(MTC)는 내년 초 아주 이른 시점에 쓸 수 있게 하겠다고 했어요 (카드: 2026-12-04-1800-chrome-p256-ca-distrust).

   ▶ 같은 날 — 20번에서 발소르다가 '깨졌을 가능성이 높다'고 꼽은 256비트 타원곡선 중 P-256에 대해, 주요 브라우저가 처음으로 구체적인 퇴출 날짜를 정했어요. 구글도 어떤 발견 때문인지, 얼마나 약해졌는지는 밝히지 않았고, 발표는 크롬의 "의도"로 적혀 있어 다른 브라우저가 따를지는 아직 나오지 않았어요.

## 12월 5일 18시

29. **비트코인 코어 개발자 9명, 1월 말까지 양자내성 BIP 초안 (12월 3~4일, 더블록·이데일리)**

   피터르 윌레(Pieter Wuille), 맷 코랄로(Matt Corallo) 등 비트코인 코어 개발자 9명이 타원곡선 암호 없이 비트코인을 주고받을 수 있게 양자내성 서명 방식, 이를 스크립트에 넣는 법, 새 출력 유형을 2027년 1월 말까지 제안하겠다고 밝혔어요. 이들은 "구체적인 공격을 알지 못하고 비공개 정보도 없다"면서도 지금이 움직일 때라고 했어요. 지난달 블록의 17%를 캔 채굴풀 F2Pool의 왕춘 공동창업자는 잘 설계되고 증명 가능하게 안전하면 지지하겠다고 했어요. 그사이 비트코인은 2년여 만에 5만 달러 아래로 내려갔고, 글래스노드는 3일 손실 실현 매도가 40억 달러로 2022년 6월 기록(32억 달러)을 넘어 "역대 최대 항복의 날"이었다고 밝혔어요 (카드: 2026-12-05-0900-bitcoin-post-quantum-bips).

   ▶ 같은 날 — 27번 코인베이스의 '코드 레드'에 이어 네트워크 자체를 바꿀 개발자들이 일정을 내놨어요. 다만 BIP는 초안일 뿐이고, 공개 검토와 사용자 지지를 얻어야 실제로 적용돼요.

30. **"OpenAI가 P=BQP 증명" 소문, OpenAI 연구자가 부인 (12월 4일, X)**

   4일 X에서 OpenAI가 'P=BQP', 즉 양자 컴퓨터가 빠르게 푸는 문제를 일반 컴퓨터도 모두 빠르게 푼다는 걸 증명했다는 소문이 퍼졌어요. 맞다면 소인수분해·타원곡선에 기대는 공개키 암호 전체를 일반 컴퓨터로 깰 길이 열리는 주장이라 파장이 컸는데요. 윌 디퓨(Will Depue)가 OpenAI 고위 인사들에게 들었다며 사실이 아니라고 했고, OpenAI 연구자 댄 로버츠(Dan Roberts)가 "그런 결과는 없다고 확인해 줄 수 있다"며 부인했어요 (카드: 2026-12-05-1200-openai-bqp-rumor-denied).

   ▶ 같은 날 — 회사 차원의 공식 입장은 나오지 않았어요. 뉴사이언티스트는 OpenAI가 지난주 낸 AI 작성 수학 논문 안에 더 어려운 문제의 풀이가 숨어 있었다고 보도했고, 로버츠는 "우린 알았다"고만 답했어요.

31. **글레이저 "P=BQP보다 P-256 돌파 근거가 훨씬 강해" (12월 4일, X)**

   소문이 부인된 뒤 수학자 엘리엇 글레이저(Elliot Glazer)는 "P-256이 깨졌다는 근거가 P=BQP 근거보다 훨씬 강하다"고 정리했어요. 근거로는 28번 구글의 P-256 퇴출 결정과 브루스 슈나이어의 경고를 꼽았어요. 루크 허치슨(Luke Hutchison)도 P=BQP가 증명됐을 가능성은 거의 없고 증명된 것으로 보이는 건 P-256 쪽이라며, 설령 P=BQP라 해도 무너지는 건 RSA·타원곡선·디피-헬먼뿐이고 격자·해시 기반 양자내성 암호는 남는다고 했어요. 글레이저는 정보를 쥔 내부자들이 지인들이 비트코인을 팔 때까지 공개를 미뤘다고도 주장했는데, 근거는 대지 않았어요 (카드: 2026-12-05-1800-glazer-p256-over-bqp).

   ▶ 같은 날 — 20번에서 발소르다가 NSA 권고문을 근거로 256비트 타원곡선이 고전 공격에 약해졌을 가능성이 높다고 본 해석과 같은 방향이에요. 다만 어느 연구소가 어떤 알고리즘을 얼마나 약하게 만들었는지는 여전히 공개되지 않았고, 두 사람 모두 공개 신호를 읽은 추정이에요.

## 12월 6일 06시

32. **OpenAI·앤트로픽 공동 성명 "출시 전 모델이 일부 암호 약점 찾았다" (12월 5일, 두 회사 공식 블로그)**

   두 회사가 처음으로 회사 이름을 걸고, 각자 연구진이 출시 전 모델을 시험하다 인터넷을 지키는 일부 암호에서 약점을 따로 찾았다고 확인했어요. 약점은 암호 밑의 수학에 원래 있던 것이고, NIST 양자내성 표준엔 영향이 없으며 대중에게 당장의 위협도 아니라고 했어요. 발견은 곧바로 미국 정부에 알렸고 무엇을 언제 공개할지도 함께 정했다며, 18번 12월 2일 NSA 발표가 이 발견을 가리킨다고 밝혔어요. 14번 앤트로픽 격자 암호 논문과는 관련이 없다고 했고, 두 회사 시스템의 양자내성 전환 목표를 몇 년 뒤에서 2027년 상반기로 당겼어요. 방법과 정확한 발견 시점은 공개하지 않고, 가장 강한 모델의 보안을 높이고 모델이 널리 쓰이는 암호 공격을 돕지 못하게 막겠다고 했어요 (카드: 2026-12-06-0600-openai-anthropic-crypto-joint-statement).

   ▶ 같은 날 — 26번 FT의 '두 연구소의 미공개 발견' 보도가 당사자 확인으로 굳어졌어요. 다만 20번·31번의 '256비트 타원곡선' 해석이 맞는지는 이번 성명에도 답이 없어요. OpenAI 마크 첸은 X에 "우리 회사들을 넘어서는 문제"를 앤트로픽과 함께 다루겠다고 썼어요.

33. **애런슨 "연구소에 P=BQP 증명은 없었다…암호 결과는 있었다" (12월 5일, 애런슨 블로그)**

   30번 소문은 투자자 마틴 셰크렐리(Martin Shkreli)의 X 글에서 나왔고, 그는 이후 용어를 잘 모른 채 전화로 들은 얘기를 옮겼을 뿐이라고 물러섰어요 (카드: 2026-12-05-2100-shkreli-bqp-source). 1번에서 '폭탄'을 말했던 스콧 애런슨은 블로그에서, 셰크렐리 글로 양자컴퓨팅 주식 시가총액이 10억 달러쯤 빠졌고 셰크렐리가 그 종목들을 공매도해 왔다고 지적했어요. 그는 P=BQP가 되려면 P=BPP와 BPP=BQP가 둘 다 증명돼야 해 매우 어렵다며 소문이 전달 중에 뒤틀렸다고 봤고, 32번 성명을 근거로 영향받는 건 타원곡선·RSA·디피-헬먼 중 일부일 가능성이 높다고 추정했어요.

   ▶ 같은 날 — 연구소 쪽 공식 문장(32번)과 이론가의 해석(33번)이 하루에 나란히 나왔어요. 애런슨의 대상 알고리즘 추정은 성명에 없는 그의 판단이에요.

34. **OpenSSH, 기본 키를 Ed25519에서 ECDSA P-384로 (12월 3일 커밋, GitHub·긱뉴스)**

   OpenSSH 개발자 데이미언 밀러(Damien Miller)가 `ssh-keygen`이 아무 옵션 없이 만드는 기본 키를 Ed25519에서 ECDSA로 바꾸고, ECDSA 기본 크기를 256비트에서 384비트(P-384)로 올리는 커밋을 3일 OpenBSD에 넣었어요. 서버 접속 키를 만드는 거의 모든 사람이 쓰는 도구의 기본값이 바뀐 것이에요. 커밋 메시지엔 바꾼다는 내용과 검토 승인만 있고 이유는 적혀 있지 않아요.

   ▶ 같은 날 — 20번 발소르다가 '깨졌을 가능성'을 말한 256비트 곡선(Ed25519 포함)에서, 발소르다가 임시방편으로 꼽은 P-384로 옮겨 간 셈이라 같은 흐름으로 읽히지만, 연결은 공개 신호를 맞춰 본 추정이에요. 해커뉴스 댓글에선 양자내성 키를 기본으로 하면 구형 시스템과 접속이 안 돼 호환성 때문에 P-384를 골랐을 거라는 추측이 나왔어요.

## 12월 6일 12시

35. **렛츠인크립트 "기본 키는 P-384·RSA-3072로"…양자내성 인증서 2027년 2월 목표 (12월 3일, 렛츠인크립트 블로그)**

   무료 웹 인증서 발급 기관 렛츠인크립트가 인증서 발급 프로그램(ACME 클라이언트)이 ECDSA 인증서를 요청할 때 기본값을 384비트(P-384)로, RSA는 3072비트로 하라고 권고했어요. 양자내성 서명 ML-DSA를 쓰는 머클 트리 인증서(MTC)는 "최근 정보에 비춰" 개발을 서두른다며 2027년 2월 초 정식 제공을 목표로 잡았고, 모든 발급 프로그램이 MTC를 지원하라고 했어요. 이유로는 같은 주 NSA 권고 등 여러 암호 알고리즘에 대한 경고를 들었어요 (카드: 2026-12-06-1200-letsencrypt-p384-mtc).

   ▶ 같은 주 — 28번 크롬의 P-256 인증기관 퇴출 날짜, 34번 OpenSSH의 P-384 기본값과 나란히, 인증서를 실제로 찍어 내는 쪽도 256비트 곡선에서 한 칸 물러났어요. 다만 렛츠인크립트 글은 P-256의 약점을 직접 말하지 않았고, MTC 일정은 브라우저·루트 프로그램과의 협의에 달렸다고 했어요. 보안 블로그 int08h는 4일 이 흐름을 모아 "P-256이 기대해 온 128비트보다 상당히 낮은 보안을 줄 것이라는 게 중론"이라면서도 이를 설명하는 공개 논문은 없다고 짚었고, 공격자가 공개키 외에 무엇을 더 가져야 하는지가 피해 범위를 가를 핵심 질문이라고 봤어요.

## 12월 7일 06시

36. **악시오스 "오픈AI·앤트로픽·구글, NSA에 '연산만 붓으면 깰 수 있다' 보고" (12월 6일, 악시오스·연합뉴스·뉴스1)**

   악시오스 공동 창업자 짐 밴더하이(Jim VandeHei)가 익명 소식통을 인용해, 세 연구소가 인터넷 암호의 바탕 수학에서 예상보다 훨씬 빠르게 진전하고 있다고 NSA와 AI 표준·혁신센터(CAISI)에 알렸다고 보도했어요. 아직 암호를 깨지는 못했지만 컴퓨팅 자원을 충분히 쏟으면 깰 수 있는 수준이라고 했다는 것. NSA는 중국이 이 성과를 훔쳐 갈 것을 걱정해 연구를 잠시 멈춰 달라고 요청했고, 출시 전 최상위 모델을 레드팀 방식으로 시험해 출시를 늦추거나 거부·철회하도록 비공개로 영향력을 행사해 왔다고 전했어요. 악시오스는 32번 공동 성명을 국가정보국장이 곧바로 X에 공유한 것도 경고하되 공포는 막으려는 조율된 움직임으로 봤어요 (카드: 2026-12-07-0600-axios-labs-nsa-could-crack).

   ▶ 사흘 뒤 — 24번 뉴욕타임스의 '연구 중단 요청' 보도에 구글이 더해졌고, 32번 성명의 "당장의 위협은 아니다"보다 한 걸음 나간 연구소 내부 평가가 처음 보도됐어요. 다만 세 회사와 NSA는 확인하지 않았고, '충분한 연산'의 규모와 대상 알고리즘은 여전히 나오지 않았어요. 원문(악시오스)은 접속이 막혀 확인하지 못했고 테크밈 헤드라인과 한국 언론 보도 기준이에요. 같은 날 뉴욕타임스엔 제이넵 투페키(Zeynep Tufekci)가 이번 소동이 오히려 AI 연구소에 이익이 된다며 표준·책임·투명성을 요구하는 칼럼을 썼어요(테크밈 헤드라인 기준).

37. **미니사인 2.0, 새 키를 SLH-DSA로 (12월 5일, GitHub 릴리스)**

   널리 쓰이는 파일 서명 도구 미니사인(Minisign)이 새 키를 Ed25519 대신 해시 기반 양자내성 서명 SLH-DSA(NIST FIPS 205)로 만들게 바꿨어요. 개발자 프랑크 드니(Frank Denis)는 이 방식이 "크고 나쁜 양자컴퓨터와 크고 나쁜 AI 모델"에도 안전할 것으로 예상된다고 적었어요. 옛 Ed25519 키와 서명은 계속 쓸 수 있어요 (카드: 2026-12-07-0600-minisign2-slh-dsa).

   ▶ 같은 주 — 34번 OpenSSH, 35번 렛츠인크립트에 이어 배포 파일 서명 도구도 256비트 곡선에서 물러났어요. 앞의 둘은 P-384로 한 칸 옮겼지만, 미니사인은 수학 문제가 아니라 해시 함수에만 기대는 방식으로 건너뛰었다는 점이 달라요. 릴리스 노트는 Ed25519가 약해졌다고 말하지는 않았어요.

## 12월 7일 09시

38. **로이터 "NSA, AI 암호 연구에 보안 인가·'먼저 보기' 규제 검토" (12월 6일, 로이터·CNBC)**

   로이터가 익명 소식통 두 명을 인용해, NSA가 AI 업계 사람이 민감한 암호 작업을 하려면 정부 보안 인가를 받게 하고, 일반 상업 이용자가 AI로 암호 약점을 찾기 어렵게 막고, AI로 찾은 중요한 해독 성과를 NSA가 먼저 보게 하는 방안을 검토 중이라고 보도했어요. 구글은 11월에 사실상 연구를 멈췄고 앤트로픽은 10월부터 대기 상태였으며, 한 소식통은 이 중단으로 앤트로픽이 거의 두 달을 잃었다고 했어요. 정식 규정이 될지, 누가 집행할지는 확인되지 않았어요. 보안 전문가 크리스토퍼 소고이언(Christopher Soghoian)은 "수학을 독점할 방법은 없다"며 해외 연구소가 대신 연구할 거라고 반박했어요 (카드: 2026-12-07-0900-nsa-crypto-clearance-rules).

   ▶ 같은 날 — 36번 악시오스 보도가 '연구소들이 무엇을 보고했나'였다면, 로이터 보도는 '앞으로 누가 이 연구를 할 수 있나'로 넘어갔어요. 24번 뉴욕타임스의 '중단 요청'이 규칙으로 굳어질 수 있다는 첫 보도이고, 로이터는 실현되면 1990년대 암호 통제 시도 이후 가장 강한 규제가 될 거라고 짚었어요. 32번 공동 성명에서 오픈AI·앤트로픽이 "정당한 연구를 늦춰도 적국의 비슷한 발견은 못 막는다"고 했던 것과는 방향이 엇갈려요. NSA와 세 회사는 답하지 않았고, 원문(로이터)은 접속이 막혀 로이터 기사를 옮긴 CNBC 보도 기준이에요.

## 12월 7일 15시

39. **비트코인 4만 1천 달러 붕괴 뒤 반등…세일러 "지금은 안전, 위조 증거 나오면 전환" (12월 6일, WSJ·디지털투데이·더블록)**

   WSJ는 주말 비트코인이 1월 가격의 절반도 안 되는 4만 1천 달러 아래로 떨어져 3년 가까이 만의 최저가를 찍었다가, 32번 공동 성명의 "당장의 위협은 아니다" 뒤 4만 6천 달러 근처로 조금 반등했다고 전했어요. 이더리움 재단의 저스틴 드레이크는 "크리스마스는 취소됐다"는 농담이 돈다고 했고, 공개키가 이미 드러난 옛 지갑(사토시 나카모토 코인 포함)을 동결하자는 2월 제안을 두고 다툼이 다시 붙었다고 했어요. 같은 날 최대 비트코인 보유 상장사 스트래티지의 마이클 세일러는 X 장문에서 지금 서명은 뚫리지 않았다며, 양자내성 서명을 고를 수 있게 준비하고 기존 서명 위조 증거가 나오면 그때 전환하자는 3단계를 내놨어요. 디지털투데이는 그가 특정 포크나 코인 동결은 지지하지 않는다고 했다고, 더블록은 "실제 위협이 나타나면 잃어버린 코인은 유통에서 빠져 있어야 한다"고 했다고 전해 강조점이 갈려요 (카드: 2026-12-07-1500-saylor-quantum-three-stages).

   ▶ 사흘 뒤 — 29번 비트코인 코어 개발자들의 1월 말 BIP 일정 위에, 가장 큰 보유자가 '언제 넘어갈지'의 기준(위조 증거)을 처음 제시했어요. 다만 세일러 원문과 더블록 기사는 막혀 디지털투데이 보도와 테크밈 헤드라인 기준이고, 어느 암호가 약해졌는지는 여전히 공개되지 않았어요.

## 12월 8일 06시

40. **미니맥스 "M4 암호 분석 기능 제한, 가중치 공개도 연기" (12월 7일, SCMP)**

   중국 미니맥스의 새 AI 안전 책임자이자 유명 화이트해커인 리관청('Atum')이 SCMP에, 모델이 사이버 공간의 취약점 찾기를 크게 앞당길 수 있게 됐다며 최신 모델 M4의 고급 암호 분석 기능을 자격을 갖춘 연구자와 기관에만 열고 오픈소스 공개도 미뤘다고 밝혔어요. 미니맥스는 11월 20일 내부 연구 모델로 과거 NIST 공모 후보(SHA-3 후보 Waterfall-256·Blender-256, 양자내성 후보 LOCKER·ROLLO-I 등)를 실제로 깨뜨렸다는 보고서와 검증 코드를 공개했고, 실제 쓰이는 표준 암호엔 영향이 없다고 했어요. 7일 홍콩 증시에서 미니맥스 주가는 11.8% 올랐어요 (카드: 2026-12-08-0600-minimax-restricts-cryptanalysis).

   ▶ 38번 로이터 보도(NSA의 인가·'먼저 보기' 검토)에서 소고이언이 "해외 연구소가 대신 연구할 것"이라 했던 바로 그 해외 연구소 중 한 곳이 스스로 문을 좁혔어요. 다만 정부 요청이 있었는지, 가중치를 언제 공개할지는 확인되지 않았고, SCMP 기사 전문은 일부만 열려 앞부분 기준이에요.

## 12월 8일 09시

41. **템포 CEO "타원곡선에 새 고전적 공격, 곡선 하나 문제 아냐"라고 주장 (12월 7일, 즈비 모쇼위츠 글)**

   결제 블록체인 템포의 맷 황 CEO가 브리핑받은 내용이라며, 32번 공동 성명이 말한 약점은 타원곡선 암호에 대한 양자 아닌 고전적 공격이고 특정 곡선 하나에 그치지 않는다고 주장했어요. 당장 위험은 없지만 공격이 개선되면 커지고, 실용화돼도 주소마다 비용이 커 가치 큰 지갑부터 위험하다고 했어요. 템포는 2027년 1분기까지 양자내성 암호로 옮기고, 비트코인도 서둘러야 한다고 했어요 (카드: 2026-12-08-0900-tempo-ceo-elliptic-curve-claim).

   ▶ 같은 날 — 32번 성명과 36번 악시오스 보도가 끝내 밝히지 않은 '어떤 암호인가'에 대한 첫 구체적 주장이에요. 즈비는 같은 글에서 세 연구소의 암호 연구 중단이 몇 달에서 1~2년을 벌 뿐이고, 그동안 무엇이 깨졌는지 모르는 위험이 생긴다고 봤어요. 다만 맷 황의 주장은 공식 확인이 없고, X 원문이 아니라 즈비가 옮긴 글 기준이에요.

## 12월 8일 12시

42. **NYT "앤트로픽 10월 타원곡선 약점 발견, OpenAI 11월 재현" (12월 7일, 뉴욕타임스)**

   뉴욕타임스가 사정을 아는 사람들을 인용해, 32번 공동 성명이 말한 약점은 타원곡선 암호(ECC)에 있고 앤트로픽이 10월에 먼저 찾았으며 OpenAI가 11월에 거의 같은 결과를 재현했다고 보도했어요. 양자컴퓨터 없이 가능한 약점이라고 해요. 두 회사는 논평 요청에 공동 성명을 다시 가리켰어요. NYT는 중국 같은 국가가 막대한 연산으로 같은 약점을 찾아 ECC로 보호된 데이터를 노릴 수 있다는 우려를 전했고, 기즈모도는 이를 '수확 후 해독' 공격 걱정과 이었어요 (카드: 2026-12-08-1200-nyt-anthropic-ecc-october).

   ▶ 같은 날 — 41번 맷 황의 '타원곡선' 주장과 20·31번 발소르다·글레이저의 P-256 추정이 매체 취재로 처음 같은 방향의 뒷받침을 얻었어요. 38번 로이터가 전한 앤트로픽의 10월 연구 중단 시점과도 맞물려요. 다만 NYT 원문은 확인하지 못했고 테크밈 헤드라인과 기즈모도 보도 기준이며, 어떤 곡선이 얼마나 약해졌는지는 여전히 공개되지 않았어요.

## 12월 8일 15시

43. **바이낸스, 비트코인 34만 개(150억 달러) 새 주소로 이동 (12월 6일, CNBC)**

   바이낸스가 비트코인 약 34만 525개를 공개키가 한 번도 드러나지 않은 새 세그윗 주소 8개로 옮겼고, 양자내성 보안 연구·전환에 최소 1,000만 달러를 내겠다고 했어요. 갤럭시 리서치 집계로 공개키가 노출된 비트코인은 일주일 새 3.7% 줄어 700만 개 밑이 됐어요. 스탠다드차타드의 켄드릭은 노출된 약 650만 개 중 약 200만 개(사토시 몫 약 110만 개 포함)는 옮길 주체가 없는 개인 지갑에 있다며 연말 목표가를 10만 달러에서 6만 달러로 낮췄어요. 7년 넘게 잠자던 4만 3,079개와 2009~2010년 채굴분 1만 5,400개도 움직였어요 (카드: 2026-12-08-1500-binance-15b-bitcoin-new-addresses).

   ▶ 같은 날 — 42번 NYT 보도로 약점이 타원곡선 쪽이라는 정황이 굳어지자, 비트코인에서 가장 큰 보관자가 체인 차원의 BIP(29번)를 기다리지 않고 자기 지갑부터 옮겼어요. 다만 새 주소도 송금 때 약 10분간 공개키가 드러나 부분 보호라는 지적(구글·DBS)과, 공포가 과장됐다는 반론(마이클 터핀)이 함께 나왔어요.

44. **나토 뤼터 "AI 암호 해독 위협 극도로 심각" (12월 7일, FT·한겨레)**

   마르크 뤼터 나토 사무총장이 기자들에게 NSA 경고 이전부터 이 문제를 "극도로 심각하게" 받아들였다며, 양자컴퓨터가 완성돼야 암호가 깨진다고들 생각했지만 NSA는 그보다 훨씬 일찍 일어날 위험을 말하고 있다고 했어요. 32개 회원국 군 지휘·정보 공유가 암호 통신에 기대고 있어요. 같은 날 WSJ에 따르면 블랙록·피델리티·코인베이스 등이 참여한 비트코인 보안 컨소시엄이 29번 개발자들의 1월 말 BIP 계획을 지지하며 자금·검토·시험을 돕겠다고 했어요(한겨레 인용).

   ▶ 같은 날 — 22번 독일 BSI 같은 각국 보안 기관의 반응이 동맹 군사 조직의 수장 발언으로까지 올라갔어요. 다만 FT 원문은 확인하지 못했고 한겨레 보도 기준이에요.

45. **블룸버그 "미 관리들, 두 연구소에 암호 관련 수학 발견을 정부 거쳐 다루라 촉구" (12월 8일, 블룸버그)**

   블룸버그가 소식통을 인용해, 미국 관리들이 OpenAI와 앤트로픽에 암호에 영향을 줄 수 있는 AI발 수학 발견을 미국 정부를 거쳐 처리하라고 촉구했다고 보도했어요. 같은 기사는 정보기관부터 은행까지 AI·양자컴퓨팅·사이버 사건 앞에서 암호 보강을 서두르고 있다고 전했어요.

   ▶ 이틀 뒤 — 38번 로이터가 전한 NSA의 '먼저 보기' 규제 검토와 같은 방향의 보도예요. 다만 원문(블룸버그, 유료)은 확인하지 못했고 테크밈 헤드라인 기준이라, 촉구가 언제 어떤 형식으로 이뤄졌는지는 알 수 없어요. 두 회사와 정부는 확인하지 않았어요.

## 12월 9일 06시

46. **앤트로픽, 클로드로 '암호 깨는 법' 연구 금지 (12월 8일, 앤트로픽·로이터)**

   앤트로픽이 이용 정책을 고쳐, 클로드로 널리 쓰이는 암호를 깨는 새롭거나 개선된 방법을 개발하거나 그 안전이 기대는 수학 문제를 푸는 것을 금지했어요. 오늘의 표준 알고리즘과 양자내성 후속 표준, 안전한 통신 프로토콜 설계를 겨냥한 공격 연구가 대상이고, 오퍼스 5.5·페이블 5.2·미토스 5.2에 새 차단 장치가 걸렸어요. 검증된 보안 전문가 프로그램 고객도 예외가 아니에요. 앤트로픽은 오퍼스 세션의 0.006% 미만이 영향을 받는다고 추산했고, 정수론·계산복잡도 이론처럼 겹치는 수학 연구가 잘못 막힐 수 있다고 인정했어요. 공동 창업자 샘 매캔들리시는 AI의 수학·암호 능력이 빠르게 늘어 안전장치도 속도를 맞춰야 한다고 했어요 (카드: 2026-12-09-0600-anthropic-cryptanalysis-usage-policy).

   ▶ 이틀 뒤 — 38번 로이터가 전한 NSA 규칙안의 세 갈래(고객 연구 제한·보안 인가·'먼저 보기') 가운데 첫째를 회사가 스스로 먼저 시행한 셈이에요. 같은 날 NSA는 성명에서 "기술 발전을 늦추는 게 아니다"라며 연구소를 노리는 외국 세력을 막는 협력이라고 했고, FT 보도로는 두 연구소에 암호 연구 중단을 요청한 적이 없다고 부인했어요. 36·38번 보도와 엇갈리는 대목이에요. 45번 블룸버그 기사는 OpenAI가 암호 연구를 다 멈춘 건 아니고 전담 연구팀으로만 좁혔다고 전했어요. 마이크로소프트 브래드 스미스 사장은 같은 날 블로그에서 암호를 깨도록 설계된 AI 앱을 민간이 배포하는 데 분명한 한계가 있어야 한다고 했어요(로이터 인용). 다만 FT·블룸버그 원문은 확인하지 못했고 테크밈 헤드라인과 인용 트윗 기준이에요.

## 12월 9일 21시

47. **암호학자 폴 그럽스 "AI 안전 명분으로 NSA가 암호 전쟁 이길 수도" (12월 8일, 그럽스 에세이)**

   암호학자 폴 그럽스(Paul Grubbs)가 미시간대 개인 페이지에 올린 에세이에서, 46번 앤트로픽 이용 정책과 38번 NSA 규칙안, 브래드 스미스의 '위험한 AI 능력은 정부에만' 제안을 한데 묶어 비판했어요. 안전 우려는 정당하지만, 암호를 만드는 일과 깨는 일은 떼어 낼 수 없어 공격 연구만 막는 규칙도 프로토콜 설계 같은 일반 연구를 막고, 모델은 정당한 연구와 공격을 가려내지 못한다는 거예요. 대기업은 예외를 얻고 스타트업·독립 연구자·학생은 밀려나 미국 공개 암호학이 쇠퇴할 수 있다며 "NSA가 AI 안전이라는 이름으로 총 한 발 안 쏘고 다음 암호 전쟁에서 이길 수 있다"고 썼어요. 학계·산업 암호학자와 함께 만드는 좁은 안전장치, 시민권·보안 인가 없이도 쓸 수 있는 독립 연구자 접근 프로그램을 제안했어요 (카드: 2026-12-09-2100-grubbs-crypto-war-essay).

   ▶ 하루 뒤 — 지금까지 이 사건의 반응은 '암호가 얼마나 약해졌나'(20·31번)와 '비트코인을 어떻게 옮기나'(29·43번)에 쏠려 있었는데, 46번 정책 이후 처음으로 연구자 쪽에서 '제한 자체의 비용'을 정면으로 따진 글이 나왔어요. 그럽스는 NSA에 이런 제한을 걸 법적 권한이 있는지도 불분명하다고 했어요.

## 12월 10일 12시

48. **NYT "앤트로픽, 타원곡선 해독 비용 수억~수십억 달러로 추산" (12월 9일, 뉴욕타임스)**

   뉴욕타임스가 회의를 아는 다섯 명을 인용해, 12월 2일 앤트로픽 본사에서 빅테크·정부 기관 수십 명을 상대로 열린 비공개 브리핑 내용을 전했어요. 앤트로픽 연구자들은 찾아낸 약점으로 타원곡선 암호를 깨는 데 수억~수십억 달러가 들 것으로 추산하면서도 가능성은 인정했고, 같은 자리의 OpenAI 연구자들도 비슷한 약점을 찾았다고 했어요. 두 연구소는 자원이 많은 외국 세력, 특히 중국이 바로 뒤에 있을 것이라며 구글·아마존 등에 암호 교체를 촉구했어요. 발견은 10월 앤트로픽의 미출시 모델이 큰 유도 없이 공격법을 고안하면서 시작됐고, 연구자들은 곧바로 작업을 멈췄다고 해요. 브리핑 도중 정부 쪽이 업계 공동 성명을 권해 그날 오후 아마존·애플·구글·오라클 등 9개 회사 이름의 공동 성명(19번)이 나왔다는 경위도 처음 전해졌어요. 최근엔 NSA 등이 재무부·에너지부와 함께 은행·핵심 기반시설 기업에 기밀 브리핑을 하고 있다고 해요. 론 와이든 상원의원은 공조는 환영하지만 NSA의 연구 통제엔 반대한다며 "스스로 눈을 가리는 것"으론 중국을 막지 못한다고 했어요 (카드: 2026-12-10-1200-nyt-anthropic-ecc-briefing).

   ▶ 이틀 뒤 — 42번 NYT 보도가 '어떤 암호인가'에 답했다면, 이번엔 '얼마나 위험한가'에 처음 숫자가 붙었어요. NYT는 중국 정보기관 같은 적대 세력이라면 충분한 시간과 연산으로 풀 수 있다고 전해, 46·47번에서 갈린 '연구 제한이냐 공개냐' 논쟁의 전제가 구체화된 셈이에요. 11월 30일 격자 논문(14번)이 오히려 공포를 키운다는 비판을 받는 동안, 앤트로픽은 더 큰 타원곡선 발견을 공개하지 않기로 한 상태였다고 NYT는 전했어요. 다만 추산의 근거와 어떤 곡선인지는 여전히 공개되지 않았어요.

## 12월 11일 09시

49. **악시오스 "안보 당국, 연구소 사무실 보안 허술하다고 우려" (12월 10일, 악시오스 보도·기즈모도 요약)**

   악시오스가 익명 안보 당국자들을 인용해, OpenAI·앤트로픽 같은 연구소가 위험할 수 있는 미출시 모델을 출입 통제가 느슨한 일반 사무실에서 만들고 있다는 우려를 전했어요. 기즈모도 요약에 따르면 일부 직원은 집에서 미출시 모델에 접근할 수 있고, 내부 시험이 시작되면 많은 직원에게 모델을 넓게 연다고 해요. 원자력·방산 업계처럼 정부가 출입·인원 보안을 정하는 규칙이 AI 연구소엔 없다는 대비도 나왔고, NSA 보안 시설 안에서 학습하게 하거나 연구소 면허제를 두는 방안이 검토 대상으로 거론됐어요 (카드: 2026-12-11-0900-axios-labs-office-security).

   ▶ 같은 날 — 38번 로이터 보도의 보안 인가 요구가 '연구자'를 겨냥했다면, 이번엔 모델이 만들어지는 '공간'으로 관심이 넓어졌어요. 같은 날 상원 인준 청문회에서 커스틴 데이비스 국가사이버국장 후보는 AI가 암호 약점을 찾는다는 우려 속에 연구소가 강한 네트워크 방어에 책임을 져야 한다고 했어요(카드: 2026-12-11-0900-davies-rogue-ai-reporting). 다만 악시오스 원문은 접속이 막혀 확인하지 못했고, 연구소들의 반응은 보도되지 않았어요.

## 12월 12일 09시

50. **암호학자 약 141명 "연구자에게 최신 모델 접근을 열어 달라" (12월 11일, 공개 성명·사이언티픽 아메리칸)**

   암호학자들이 앤트로픽과 OpenAI에 공개 성명을 내고, 최신 모델로 암호 약점을 찾는 연구를 막은 조치를 풀어 달라고 요구했어요(카드: 2026-12-12-0900-cryptographers-letter-labs). 요구는 두 가지예요. 오남용만 좁게 막는 장치를 둔 채 암호학계에 최신 모델 접근을 주고, 약점을 찾아 고치는 데 필요한 접근을 연구자들과 함께 정하라는 것. 성명은 "약점을 찾는 일은 안전한 암호를 설계하는 데도, 그 암호에 기대는 시스템을 지키는 데도 꼭 필요하다"며, 방어자를 막으면 다른 모델을 쓰는 공격자만 유리해진다고 했어요. 서명자는 교수·연구원 104명, 업계 28명, 학생·박사후연구원 9명이고, 마틴 헬만·댄 보네·신시아 드워크·브루스 슈나이어·매슈 그린 등이 개인 자격으로 이름을 올렸어요.

   ▶ 같은 날 — 47번 그럽스 에세이가 연구자 한 명의 비판이었다면, 이번엔 공개키 암호를 만든 튜링상 수상자를 포함한 학계 다수가 한목소리를 냈어요. 슈나이어는 사이언티픽 아메리칸에 "앤트로픽이 막으면 중국이 자기 모델로 암호 연구를 멈추겠느냐"고 반문하며, 이런 문제를 풀어야 더 안전한 암호를 설계할 수 있다고 했어요. 두 회사는 매체의 논평 요청에 바로 답하지 않았어요.

## 12월 17일 06시

51. **칭화대 카이이 장 "GPT-6.3 아스트라로 타원곡선 이산로그 L[1/2] 알고리즘" (12월 16일, 장의 해설·에런슨 블로그)**

   칭화대 박사후연구원 카이이 장(Kaiyi Zhang)이 12월 11일 출시된 GPT-6.3 아스트라를 15일 계정이 정지될 때까지 쓰며 얻은 결과를 해설과 논문으로 공개했어요(카드: 2026-12-17-0600-kaiyi-zhang-gpt-ecdlp). 핵심은 타원곡선 이산로그를 L[1/2] 시간에 푸는 알고리즘이에요. 지금까지 공개된 최선은 약 √q번 계산이 드는 폴라드 로였는데, 스콧 에런슨은 이 결과로 타원곡선 문제의 난이도가 점근적으로는 소인수분해·일반 이산로그와 비슷해 보이게 됐다고 설명했어요. 장은 "매끄러움을 쓰지 않는 방법"을 요청한 게 사람으로서의 기여였다고 적었고, 표수 2 유한체 이산로그의 다항 시간 알고리즘도 함께 냈어요. 다만 256비트 곡선에선 약 2¹⁵¹번 연산이 들어 폴라드 로(약 2¹²⁸번)보다 아직 느리다고 본인이 밝혔어요.

   ▶ 엿새 뒤 — 50번 성명에서 암호학자들이 '연구자에게 모델을 열어 달라'고 요구한 지 엿새 만에, 막히기 전 모델로 연구한 학자가 결과를 직접 공개했어요. 이 사건에서 처음으로 타원곡선 공격의 구체적 알고리즘이 공개된 셈이에요. 장은 OpenAI·앤트로픽이 더 효율적인 공격을 찾고도 공개하지 않았을 것으로 의심한다며 긴 키(RSA-3072·P-384)와 양자내성 암호로 옮기라고 권했고, 에런슨은 비트코인이 서명 방식 이전을 훨씬 서둘러야 한다고 봤어요. 다만 동료 검토 전의 AI 생성 논문이고, 연구소들이 쥐고 있다는 결과와 같은 것인지는 확인되지 않았어요.

## 12월 23일 12시

52. **앤트로픽, 암호 메모 100여 편 공개…비트코인·지캐시 급등 (12월 22일, GitHub·코인데스크)**
   앤트로픽이 GitHub 저장소 '크립토 노트'에 번호 붙은 암호학 메모를 100편 넘게 올렸어요. 양자내성 표준(ML-KEM·ML-DSA) 빠른 구현, 나눠 서명하기 같은 실용 주제와 공개키 암호의 수학적 기반을 따지는 이론 메모가 섞여 있어요. 코인데스크에 따르면 클로드는 개발자 앙투안 푸앵소 등 10명이 낸 새 비트코인 거래 출력 제안을 검토해 개선점을 냈고, 지캐시 암호를 "아마 지금까지 배포된 것 중 가장 정교한 암호"라고 평가했어요(카드: 2026-12-23-1200-anthropic-crypto-notes-bitcoin).
   ▶ 공개 뒤 두 시간 새 비트코인은 약 5% 올라 4만 8,000달러를 찍었고 지캐시 토큰은 20% 넘게 올랐어요. 11월 말 '암호 돌파' 소문이 양자 대비 불안을 키웠다면, 이번엔 업그레이드 설계를 긍정적으로 본 메모가 불안을 누그러뜨린 셈이라는 해석이 시장 보도에 실렸어요. 앤트로픽은 메모를 보증 없는 "다듬지 않은 작업 아이디어"라고 밝혔고, 독립 검토는 아직이에요.

## 12월 24일 06시

53. **악시오스 "보안 수장들, 6개월 안 암호 교체 가능성에 대비" (12월 23일, 악시오스 보도·Techmeme 헤드라인)**

   악시오스가 소식통을 인용해, 주요 기업 보안 책임자들이 AI 발전 때문에 지금 쓰는 암호에서 6개월이 안 되는 기간 안에 옮겨야 할 수도 있다는 가능성에 조용히 대비하고 있다고 보도했어요(카드: 2026-12-24-0600-axios-encryption-six-months).

   ▶ 하루 뒤 — 지금까지 이 사건에서 나온 시간표는 19번 공동 성명과 NSA의 "즉시 교체" 권고처럼 방향만 있는 말이었고, 48번 NYT 보도는 해독 비용(수억~수십억 달러)에 숫자를 붙였어요. 이번엔 기업 현장이 구체적 기한을 상정하고 움직인다는 보도라는 점이 달라요. 52번 메모 공개 뒤 누그러졌던 시장 분위기와는 반대 방향의 신호예요. 다만 악시오스 원문은 접속이 막혀 누가 어떤 근거로 6개월을 보는지는 확인하지 못했고, Techmeme 헤드라인 기준이에요.

## 12월 28일 03시

54. **구글 딥마인드, 제미나이 카본·네온에 '암호 깨기' 차단 장치 (12월 27일, 구글 딥마인드 블로그)**

   구글 딥마인드가 최신 제미나이 모델(카본·네온)에 널리 쓰이는 암호를 깨거나, 암호가 기대는 어려움 가정을 약하게 하거나, 암호에 영향을 줄 만큼 계산 복잡도 등급 사이의 틈을 좁히는 데 쓰지 못하게 하는 차단 장치를 깔기 시작했다고 밝혔어요. 생성형 AI 금지 사용 정책에도 이 금지를 더 분명히 적겠다고 했어요. 양자내성 암호로 코드를 옮기는 일, 보안 검토 같은 방어 작업, 교과서 수준의 암호 공부와 증명 생성·검토는 계속 돕는다고 했고, 쓰임이 양쪽으로 갈리는 분야라 불필요한 거절이 가끔 생길 수 있다고 인정했어요. 방어자들과의 논의, 미국 정부와의 협의를 거친 조치라고 해요(카드: 2026-12-28-0300-gemini-cryptanalysis-safeguards).

   ▶ 19일 뒤 — 46번 앤트로픽의 이용 정책 변경에 이어 구글이 같은 방향으로 움직이면서, 36번 악시오스가 NSA에 보고했다고 전한 세 연구소(OpenAI·앤트로픽·구글) 가운데 두 곳이 공개 정책으로 암호 해독 이용을 막았어요. 앤트로픽이 영향받는 세션 비율(0.006% 미만)을 내놓은 것과 달리 구글은 "아주 구체적인 일부 요청"에만 걸린다고만 했고 수치는 밝히지 않았어요. 50번 성명에서 암호학자들이 연구 접근을 열어 달라고 요구한 뒤에도 연구소들의 문은 더 좁아지는 쪽이에요. 다만 구글이 이번 조치를 부른 구체적 발견이 무엇인지는 밝히지 않았어요.

## 12월 31일 09시

55. **NSA, 약한 암호 처음 지목…P-256·Ed25519 포함 (12월 30일, 로이터·NIST·TNW)**

   NSA가 12월 2일 첫 경고 뒤 4주 만에 AI의 도움을 받은 해독 발견에 약하다고 보는 알고리즘을 이름으로 밝혔어요. TNW가 정리한 5개 기관 공동 성명에선 DSA·낡은 디피-헬먼·페어링 기반 암호를 먼저, P-256·Ed25519를 그다음으로 바꾸라고 했고, P-384·P-521과 RSA는 목록에 없었어요. 같은 날 NIST는 384비트 미만 곡선을 지금부터 비권장으로 돌리고 2027년 12월 31일 뒤로는 기존 데이터 검증 말고는 쓰지 못하게 했어요. 익명의 고위 당국자는 로이터에 위협 수위를 올린 게 아니라 보충 정보라며 "즉각적이고 광범위하지는 않다"는 말을 되풀이했지만, 적국이 실제로 깬 흔적이 있는지는 답하지 않았어요(카드: 2026-12-31-0900-nsa-names-p256-ed25519).

   ▶ 28일 뒤 — 18번 NSA 첫 권고와 19번 공동 성명은 "P-384·P-521이 아닌 곡선"처럼 돌려 말했고, 20번 발소르다(Valsorda)는 그 문구에서 P-256·Curve25519가 깨졌거나 크게 약해졌을 거라고 읽었어요. 이번엔 정부가 그 이름을 직접 적으면서 그 해석에 가까운 목록이 나왔고, 48번 NYT 보도의 해독 비용(수억~수십억 달러)과 달리 첫째 묶음은 "상대적으로 자원이 적게 드는 공격"이라는 당국자 말(넥스트거브 보도, TNW 인용)도 나왔어요. 53번 악시오스가 전한 '6개월 안 교체 대비'에 이어, 이번엔 NIST가 2027년 말이라는 첫 공식 기한을 붙였어요. 다만 NSA 성명 원문은 접속이 막혀 로이터·TNW 보도 기준이에요.

## 12월 31일 12시

56. **이더리움 재단 연구자 "AI로 P-521 공격, 폴라드 로보다 빠르다" 주장 (12월 30일, 언체인드·넥스트거브)**

   이더리움 재단의 안토니오 산소(Antonio Sanso)가 미공개 AI 모델로 실험하려고 꾸린 '프로젝트 맨해트AI인'이 P-521을 표준 공격인 폴라드 로(Pollard's rho)보다 적은 계산으로 공격하는 방법을 찾았다고 X에서 주장했어요. P-384에선 차이가 훨씬 작고, P-256도 "조금 더 하면" 비슷할 수 있다고 봤어요. 방법은 메모의 해시값만 공개했고, 방법을 숨긴 채 검증할 수 있게 하려던 Lean 4 영지식 증명은 아직 못 만들었다고 인정했어요(카드: 2026-12-31-1200-ef-sanso-p521-attack-claim).

   ▶ 같은 날 — 55번 정부 목록은 P-384·P-521을 뺐고, 넥스트거브에 따르면 당국자는 두 곡선을 여전히 믿는다고 했어요. 산소의 주장이 맞다면 정부가 안전하다고 본 곡선에서도 이론상 여유가 줄어든다는 뜻이라 두 발표가 엇갈려요. 암호학자 나딤 코베이시는 산소의 결과가 정부 경고를 부른 것과 "아마 같은" 돌파라고 봤지만 추측이에요. 매슈 그린은 정부 발표에서 정말 새로운 건 DSA·페어링 기반 암호를 콕 집은 순서라고 짚었고, 차기 상원 정보위원장 마크 워너는 NSA의 경보가 옳다는 성명을 냈어요(WSJ 더스틴 볼츠 전언). 다만 산소는 비용 수치를 밝히지 않았고, 이론상 공격 비용이 줄어든 것이 실제 해독을 뜻하지는 않아요.

## 1월 1일 06시

57. **저스틴 드레이크 "BN254 깨졌다고 보라…프라이버시 풀에서 빠져라" (12월 31일, X·크립토타임스)**

   이더리움 재단 연구자 저스틴 드레이크(Justin Drake)가 재단이 아닌 개인 의견이라며, 토네이도 캐시·레일건·프라이버시 풀스가 기대는 타원곡선 BN254가 이미 깨졌다고 가정하고 안전하게 할 수 있는 대로 빨리 돈을 빼라고 촉구했어요. 이산로그 하나만 풀려도 신뢰 설정이 무너져 가짜 증명을 무한히 만들 수 있고, 세 곳에 남은 약 5억 달러가 며칠~몇 주 안에 털릴 수 있다는 것. 근거 일부로 AI의 도움을 받은 해독 연구의 진전을 들었지만, 증거는 "날 믿어 달라(trust me bro)"뿐이고 Lean 4 증명도 PDF도 없다고 스스로 밝혔어요(카드: 2027-01-01-0600-drake-bn254-exit-privacy-pools).

   ▶ 25일 뒤 — 드레이크는 12월 6일 산소와 함께 쓴 재단 권고에서 BN254를 고전 공격자에게도 안전하지 않다고 보라며 몇 주에 걸쳐 빼라고 했고, 17일엔 '며칠 안'으로 당기면서도 공격은 아직 실용적이지 않다고 했어요(코인텔레그래프). 이번엔 깨졌다고 가정하라며 한 단계 더 나갔어요. BN254는 55번 NSA 목록에서 먼저 바꾸라고 한 '페어링 기반 암호'에 쓰이는 곡선이라, 매슈 그린이 짚은 암호화폐 쪽 노출이 실제 이용자에게 돈을 빼라는 권고로 이어진 셈이에요. 다만 56번 산소의 P-521 주장처럼 검증할 자료는 나오지 않았고, 산소도 드레이크가 "우려를 뒤섞고 있다"고 답했다고 전해져요. 실제 공격이나 자금 유출 보고는 아직 없어요.
