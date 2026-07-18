const services = [
  'Cloud Engineering',
  'AWS',
  'Azure',
  'DevOps',
  'DevSecOps',
  'Platform Engineering',
  'Infrastructure Automation',
  'Kubernetes',
  'Terraform',
  'CI/CD',
  'Observability',
  'SRE',
];

export default function ServicesPage() {
  return (
    <main className="min-h-screen bg-slate-950 px-6 py-20 text-slate-100">
      <section className="mx-auto max-w-6xl rounded-3xl border border-white/10 bg-white/10 p-10 shadow-soft">
        <p className="text-sm uppercase tracking-[0.35em] text-cyan-300">Services</p>
        <h1 className="mt-4 text-4xl font-semibold sm:text-5xl">Platform services for growth and resilience.</h1>
        <div className="mt-10 grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          {services.map((service) => (
            <div key={service} className="rounded-2xl border border-white/10 bg-slate-900/60 p-5">
              <h2 className="font-medium">{service}</h2>
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}
