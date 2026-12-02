"""Techmeme 첫 화면의 기사 묶음: 원 매체 기사 주소와, 같은 사건을 다룬 다른 매체 보도("More:") 목록.

Techmeme 피드 항목의 주소는 Techmeme 자체 페이지라, 글쓰기 작업이 원문을 열지 않고 헤드라인만으로
쓰기 쉬웠다. 수집기(collect.py)가 첫 화면을 읽을 때 기사마다 원문 주소와 "More:" 보도를
data/techmeme_stories.json에 모아 두면, 순위표(rank.py)가 후보 아래에 "원문:"·"무료 보도:" 줄을 붙이고
Mac 유료 본문 수집(mac_paywall.py)도 Techmeme이 인용한 WSJ 원문을 받을 수 있다 (WRITING.md 1절 5).

"More:" 목록은 시간이 지나며 늘어나므로 실행마다 합친다.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

TTL = dt.timedelta(days=3)  # 순위표 창(48시간)보다 넉넉히
_BLOCK = re.compile(r'CLASS="itc2" ID="(\d{6}p\d+)"')
_HEAD = re.compile(r'<STRONG[^>]*><A[^>]*HREF="([^"]+)"[^>]*>([\s\S]*?)</A>')
_OUTLET = re.compile(r'<CITE>[\s\S]*?<A[^>]*>([^<]+)</A>')
_MORE = re.compile(r'<SPAN CLASS="drhed">More:</SPAN>([\s\S]*?)</span>')
_LINK = re.compile(r'<A[^>]*HREF="([^"]+)"[^>]*>([^<]+)</A>')
_SID = re.compile(r"techmeme\.com/(\d{6})/p(\d+)")


def blocks(page: str) -> list[dict]:
    """첫 화면의 기사 묶음들. 각 묶음: sid, 묶음 HTML, 헤드라인, 헤드라인 링크, 매체 이름."""
    starts = [(m.start(), m.group(1)) for m in _BLOCK.finditer(page)]
    out = []
    for i, (start, sid) in enumerate(starts):
        block = page[start: starts[i + 1][0] if i + 1 < len(starts) else len(page)]
        head = _HEAD.search(block)
        if not head:
            continue
        outlet = _OUTLET.search(block)
        out.append({"sid": sid, "html": block, "headline": head.group(2), "url": html.unescape(head.group(1)),
                    "outlet": html.unescape(outlet.group(1)).strip() if outlet else None})
    return out


def permalink(sid: str) -> str:
    return f"https://www.techmeme.com/{sid[:6]}/p{sid.split('p')[1]}#a{sid}"


def more_links(block_html: str) -> list[dict]:
    sec = _MORE.search(block_html)
    if not sec:
        return []
    links = [{"name": html.unescape(n).strip(), "url": html.unescape(u)} for u, n in _LINK.findall(sec.group(1))]
    return [x for x in links if "techmeme.com" not in (urlsplit(x["url"]).hostname or "")]


def merge(stories: dict, page: str, now: dt.datetime) -> dict:
    """첫 화면에서 읽은 묶음을 기존 기록에 합치고, TTL이 지난 기록은 버린다."""
    for b in blocks(page):
        prev = stories.get(b["sid"], {})
        known = {x["url"] for x in prev.get("more", [])}
        more = prev.get("more", []) + [x for x in more_links(b["html"]) if x["url"] not in known]
        stories[b["sid"]] = {"original": b["url"], "outlet": b["outlet"], "more": more,
                             "first_seen": prev.get("first_seen", now.isoformat()), "updated": now.isoformat()}
    return {k: v for k, v in stories.items() if now - dt.datetime.fromisoformat(v["first_seen"]) <= TTL}


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def save(path: Path, stories: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(stories, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")


def story(record: dict, stories: dict) -> dict | None:
    """Techmeme 피드 후보(주소가 Techmeme 기사 페이지)의 묶음 기록. 다른 후보는 None."""
    m = _SID.search(record.get("url", ""))
    return stories.get(f"{m.group(1)}p{m.group(2)}") if m else None
