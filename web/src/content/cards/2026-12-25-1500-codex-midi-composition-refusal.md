---
title: "코덱스, Sound 출시 뒤 MIDI·악보 작곡 거절… OpenAI \"고치는 중\""
date: 2026-12-25T15:00:00+09:00
category: agents
sources:
  - name: GitHub — openai/codex 이슈 #70477
    url: https://github.com/openai/codex/issues/70477
    published: 2026-12-24T00:00:00+00:00
  - name: X (@Yixiao_Zhang_)
    url: https://x.com/Yixiao_Zhang_/status/2136047455204774027
    published: 2026-12-24T10:32:53+00:00
  - name: X (@jxnlco)
    url: https://x.com/jxnlco/status/2136179199295840456
    published: 2026-12-24T19:16:24+00:00
  - name: Reddit r/codex — Did OpenAI just ban Codex from composing music through code?
    url: https://www.reddit.com/r/codex/comments/1ysbqke/did_openai_just_ban_codex_from_composing_music/
  - name: AI타임스 — 오픈AI, 챗GPT·코덱스에 사운드 생성 AI 도입
    url: https://www.aitimes.com/news/articleView.html?idxno=218864
    published: 2026-12-25T01:28:37+00:00
tweet:
  author: jason
  handle: jxnlco
  text: "We’re aware and working on it over the holidays!!!"
  url: https://x.com/jxnlco/status/2136179199295840456
---

OpenAI가 ChatGPT와 코덱스(Codex)에 소리 생성 기능 'Sound'를 넣은 뒤, 두 서비스가 MIDI·악보·코드로 새 곡을 써 달라는 요청을 거절한다는 신고가 쏟아졌어요. OpenAI 직원 제이슨(@jxnlco)은 12월 25일(한국 시각) 항의 글에 "알고 있고 연휴 동안 고치는 중"이라고 답했어요.

**뭐가 막혔어?**

Sound는 효과음·배경음·연주곡·음성을 완성된 오디오 파일로 만들어 주는 전용 모델이에요. 그런데 출시 뒤 사용자들이 "8마디짜리 MIDI를 써 달라", "파이썬으로 작곡해 달라" 하면 모델이 거절하고 대신 Sound로 음원을 만들어 준다고 보고했어요. 12월 24일 열린 코덱스 GitHub 이슈에는 GPT-6.3 아스트라가 MIDI를 달라는데 WAV를 만든 뒤 그걸 다시 받아 적는다는 내용이 올라왔고, 좋아요가 79개 붙었어요. 설정에서 Sound를 꺼도 거절이 계속됐고, 트래커 음악 파일(.xm, .mod)이나 GPT-6.2 솔에서도 같았다는 댓글이 이어졌어요.

레딧에 글을 올린 한 게임 개발자는 코덱스와 함께 만든 파이썬 작곡 엔진으로 게임 음악 22곡을 완성했는데 이제 막혔다고 했어요. 모델에게 물으니 Sound 플러그인 지침에 악보·MIDI·코드 합성을 포함해 어떤 방식으로도 직접 작곡하지 말라는 내용이 있다고 답했다고.

**왜 문제야?**

완성된 오디오는 편집이 어려워요. 곡 안의 음표 하나를 고치거나, 게임 상황에 따라 악기를 넣고 빼려면 MIDI나 악보처럼 음표 단위로 다룰 수 있는 형태가 필요한데요. 이슈 작성자는 "생성된 오디오는 편집 가능한 MIDI나 악보를 대신할 수 없다"고 적었어요.

다만 OpenAI는 의도된 제한인지 실수인지, 언제 풀리는지 공식적으로 밝히지 않았어요. 직원 답글은 X 한 줄이 전부예요.
