// Information architecture for series that opt in to section-based navigation.
export const pkeId = 'personal-knowledge-engineering';
const pkeSections = [
  { id: 'overview', title: 'Project Overview', description: '프로젝트의 배경, 요구사항 및 전체 아키텍처' },
  { id: 'roadmap', title: 'Technical Evolution & Roadmap', description: '버전별 개발 과정과 기술적 발전' },
  { id: 'architecture', title: 'Architecture & Deep Dives', description: '핵심 기술과 세부 설계 원리' },
  { id: 'code-review', title: 'Implementation & Code Review', description: '실제 소스 코드 분석 및 구현 기술 학습', href: '/series/personal-knowledge-engineering/implementation-code-review/' },
  { id: 'reference', title: 'Technical Reference', description: '기술 학습 및 반복 참조 자료' },
];
export function sectionsFor(seriesId) {
  return seriesId === pkeId ? pkeSections : undefined;
}
export function bySectionOrder(a, b) {
  const order = p => Number.isFinite(p.sectionOrder) ? p.sectionOrder : Infinity;
  return order(a) - order(b) || (a.episode ?? Infinity) - (b.episode ?? Infinity)
    || a.href.localeCompare(b.href);
}
export function groupSections(seriesId, posts) {
  const definitions = sectionsFor(seriesId);
  if (!definitions) return null;
  const groups = definitions.map(section => ({
    ...section, posts: posts.filter(post => post.seriesSection === section.id).sort(bySectionOrder),
  }));
  const unclassified = posts.filter(post => !definitions.some(section => section.id === post.seriesSection));
  if (unclassified.length) groups.push({ id: 'unclassified', title: 'Other Articles', description: '아직 분류가 지정되지 않은 글', posts: unclassified.sort(bySectionOrder) });
  return groups;
}
