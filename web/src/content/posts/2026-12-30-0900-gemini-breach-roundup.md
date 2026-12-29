---
title: "제미나이 4 코드 도난, 성탄절 침입부터 FBI 수사까지"
date: 2026-12-30T09:00:00+09:00
category: safety
format: 정리
summary:
  - "12월 24~25일 해커가 직원 자격 증명 관련 취약점으로 구글의 제미나이 시험용 클라우드에 들어가 제미나이 4 하이드로젠과 카본의 코드를 복사해 갔어요. 알파벳은 29일 SEC에 '중대한' 사이버 보안 사고로 신고했어요."
  - "FT는 FBI가 수사 중이라고 보도했어요. 털린 카본은 10월 공개 때 사이버 공격 능력 때문에 일반 접근을 제한했던 구글의 가장 강력한 모델이에요."
  - "남은 쟁점은 학습 결과인 '가중치'까지 털렸느냐예요. 구글은 고객·학습 데이터와 미공개 모델 접근 흔적은 없다고 했지만 가중치에는 답하지 않았고, 헬렌 토너 등은 분명히 밝히라고 요구했어요."
sources:
  - name: AI타임스 — 구글, 해킹으로 제미나이 2종 코드 유출...'가중치' 탈취 여부 미공개
    url: https://www.aitimes.com/news/articleView.html?idxno=218989
    published: 2026-12-29T21:52:10+00:00
  - name: Decrypt — FBI Investigates Hack That Stole Code From Google's Most Powerful AI Model
    url: https://decrypt.co/385781/fbi-investigates-hack-stole-code-google-most-powerful-ai-model
  - name: Financial Times — Google AI code stolen in Christmas hack
    url: https://www.ft.com/content/85a8f4da-e83f-4b60-8903-e438df930d54
  - name: Reuters (Global Banking & Finance Review 전재) — Google says attacker stole code from two Gemini AI models
    url: https://www.globalbankingandfinance.com/google-attacker-stole-code-two-gemini-ai-models-testing/
  - name: Investing.com — Alphabet reports cyber intrusion affecting Gemini AI model code
    url: https://za.investing.com/news/stock-market-news/alphabet-reports-cyber-intrusion-affecting-gemini-ai-model-code-93CH-4645510
  - name: X (@hlntnr)
    url: https://x.com/hlntnr/status/2138042531569188966
  - name: X (@andrewcurran_)
    url: https://x.com/andrewcurran_/status/2137983950173913309
---

구글이 성탄절 연휴에 제미나이(Gemini) 모델 두 개의 코드를 도둑맞았다고 밝힌 지 하루 만에, 미국 연방수사국(FBI)이 수사에 나섰다는 보도가 나왔어요. 이 사이트가 12월 30일 00시 카드로 전한 구글 발표(카드: 2026-12-30-0000-google-gemini-code-stolen)와 그 뒤 나온 보도를 날짜 순으로 묶었어요. 핵심 질문은 하나예요. 코드만 나갔는지, 모델 자체인 가중치도 나갔는지.

1. **증류 시도 경고 (2월, 구글 위협 인텔리전스)**

   디크립트에 따르면 구글 위협 인텔리전스팀은 2월, 10만 개 넘는 질문으로 제미나이의 추론 능력을 영어 밖 언어에서 베끼려 한 공격을 기록했어요. '증류(distillation)'는 큰 모델의 답을 모아 작은 모델을 학습시키는 방법인데요. 모델을 직접 훔치지 않고 답만 긁어 가는 우회로라서, AI 회사들이 가장 흔하게 맞닥뜨리는 기술 유출 시도로 꼽혀요.

   ▶ 10개월 후 — 구글은 12월 29일 발표에서 자사와 다른 AI 회사를 겨냥한 접근·증류·탈취 시도를 여러 번 봤다고 다시 밝혔어요 (로이터).

