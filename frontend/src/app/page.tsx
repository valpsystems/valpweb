const highlights = [
  {
    title: 'Cloud Engineering',
    description: 'Modern infrastructure foundations for secure, reliable delivery.',
  },
  {
    title: 'Platform Modernization',
    description: 'Rebuild legacy systems into scalable, future-ready platforms.',
  },
  {
    title: 'AI-Ready Architecture',
    description: 'Blueprints that make the next generation of intelligent products practical.',
  },
];

export default function HomePage() {
  return (
    <main className="min-h-screen bg-[radial-gradient(circle_at_top_left,_rgba(6,182,212,0.18),_transparent_35%),linear-gradient(135deg,_#020617_0%,_#0f172a_100%)] px-6 py-20 text-slate-100">
      <section className="mx-auto flex max-w-6xl flex-col gap-8 rounded-[2rem] border border-white/10 bg-white/10 p-8 shadow-soft backdrop-blur-xl sm:p-10">
        <div className="space-y-4">
          <p className="text-sm font-semibold uppercase tracking-[0.35em] text-cyan-300">VALP SYSTEMS</p>
          <h1 className="max-w-4xl text-4xl font-semibold leading-tight sm:text-6xl">
            Enterprise cloud engineering for modern platforms.
          </h1>
          <p className="max-w-3xl text-lg text-slate-300">
            We help ambitious teams launch premium digital experiences and evolve them into secure, AI-enabled, multi-service platforms.
          </p>
        </div>

        <div className="flex flex-wrap gap-3">
          <a href="/services" className="rounded-full bg-cyan-400 px-5 py-3 font-semibold text-slate-950 transition hover:opacity-90">
            Explore services
          </a>
          <a href="/contact" className="rounded-full border border-cyan-400/40 px-5 py-3 font-semibold text-cyan-200 transition hover:bg-cyan-400/10">
            Start a conversation
          </a>
        </div>

        <div className="grid gap-4 md:grid-cols-3">
          {highlights.map((item) => (
            <div key={item.title} className="rounded-2xl border border-white/10 bg-slate-900/60 p-5">
              <h2 className="font-medium text-white">{item.title}</h2>
              <p className="mt-2 text-sm text-slate-300">{item.description}</p>
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}
