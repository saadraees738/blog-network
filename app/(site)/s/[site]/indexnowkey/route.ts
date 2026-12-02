export const dynamic = 'force-static';
export function generateStaticParams() {
  return [{ site: 'site1' }];
}
export async function GET() {
  return new Response('ea239d58e610ddd6595fa0649c3e86f2', { headers: { 'Content-Type': 'text/plain' } });
}
