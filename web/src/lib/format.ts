const TZ = 'Asia/Seoul';

const dayFmt = new Intl.DateTimeFormat('ko-KR', { timeZone: TZ, month: 'long', day: 'numeric', weekday: 'long' });
const timeFmt = new Intl.DateTimeFormat('ko-KR', { timeZone: TZ, hour: '2-digit', minute: '2-digit', hour12: false });
const keyFmt = new Intl.DateTimeFormat('en-CA', { timeZone: TZ, year: 'numeric', month: '2-digit', day: '2-digit' });

/** "11월 23일 월요일" */
export const dayLabel = (d: Date) => dayFmt.format(d);

/** "14:05" */
export const timeLabel = (d: Date) => timeFmt.format(d);

const shortDayFmt = new Intl.DateTimeFormat('ko-KR', { timeZone: TZ, month: 'long', day: 'numeric' });

const numDayFmt = new Intl.DateTimeFormat('en-US', { timeZone: TZ, month: 'numeric', day: 'numeric' });

/** "11.22" — 좁은 시각 칸에 날짜를 함께 적을 때 */
export const shortDayLabel = (d: Date) => numDayFmt.format(d).replace('/', '.');

/** "11월 22일 18:05" */
export const dateTimeLabel = (d: Date) => `${shortDayFmt.format(d)} ${timeFmt.format(d)}`;

/** X 게시물 id(snowflake)에 들어 있는 게시 시각 */
export function tweetTime(url: string): Date | undefined {
  const id = url.match(/^https?:\/\/(?:www\.)?(?:x|twitter)\.com\/\w+\/status\/(\d{15,20})/)?.[1];
  if (!id) return undefined;
  return new Date(Number((BigInt(id) >> 22n) + 1288834974657n));
}

/** 유튜브 영상 주소에서 영상 id를 읽는다 */
export function youtubeId(url: string): string | undefined {
  return url.match(/(?:youtube\.com\/(?:watch\?(?:.*&)?v=|shorts\/|live\/)|youtu\.be\/)([\w-]{11})/)?.[1];
}

/** 출처 중 첫 유튜브 영상 id. 영상이 출처인 글은 영상을 함께 보여준다. */
export const firstVideoId = (sources: { url: string }[]) =>
  sources.map((s) => youtubeId(s.url)).find((id): id is string => Boolean(id));

/** X 공식 oEmbed는 첨부한 사진·영상을 본문 끝의 pic.twitter.com 링크로 표시한다 */
export const tweetHasMedia = (text: string) => /pic\.twitter\.com\//.test(text);

/**
 * 소식이 처음 나온 시각(원문 시각). 출처 목록을 위에서부터 보며 시각이 있는 첫 출처를 쓴다.
 * 글쓰기 규칙상 첫 출처가 소식의 주 출처이고, 뒤쪽은 같은 사건 보도·반론·배경 자료다.
 * 가장 이른 시각을 고르면 몇 달·몇 년 전 배경 자료가 원문 시각으로 잡힌다 (2026-12-02 실측: 카드 519개 중 77개).
 * X 출처는 주소에서 시각을 읽고, 출처 어디에도 시각이 없으면 인용한 트윗의 시각을 쓴다.
 */
export function newsTime(sources: { url: string; published?: Date }[], tweetUrl?: string): Date | undefined {
  for (const s of sources) {
    const t = s.published ?? tweetTime(s.url);
    if (t) return t;
  }
  return tweetUrl ? tweetTime(tweetUrl) : undefined;
}

/** KST 기준 날짜 키 "2026-11-23" — 날짜 묶음용 */
export const dayKey = (d: Date) => keyFmt.format(d);

/** 같은 KST 날짜끼리 묶는다. 입력은 최신순이어야 한다. */
export function groupByDay<T extends { data: { date: Date } }>(entries: T[]) {
  const groups: { key: string; label: string; items: T[] }[] = [];
  for (const entry of entries) {
    const key = dayKey(entry.data.date);
    const last = groups.at(-1);
    if (last?.key === key) last.items.push(entry);
    else groups.push({ key, label: dayLabel(entry.data.date), items: [entry] });
  }
  return groups;
}

/** base 경로를 붙인 내부 링크 */
export const href = (path: string) => `${import.meta.env.BASE_URL.replace(/\/$/, '')}${path}`;
