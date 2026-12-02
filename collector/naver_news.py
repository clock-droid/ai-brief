"""한국어 뉴스 검색 (네이버 검색 API). 원문이 유료일 때 같은 사건을 옮긴 한국 언론 보도를 찾는다 (WRITING.md 1절 5).

한국 언론은 블룸버그·FT·디인포메이션 단독을 당일 자세히 옮겨 쓰는 경우가 많다
(2026-12-02 표본: 헤드라인만 있던 유료 단독 8건 중 7건이 한국 보도에 있었음).
구글 뉴스 RSS 검색은 robots.txt가 금지해 공식 API를 쓴다.

사용: python3 collector/naver_news.py "웨이모 AMD" [--days 3] [--n 10]
키: 환경 변수 NAVER_CLIENT_ID, NAVER_CLIENT_SECRET (네이버 개발자 센터 애플리케이션, 검색 API).
     로컬에서는 ~/.ai-brief/naver.env(KEY=VALUE 줄)도 읽는다.
결과: 최신순으로 날짜·매체 주소·제목·요약 한 줄과 기사 주소. 기사를 열어 확인하는 건 글쓰기 작업이 한다.
"""
from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://openapi.naver.com/v1/search/news.json"
LOCAL_ENV = Path.home() / ".ai-brief" / "naver.env"


def keys() -> tuple[str, str] | None:
    env = dict(os.environ)
    if LOCAL_ENV.exists():
        for line in LOCAL_ENV.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                env.setdefault(k.strip(), v.strip())
    cid, secret = env.get("NAVER_CLIENT_ID"), env.get("NAVER_CLIENT_SECRET")
    return (cid, secret) if cid and secret else None


def clean(text: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", text or "")).strip()


def search(query: str, n: int, days: float, auth: tuple[str, str]) -> list[dict]:
    url = API + "?" + urllib.parse.urlencode({"query": query, "display": min(n * 2, 100), "sort": "date"})
    req = urllib.request.Request(url, headers={"X-Naver-Client-Id": auth[0], "X-Naver-Client-Secret": auth[1]})
    with urllib.request.urlopen(req, timeout=20) as resp:
        items = json.load(resp)["items"]
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)
    out = []
    for it in items:
        when = email.utils.parsedate_to_datetime(it["pubDate"])
        if when < cutoff:
            continue
        link = it.get("originallink") or it["link"]
        out.append({"when": when, "site": urllib.parse.urlsplit(link).hostname or "", "title": clean(it["title"]),
                    "summary": clean(it["description"]), "url": link})
    return out[:n]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("query", help="한국어 검색어 (예: '웨이모 AMD', '오픈AI 현금 소진')")
    ap.add_argument("--days", type=float, default=3, help="며칠 안의 기사만 (기본 3)")
    ap.add_argument("--n", type=int, default=10, help="최대 개수 (기본 10)")
    args = ap.parse_args()
    auth = keys()
    if not auth:
        print("NAVER_CLIENT_ID·NAVER_CLIENT_SECRET 없음 — 한국 언론 검색을 건너뛰고 WebSearch로 찾는다", file=sys.stderr)
        return 2
    rows = search(args.query, args.n, args.days, auth)
    if not rows:
        print(f"'{args.query}': {args.days:g}일 안의 기사 없음")
    kst = dt.timezone(dt.timedelta(hours=9))
    for r in rows:
        print(f"{r['when'].astimezone(kst):%m-%d %H:%M} · {r['site']} — {r['title']}\n  {r['summary'][:160]}\n  {r['url']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
