"""이미 쓴 사건 찾기: 순위표 후보 묶음이 사이트에 이미 실린 글과 같은 사건인지 보고, 그 글의 id를 돌려준다.

순위표(rank.py)는 이렇게 찾은 묶음을 상위 60자리에 넣지 않고 '이미 쓴 사건의 새 출처' 칸에 따로 모은다.
같은 사건의 X 반응·재보도가 60자리를 차지해 새 사건이 밀려나던 문제를 막기 위해서다 (2026-11-30 사용자 결정).

두 가지 방법 중 하나라도 맞으면 같은 사건으로 본다.
1. 낱말: 후보의 드문 영문 낱말 3개 이상, 그리고 후보 드문 영문 낱말의 30% 이상이 한 글에 나온다.
   '드문'은 영어 빈도 사전 wordfreq의 Zipf 빈도가 4.5 미만인 낱말이다 (say 5.9, daily 5.1, apple 4.8 / nvidia 3.3, karpathy 0).
   흔한 낱말까지 세면 긴 정리 글(젠슨 황 복귀 등)이 낱말을 많이 품어 "Karpathy uses AI agents daily…" 같은 무관한 후보가
   say·daily·don으로 붙었다.
2. 의미: 다국어 임베딩(taste.py와 같은 모델)으로 잰 유사도가 0.70 이상이고, 그 글과 낱말(한글 포함)을 2개 이상 공유한다.
   한글 기사, 낱말이 다른 X 반응도 잡기 위해서다. 낱말 조건이 없으면 주제만 같은 글(같은 회사의 다른 소식)까지 잡힌다.

기준값은 2026-11-30 실측에서 정했다 (skipped.jsonl 3,251건, 실린 카드 331개. 비교 대상은 건너뛴 시각보다 먼저 쓴 글만):
- 글쓰기가 '이미 다룸'으로 건너뛴 1,224건 중 미리 찾는 비율: 낱말(흔한 낱말 포함, 예전 방식) 44%, 거기에 의미 56%,
  드문 낱말 + 의미 64%. 못 찾는 것은 대부분 "We are living in the best timeline" 같은 짧은 반응 글이다.
- 다른 이유로 건너뛴 2,027건 중 같은 사건으로 잡히는 비율: 예전 방식 4.4%, 예전 + 의미 5.0%, 드문 낱말 + 의미 3.5%.
- 드문 낱말 기준을 Zipf 4.0·5.0으로 바꿔도 비슷하거나 나빴다 (64%·3.6%, 60%·3.8%).
- 의미 유사도 0.65로 낮추면 '이미 다룸' 2%p를 더 찾지만 다른 이유로 건너뛴 후보가 2배로 잡힌다.
- 실제로 새 카드가 된 후보 331개 중 49개(15%)가 이 기준에 걸린다. 대부분 젠슨 황 복귀, 리만 가설 증명처럼 며칠 이어진 사건의
  후속 전개다. 그래서 '이미 쓴 사건' 칸도 글쓰기가 끝까지 검토하고, 새 사실이면 카드로 쓴다 (WRITING.md 1절 3).

임베딩을 쓸 수 없으면(설치·다운로드 실패) 낱말 방법만 쓴다. wordfreq가 없으면 흔한 낱말을 거르지 못하니 순위표 머리에 적는다.
"""
from __future__ import annotations

import datetime as dt
import glob
import re
from pathlib import Path

import preferences
import taste

CONTENT = Path(__file__).resolve().parent.parent / "web" / "src" / "content"
LOOKBACK_DAYS = 30  # 이보다 오래된 글은 비교하지 않는다 (임베딩 시간 절약, 후보는 길어야 며칠 전 것)
SIM_MIN = 0.70
SHARED_MIN = 2
RARE_ZIPF = 4.5  # 이보다 흔한 영어 낱말은 낱말 방법에서 세지 않는다

try:
    from wordfreq import zipf_frequency
except ImportError:  # 설치 실패: 예전처럼 모든 낱말을 센다 (Coverage.rare_on으로 알린다)
    zipf_frequency = None
WORD = r"[A-Za-z][A-Za-z0-9.\-]{2,}|[0-9]+[A-Za-z][A-Za-z0-9.\-]*|[가-힣]{3,}"


def words(text: str, stop: set[str]) -> set[str]:
    """글의 낱말 집합. 순위표의 사건 묶기(rank.tokens)와 이미 쓴 사건 찾기가 모두 이 함수로 낱말을 만든다.
    양쪽이 다르게 쪼개면 같은 낱말도 맞지 않는다 (예: 문장 끝 'Nvidia.'와 'nvidia')."""
    out = set()
    for w in re.findall(WORD, re.sub(r"https?://\S+", " ", text)):
        w = w.lower().strip(".-")
        if len(w) >= 3 and w not in stop:
            out.add(w)
    return out


def is_latin(token: str) -> bool:
    return bool(re.match(r"[a-z0-9]", token))


class Coverage:
    def __init__(self, now: dt.datetime, stop: set[str], embedder: taste.Embedder | None, records: dict[str, dict]):
        originals = {u: preferences.candidate_text(r) for u, r in records.items()}
        since = (now - dt.timedelta(days=LOOKBACK_DAYS)).strftime("%Y-%m-%d")
        self.posts = []
        for path in sorted(glob.glob(str(CONTENT / "*" / "*.md"))):
            p = Path(path)
            if p.name[:10] < since:
                continue
            pid = f"{p.parent.name}/{p.stem}"
            texts = preferences.post_texts(pid, originals)
            if not texts:
                continue
            ws = words(p.read_text(encoding="utf-8"), stop)
            self.posts.append({"id": p.stem, "texts": texts, "latin": {w for w in ws if is_latin(w)}, "words": ws})
        self.embedder = embedder
        self._matrix = None
        self._spans: list[tuple[int, int]] = []
        if embedder and self.posts:
            flat = [t for post in self.posts for t in post["texts"]]
            self._matrix = embedder.embed(flat)
            k = 0
            for post in self.posts:
                self._spans.append((k, k + len(post["texts"])))
                k += len(post["texts"])

    @property
    def meaning_on(self) -> bool:
        return self._matrix is not None

    @property
    def rare_on(self) -> bool:
        return zipf_frequency is not None

    def by_words(self, tokens: set[str]) -> str | None:
        latin = {t for t in tokens if is_latin(t)}
        if zipf_frequency is not None:
            latin = {t for t in latin if zipf_frequency(t, "en") < RARE_ZIPF}
        if len(latin) < 3:
            return None
        best = max(self.posts, key=lambda p: len(latin & p["latin"]), default=None)
        if best and len(latin & best["latin"]) >= 3 and len(latin & best["latin"]) / len(latin) >= 0.3:
            return best["id"]
        return None

    def by_meaning(self, member_texts: list[str], member_tokens: list[set[str]]) -> str | None:
        if self._matrix is None:
            return None
        vecs = self.embedder.embed(member_texts)
        if vecs is None:
            return None
        best: tuple[float, str] | None = None
        for v, tk in zip(vecs, member_tokens):
            sims = self._matrix @ v
            for post, (a, b) in zip(self.posts, self._spans):
                s = float(sims[a:b].max())
                if s >= SIM_MIN and len(tk & post["words"]) >= SHARED_MIN and (best is None or s > best[0]):
                    best = (s, post["id"])
        return best[1] if best else None
