import { notFound } from 'next/navigation';
import type { Metadata } from 'next';
import { siteById, sites } from '../../../../../../sites.config';
import { getPublishedPosts, imageUrl, siteBaseUrl } from '../../../../../../lib/content';

export const dynamicParams = false;
export const MIN_POSTS = 3;
export const catSlug = (c: string) => c.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

async function groups(siteId: string) {
  const posts = await getPublishedPosts(siteId);
  const m = new Map<string, { name: string; posts: any[] }>();
  for (const p of posts) {
    if (!p.category) continue;
    const k = catSlug(p.category);
    if (!m.has(k)) m.set(k, { name: p.category, posts: [] });
    m.get(k)!.posts.push(p);
  }
  return m;
}

export async function generateStaticParams() {
  const out: { site: string; cat: string }[] = [];
  for (const s of sites) for (const [k, v] of await groups(s.id)) if (v.posts.length >= MIN_POSTS) out.push({ site: s.id, cat: k });
  return out.length ? out : [{ site: sites[0].id, cat: '__none__' }];
}

type P = { params: Promise<{ site: string; cat: string }> };

export async function generateMetadata({ params }: P): Promise<Metadata> {
  const { site: id, cat } = await params;
  const site = siteById(id);
  const g = (await groups(id)).get(cat);
  if (!site || !g) return {};
  const title = `${g.name}: guides and explainers`;
  const description = `${g.posts.length} plain-English ${g.name} articles from ${site.name}, each with sources and a verified date.`;
  return {
    metadataBase: new URL(siteBaseUrl(site.domains)),
    title,
    description,
    alternates: { canonical: `/topics/${cat}` },
    openGraph: { type: 'website', siteName: site.name, title, description, url: `/topics/${cat}` },
  };
}

export default async function Topic({ params }: P) {
  const { site: id, cat } = await params;
  const site = siteById(id);
  const g = (await groups(id)).get(cat);
  if (!site || !g) notFound();
  const base = siteBaseUrl(site.domains);
  const ld = {
    '@context': 'https://schema.org',
    '@type': 'CollectionPage',
    name: `${g.name}: guides and explainers`,
    url: `${base}/topics/${cat}`,
    isPartOf: { '@type': 'WebSite', name: site.name, url: base },
    breadcrumb: {
      '@type': 'BreadcrumbList',
      itemListElement: [
        { '@type': 'ListItem', position: 1, name: site.name, item: `${base}/` },
        { '@type': 'ListItem', position: 2, name: g.name, item: `${base}/topics/${cat}` },
      ],
    },
  };
  return (
    <div className="wrap">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />
      <p className="meta"><a href="/">Home</a> / {g.name}</p>
      <h1>{g.name}</h1>
      <p className="meta">{g.posts.length} articles, newest first. Every one lists its sources and the date we last verified the facts.</p>
      <div className="grid">
        {g.posts.map((p: any) => (
          <a key={p.slug} className="card" href={`/posts/${p.slug}`}>
            <img src={imageUrl(site.id, p.heroImage)} alt={p.heroAlt} loading="lazy" />
            <div className="body">
              <h3>{p.title}</h3>
              <p className="meta">{p.description}</p>
            </div>
          </a>
        ))}
      </div>
    </div>
  );
}
