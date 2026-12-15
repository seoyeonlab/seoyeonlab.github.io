export const validSeriesId = (id: unknown): id is string => typeof id === 'string' && /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(id);
export function episodeLabel(post: { articleType?: 'part' | 'deep-dive'; episode?: number }) {
  return Number.isInteger(post.episode) && Number(post.episode) > 0
    ? `${post.articleType === 'deep-dive' ? 'Deep Dive' : 'Part'} ${String(post.episode).padStart(2,'0')}` : '';
}
