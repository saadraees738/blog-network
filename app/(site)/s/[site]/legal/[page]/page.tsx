import { notFound } from 'next/navigation';
import type { Metadata } from 'next';
import { siteById, sites } from '../../../../../../sites.config';
import { legalPages, legalSlugs } from '../../../../../../lib/legal';

export const dynamicParams = false;

export function generateStaticParams() {
  return sites.flatMap((s) => legalSlugs.map((page) => ({ site: s.id, page })));
}

export async function generateMetadata({ params }: { params: Promise<{ site: string; page: string }> }): Promise<Metadata> {
  const { site: id, page } = await params;
  const site = siteById(id);
  const doc = site ? (legalPages(site) as any)[page] : null;
  if (!site || !doc) return {};
  const description = `${doc.title}: ${String(doc.body[0]).slice(0, 120).replace(/\s+\S*$/, '')}. ${site.name}.`;
  return {
    title: `${doc.title} | ${site.name}`,
    description,
    alternates: { canonical: `/legal/${page}` },
    openGraph: { type: 'website', siteName: site.name, title: doc.title, description, url: `/legal/${page}` },
    twitter: { card: 'summary', title: doc.title, description },
  };
}

export default async function Legal({ params }: { params: Promise<{ site: string; page: string }> }) {
  const { site: id, page } = await params;
  const site = siteById(id);
  if (!site) notFound();
  const doc = (legalPages(site) as any)[page];
  if (!doc) notFound();
  return (
    <div className="narrow">
      <h1>{doc.title}</h1>
      {doc.body.map((t: string, i: number) => (
        <p key={i}>{t}</p>
      ))}
    </div>
  );
}
