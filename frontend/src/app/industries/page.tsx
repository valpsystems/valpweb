const industries = ['Financial Services', 'Healthcare', 'Manufacturing', 'Retail', 'Government', 'Technology'];

export default function IndustriesPage() {
  return (
    <main className="min-h-screen bg-slate-950 px-6 py-20 text-slate-100">
      <section className="mx-auto max-w-6xl rounded-3xl border border-white/10 bg-white/10 p-10 shadow-soft">
        <p className="text-sm uppercase tracking-[0.35em] text-cyan-300">Industries</p>
        <h1 className="mt-4 text-4xl font-semibold sm:text-5xl">Industry-aware platforms that adapt to complex environments.</h1>
        <div className="mt-10 flex flex-wrap gap-3">
          {industries.map((industry) => (
            <span key={industry} className="rounded-full border border-cyan-400/30 bg-cyan-500/10 px-4 py-2 text-cyan-200">
              {industry}
            </span>
          ))}
        </div>
      </section>
    </main>
  );
}
