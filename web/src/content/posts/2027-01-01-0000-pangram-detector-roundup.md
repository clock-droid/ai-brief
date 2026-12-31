---
title: "AI 글 탐지기 팽그램, 한 달 새 무슨 일이 있었나"
date: 2027-01-01T00:00:00+09:00
category: society
format: 정리
summary:
  - "AI 글 판별기 팽그램은 사람 글을 AI로 잘못 잡는 비율이 1만 건에 1건이라는 숫자로 '믿을 만한 탐지기'가 됐지만, 12월 내내 그 판정의 한계를 보여 주는 일이 이어졌어요."
  - "CEO가 직접 사람·AI가 섞인 글은 65%만 맞힌다고 경고했고, 받아쓴 글이 100% AI로, 2001년 문체를 흉내 낸 챗GPT 글은 100% 사람으로 나온 외부 시험도 나왔어요."
  - "12월 31일엔 단어 하나(Claude→Chrome)나 쉼표 하나로 판정이 정반대로 뒤집힌 사례가 나왔어요. 회사는 데이터 보강을 약속했지만, 판정을 공개 망신에 쓰는 문화가 문제라는 지적이 커지고 있어요."
sources:
  - name: The Decoder — Changing one word flips AI detector Pangram's verdict from 100 percent AI to fully human
    url: https://the-decoder.com/changing-one-word-flips-ai-detector-pangrams-verdict-from-100-percent-ai-to-fully-human/
    published: 2026-12-31T12:33:29+00:00
  - name: X (@max_spero_) — 섞인 글 정확도
    url: https://x.com/max_spero_/status/2129245174878396507
    published: 2026-12-05T16:03:00+00:00
  - name: The Decoder — Pangram's own CEO says people trust the AI detector more than they should
    url: https://the-decoder.com/pangrams-own-ceo-says-people-trust-the-ai-detector-more-than-they-should/
    published: 2026-12-06T11:44:43+00:00
  - name: Pangram — Pangram 4.2 model card
    url: https://www.pangram.com/research/model-card/pangram-4-2
    published: 2026-12-23T00:00:00+00:00
  - name: The Decoder — New text models aim to fool AI detectors
    url: https://the-decoder.com/new-text-models-aim-to-fool-ai-detectors-into-thinking-a-human-wrote-the-text/
    published: 2026-12-25T09:20:41+00:00
  - name: The Decoder — Pangram's AI detector isn't nearly as trustworthy as some people think, new testing shows
    url: https://the-decoder.com/pangrams-ai-detector-isnt-nearly-as-trustworthy-as-some-people-think-new-testing-shows/
    published: 2026-12-27T09:50:42+00:00
  - name: Noahpinion — Let people write with AI
    url: https://www.noahpinion.blog/p/let-people-write-with-ai
    published: 2026-12-31T04:38:36+00:00
  - name: X (@aliceisplaying) — 단어 바꾸기 시험
    url: https://x.com/aliceisplaying/status/2138449891395313732
figure:
  src: https://the-decoder.com/wp-content/uploads/2026/12/pangram_fail-2.png
  alt: "팽그램 4.2 검사 화면. 'Claude'가 들어간 원래 사과문 206단어가 'AI가 쓴 글 100%'로 판정된 모습"
  caption: "'Claude'가 들어간 원래 사과문은 팽그램 4.2에서 '100% AI'. 같은 글에서 이 단어만 'Chrome'으로 바꾸면 '100% 사람'이 됐어요"
  credit: X @aliceisplaying (더디코더 게재)
  url: https://the-decoder.com/changing-one-word-flips-ai-detector-pangrams-verdict-from-100-percent-ai-to-fully-human/
  width: 1217
  height: 810
---

AI가 쓴 글을 가려낸다는 팽그램(Pangram)은 2026년 말 미국 글쓰기 공동체에서 가장 널리 쓰이는 잣대가 됐어요. 문예지 투고작과 수상작, 유명인의 사과문까지 팽그램 점수로 AI 글 여부가 갈렸는데요. 그 판정이 얼마나 믿을 만한지를 두고 12월 한 달 동안 회사 스스로의 경고, 외부 시험, 우회 도구, 공개 반례가 잇따랐어요. 흩어진 소식을 날짜순으로 모았어요.

1. **CEO "섞인 글은 65%만 맞혀" (12월 5~6일, 맥스 스페로 X·더디코더)**

   팽그램의 강점으로 내세우는 숫자는 사람이 쓴 글을 AI로 잘못 잡는 비율(거짓 양성)이 1만 건에 1건이라는 거예요. 그런데 맥스 스페로(Max Spero) CEO가 직접 사람들이 탐지기를 실제보다 더 믿는다고 경고했어요. 순수 사람 글이나 프롬프트 한 줄로 뽑은 AI 글은 잘 가려도, 사람이 쓰고 AI가 고친 '섞인 글'은 회사 시험에서 65.17%만 섞인 글로 맞혔다는 거예요. 실제 AI 사용은 대부분 이런 섞인 형태라, 가장 중요한 곳에서 가장 약하다는 지적이 나왔어요. (카드: 2026-12-07-0000-pangram-ceo-mixed-text-65)

