export default function CareersPage() {
  return (
    <main className="min-h-screen bg-slate-950 px-6 py-20 text-slate-100">
      <section className="mx-auto max-w-6xl rounded-[1.5rem] border border-white/10 bg-white/10 p-8 shadow-soft sm:p-10">
        <p className="text-sm uppercase tracking-[0.35em] text-cyan-300">Careers</p>
        <h1 className="mt-4 text-4xl font-semibold sm:text-5xl">Build cloud platforms with VALP SYSTEMS.</h1>
        <p className="mt-6 max-w-3xl text-lg text-slate-300">
          Hiring workflows are coming soon. This route is prepared for future job listings, applications, and employee portal access.
        </p>
        <div className="mt-10 grid gap-4 md:grid-cols-3">
          {['Cloud Engineers', 'DevOps Consultants', 'Platform Engineers'].map((role) => (
            <div key={role} className="rounded-2xl border border-white/10 bg-slate-900/70 p-5">
              <h2 className="font-medium text-white">{role}</h2>
              <p className="mt-2 text-sm text-slate-300">Coming soon</p>
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}
