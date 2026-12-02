// @ts-check
import { defineConfig } from 'astro/config';

// GitHub Pages: https://clock-droid.github.io/ai-brief/
const base = '/ai-brief';

export default defineConfig({
  site: 'https://clock-droid.github.io',
  base,
  trailingSlash: 'always',
  // 경제 피드는 2026-12-02 통합 피드로 합쳐졌다. 예전 주소로 들어와도 같은 글 목록으로 보낸다
  // (정적 빌드의 redirects 목적지에는 base가 붙지 않아 직접 붙인다)
  redirects: {
    '/econ/': `${base}/`,
    '/econ/posts/': `${base}/posts/`,
  },
});
