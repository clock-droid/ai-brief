// 분류 체계. 분류는 AI·경제 두 묶음으로 나뉘고, 수집·순위표·글쓰기는 묶음별로 따로 돈다.
// 화면은 두 묶음을 한 피드에 섞어 보여 주고, 왼쪽 분류 메뉴만 묶음 이름으로 나눈다 (2026-12-02 사용자 결정).
// collector/sources.json의 category, 글 frontmatter의 category가 모두 이 키를 쓴다.

// AI 섹션. 근거: Stanford AI Index 2026 장 구성 + HF Daily Papers 분야 분포 (research/02-leading-sources.md).
// 교육·대학과 창업은 AI가 바꾸는 배움·일하는 방식의 변화를 다룬다 (2026-11-28 사용자 결정). 창업 회사의 투자·가치는 경제 분류.
export const AI_CATEGORIES = {
  models: 'AI 모델·연구',
  agents: '에이전트·코딩',
  media: '생성 미디어',
  robotics: '로봇·자율주행',
  science: 'AI×과학',
  medicine: 'AI×의료',
  infra: '칩·컴퓨트',
  safety: '안전·정렬',
  policy: '정책·지정학',
  education: '교육·대학',
  startups: '창업',
  society: '여론·사회',
  tech: '테크',
  future: '에너지·우주',
  frontier: '장수·BCI·양자',
} as const;

// 경제 묶음 (2026-11-28 사용자 결정: 분류는 잘게). AI 기업의 상장·투자·실적도 여기로 온다.
export const ECON_CATEGORIES = {
  rates: '금리·중앙은행',
  markets: '주식시장',
  companies: '기업·실적',
  commodities: '에너지·원자재',
  trade: '무역·지정학',
  investors: '투자자',
} as const;

export const CATEGORIES = { ...AI_CATEGORIES, ...ECON_CATEGORIES } as const;

export type CategoryKey = keyof typeof CATEGORIES;
export const CATEGORY_KEYS = Object.keys(CATEGORIES) as [CategoryKey, ...CategoryKey[]];

// 왼쪽 분류 메뉴의 묶음
export const CATEGORY_GROUPS = [
  { label: 'AI', categories: Object.keys(AI_CATEGORIES) as CategoryKey[] },
  { label: '경제', categories: Object.keys(ECON_CATEGORIES) as CategoryKey[] },
] as const;
