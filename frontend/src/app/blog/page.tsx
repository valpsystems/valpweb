const posts = [
  {
    title: 'Cloud Landing Zone Basics',
    summary: 'How enterprise teams can create secure foundations before large-scale migration.',
  },
  {
    title: 'DevSecOps Operating Model',
    summary: 'A practical view of security, automation, release governance, and delivery ownership.',
  },
  {
    title: 'Observability For Platform Teams',
    summary: 'Why telemetry, incident readiness, and SLOs should be part of the platform from day one.',
  },
];

export default function BlogPage() {
  return (
    <main className="min-h-screen bg-slate-950 px-6 py-20 text-slate-100">
      <section className="mx-auto max-w-6xl rounded-[1.5rem] border border-white/10 bg-white/10 p-8 shadow-soft sm:p-10">
        <p className="text-sm uppercase tracking-[0.35em] text-cyan-300">Blog</p>
        <h1 className="mt-4 text-4xl font-semibold sm:text-5xl">Cloud, DevOps, and platform insights.</h1>
        <p className="mt-6 max-w-3xl text-lg text-slate-300">
          Blog publishing APIs are available in the backend. These editorial previews can later be replaced with live CMS data.
        </p>
        <div className="mt-10 grid gap-4 md:grid-cols-3">
          {posts.map((post) => (
            <article key={post.title} className="rounded-2xl border border-white/10 bg-slate-900/70 p-5">
              <h2 className="font-medium text-white">{post.title}</h2>
              <p className="mt-3 text-sm text-slate-300">{post.summary}</p>
            </article>
          ))}
        </div>
      </section>
    </main>
  );
}