2. **새 모델 따라잡기, 팽그램 4.2 (12월 23일, 팽그램 모델 카드)**

   팽그램은 최신 모델 글을 대량으로 더 학습한 4.2를 냈어요. 가장 어려운 자체 시험에서 GPT-6.3 아스트라의 글을 사람 글로 놓치는 비율이 7.1%에서 2.2%로 줄었다고 했는데요. 스페로는 4.1이 "더 사람처럼 써 줘" 같은 요청 한 줄에도 아스트라 글을 놓치곤 했다고 인정했고, 최신 모델의 창작 문체가 예전과 크게 달라져 다시 학습했다고 설명했어요. (카드: 2026-12-24-2100-pangram-4-2-astra)

   ▶ 이틀 뒤 — AI 글을 '사람처럼' 고쳐 탐지기를 피한다는 모델 프로즈(Prose)·에코휴먼-1이 나왔어요. 회사 자체 시험이지만, 사람처럼 고친 AI 글을 오탐 1% 조건에서 잡은 비율은 팽그램 4.1이 7%에 그쳤다는 경쟁사 측정도 함께 나왔어요. (카드: 2026-12-25-2100-humanizer-vs-detector-models)

3. **받아쓴 글이 100% AI (12월 27일, 더디코더가 전한 XDA 시험)**

   XDA 디벨로퍼스 편집자 애덤 콘웨이(Adam Conway)는 몇 주에 걸친 시험에서, 애플 음성 메모로 받아쓴 자기 글이 손으로 고친 뒤에도 100% AI로 나왔다고 밝혔어요. 반대로 챗GPT에게 2001년 기사 문체로 쓰게 한 글은 100% 사람 글로, 같은 주제를 요즘 문체로 쓰게 하면 100% AI로 나왔다고 해요. 4.1에서 AI로 잡힌 글 일부가 4.2에선 사람 글이 되기도 했어요. 팽그램 최고기술책임자(CTO)는 이런 '시간에 따른 표류'가 중점 과제라고만 답했어요. 콘웨이는 그래도 "대체로 정확한 도구"라고 평가했는데, 회사 주장이나 대중의 믿음만큼은 아니라는 거예요. 더디코더는 11월 수상작 페루 소설이 99% AI로 판정됐다가 출판사가 작가(음성 입력 사용)를 감싼 일도 함께 짚었어요.

4. **"탐지는 마녀사냥이 아니다" (12월 31일, 노아 스미스)**

   경제 칼럼니스트 노아 스미스(Noah Smith)는 정반대 방향에서 팽그램을 옹호했어요. 오탐이 1만 건에 1건이라면 오판을 호소하는 사람 대부분은 거짓말일 거라는 계산을 내놓고, AI 사용은 나쁘다면서 탐지는 마녀사냥이라 부르는 문학계가 앞뒤가 안 맞는다고 비판했어요. 대신 일부만 AI인 글은 받아들이고 거의 전부 AI인 글만 거르자고 제안했는데요. 이 제안은 결국 1번의 약점, 섞인 글을 얼마나 잘 가리느냐에 기대는 구조예요. (긴 글: 2026-12-31-1500-noahpinion-let-people-write-ai-summary)

5. **단어 하나에 판정이 뒤집혔다 (12월 31일, 더디코더·X)**

   같은 날 반례가 나왔어요. 앤트로픽(Anthropic) 직원 애디 오스마니(Addy Osmani)가 클로드 데스크톱 기기 검사 논란에 사과한 글을 팽그램이 100% AI로 판정했고, 이 화면이 '성의 없는 사과'라는 비판에 쓰였어요. 오스마니는 올리기 전 직접 점수를 확인했고 사람이 썼다고 답했는데요. X 이용자 앨리스(@aliceisplaying)가 같은 글에서 'Claude' 두 곳을 'Chrome'으로 바꾸자 100% 사람이 됐고, 'ChatGPT'로 바꾸면 다시 AI가 됐어요. 쉼표 하나를 지워도 판정이 바뀌었다고 해요. 스페로는 AI 등장 뒤 생긴 낱말을 사람 글 데이터에 보강하겠다고 했지만, 더디코더는 쉼표 문제는 그걸로 설명되지 않는다고 짚었어요. (카드: 2027-01-01-0000-pangram-claude-chrome-flip)

**1월 1일 00시 기준 현황**

팽그램의 회사 측정치(거짓 양성 1만 건에 1건, 순수 AI 글 탐지율 98%대)는 그대로지만, 12월에 나온 사례들은 그 숫자가 '깨끗한' 글에서의 성적이라는 점을 보여 줬어요. 섞인 글, 받아쓴 글, 옛 문체를 흉내 낸 글, AI 관련 낱말이 많은 글에서 판정이 흔들렸고, 팽그램은 새 모델이 나올 때마다 데이터를 다시 채우는 방식으로 대응하고 있어요. 더디코더는 학교·법정처럼 판정의 무게가 큰 곳에서는 팽그램을 다른 방법의 보조 정도로만 써야 한다고 봤고, 스미스는 반대로 탐지를 공격하는 쪽이 부정직하다고 봤어요. 다음에 볼 것은 팽그램이 약속한 데이터 보강이 단어 바꾸기 같은 반례를 실제로 줄이는지, 그리고 판정 점수를 공개 망신에 쓰는 관행이 바뀌는지예요.
