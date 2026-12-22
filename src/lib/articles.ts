import { validSeriesId } from './article-meta';
// Only public Markdown routes are loaded. Keep unapproved drafts OUT of src/pages.
export interface Article {
  title: string; description?: string; date?: string; series?: string;
  seriesId?: string; articleType?: 'part' | 'deep-dive'; episode?: number;
  language?: 'ko' | 'en'; author?: string; tags?: string[]; href: string;
  contentId?: string; category?: string;
  seriesSection?: string; sectionOrder?: number;
}
interface MarkdownModule { frontmatter: Omit<Article, 'href'>; url?: string }
export const posts: Article[] = Object.entries(import.meta.glob<MarkdownModule>('../pages/articles/*.md', { eager: true }))
  .map(([path, module]) => ({ ...module.frontmatter, href: module.url ?? `/articles/${path.split('/').pop()?.replace(/\.md$/, '')}/` }))
  .sort((a,b) => String(b.date ?? '').localeCompare(String(a.date ?? '')) || a.href.localeCompare(b.href));
// A public series can exist before its first article is approved.
const catalog = [{ id: 'personal-knowledge-engineering', title: 'Personal Knowledge Engineering', description: 'Turning personal knowledge into reusable engineering assets.' }];
const groups = new Map(catalog.map(s => [s.id, {...s, posts: [] as Article[]} ]));
for (const post of posts) {
  if (!validSeriesId(post.seriesId) || !post.series?.trim()) continue;
  const id = post.seriesId;
  if (!groups.has(id)) groups.set(id, { id, title: post.series, description: '', posts: [] });
  groups.get(id)!.posts.push(post);
}
export const series = [...groups.values()].sort((a,b) => a.title.localeCompare(b.title));
export function byEpisode(a: Article,b: Article) { return (a.episode ?? Infinity) - (b.episode ?? Infinity) || a.href.localeCompare(b.href); }
