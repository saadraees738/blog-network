import { siteById } from '../../../../../sites.config';
import { getPublishedPosts } from '../../../../../lib/content';

export const dynamic = 'force-static';
export function generateStaticParams() {
  return [{ site: 'site1' }];
}

export async function GET(_: Request, { params }: { params: Promise<{ site: string }> }) {
  const site = siteById((await params).site);
  if (!site) return new Response('Not found', { status: 404 });
  const base = `https://${site.domains.find((d) => d !== 'localhost') ?? 'localhost'}`;
  const posts = await getPublishedPosts(site.id);
  const byCat = new Map<string, any[]>();
  for (const p of posts) byCat.set(p.category || 'Other', [...(byCat.get(p.category || 'Other') ?? []), p]);
  const body = [...byCat.entries()]
    .map(([c, ps]) => `## ${c}\n${ps.map((p) => `- [${p.title}](${base}/posts/${p.slug}): ${p.description}`).join('\n')}`)
    .join('\n\n');
  const txt = `# ${site.name}\n\n> ${site.tagline}. Every article cites its sources and shows the date its facts were last verified. Drafted by an AI assistant and checked against the cited pages; not tested hands-on.\n\n${body}\n`;
  return new Response(txt, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
}