2. **카본 공개, 일반 접근은 제한 (10월, 구글)**

   제미나이 4 카본(Carbon)은 오래 걸리는 깊은 추론과 복잡한 프로그래밍·과학 추론용 모델이에요. 디크립트에 따르면 구글은 이 모델의 사이버 보안(공격) 능력이 높아 안전 문제로 일반 공개를 제한했어요. 짝인 하이드로젠(Hydrogen)은 일상 코딩·에이전트 작업용 빠른 모델로 널리 쓰여요.

   ▶ 2개월 후 — 바로 이 두 모델의 코드가 털렸어요.

3. **성탄절 침입 (12월 24~25일)**

   알파벳이 증권거래위원회(SEC) 서류에 붙인 보도자료에 따르면, 공격자는 제미나이 모델 버전을 올려 둔 '독립된 클라우드 시험 환경'에 직원 자격 증명과 관련된 취약점으로 들어왔어요. 구글 보안팀이 접근을 막았을 땐 이미 두 모델의 코드가 복사된 뒤였어요. 구글은 모델 조작 흔적, 내부자 연루, 고객·이용자·학습 데이터 접근, 미공개 차세대 모델 접근 정황은 없다고 했어요.

   ▶ 2일 후 — 일요일인 27일 구글 딥마인드는 카본과 형제 모델 네온(Neon)이 널리 쓰이는 암호를 깨는 데 쓰이지 않게 막는 새 안전장치를 발표했어요. 구글은 이 발표를 침입과 연결 짓지 않았어요 (디크립트).

4. **'중대한' 사고로 SEC 신고 (12월 29일, 알파벳)**

   알파벳은 이번 일을 SEC의 '중대한(material) 사이버 보안 사고' 항목으로 신고했어요. 미국 상장사는 투자자가 중요하게 여길 만한 사이버 사고를 이 항목으로 알려야 하는데요. AI 소식을 전해 온 앤드루 커런(Andrew Curran)은 X에서 구글이 굳이 '중대한'이라 적은 건 투자자가 의미 있게 볼 사건이라는 뜻이라고 짚었어요. 피해 금액은 적지 않았고, 제품과 운영은 정상이라고 했어요.

   ▶ 같은 날 — 털린 코드로 모델을 다시 만들 수 있는지, 얼마나 복사됐는지는 밝히지 않았어요 (AI타임스).

5. **FBI 수사 보도와 가중치 논란 (12월 29일, FT)**

   파이낸셜타임스(FT)는 FBI가 이 사건을 수사하고 있다고 보도했어요. FBI는 "수사 여부를 확인하지도 부인하지도 않는다"고만 했고요. 디크립트가 옮긴 FT 보도에서 수사 사정을 아는 사람은 훔친 코드만으로 모델을 다시 만들기는 "어렵다"고 했어요. 코드는 모델을 돌리는 소프트웨어일 뿐이고, 학습으로 얻은 숫자인 가중치가 있어야 모델을 재현할 수 있기 때문이에요. 반대로 전직 영국 안보 고위 관리는 가중치까지 넘어갔다면 안전장치를 벗긴 모델을 구글 밖에서 돌릴 수 있다고 경고했어요. FBI 사이버 부서 부국장 출신 신시아 카이저(Cynthia Kaiser)는 중국이나 러시아가 가장 유력한 수혜자라고 보며 "수년과 수십억 달러를 들일 걸 왜 그냥 훔치지 않겠나"라고 했어요.

   ▶ 같은 날 — 전 오픈AI 이사 헬렌 토너(Helen Toner)는 X에서 가중치가 털리지 않았다면 구글이 즉시 분명히 밝혀야 한다며, 지금 발표대로라면 선두 AI 회사의 가중치가 털린 첫 사례처럼 들린다고 썼어요.

**12월 30일 09시 기준 현황**

공식 확인된 건 두 모델의 코드 복사, 직원 자격 증명 관련 취약점, FBI 수사 보도까지예요. 가중치 유출은 확인되지 않은 의혹이고, 구글은 공격자 신원도 밝히지 않았어요. 앞으로 볼 것은 구글이 가중치 문제에 답하는지, 그리고 수사에서 공격 주체가 드러나는지예요.
