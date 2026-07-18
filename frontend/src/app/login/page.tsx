export default function LoginPage() {
  return (
    <main className="min-h-screen bg-[radial-gradient(circle_at_top_left,_rgba(37,99,235,0.18),_transparent_35%),linear-gradient(135deg,_#020617_0%,_#111827_100%)] px-6 py-20 text-slate-100">
      <section className="mx-auto grid max-w-6xl gap-10 lg:grid-cols-[1fr_420px] lg:items-center">
        <div>
          <p className="text-sm uppercase tracking-[0.35em] text-cyan-300">Secure Access</p>
          <h1 className="mt-4 max-w-3xl text-4xl font-semibold leading-tight sm:text-5xl">
            Portal foundation for customers, employees, admins, and future AI workflows.
          </h1>
          <p className="mt-5 max-w-2xl text-lg text-slate-300">
            Authentication APIs are available in Phase 2. This screen is ready to connect to JWT, refresh tokens, and RBAC.
          </p>
          <div className="mt-8 grid gap-3 text-sm text-slate-300 sm:grid-cols-2">
            {['Admin Portal', 'Customer Portal', 'Employee Portal', 'Learning Portal'].map((item) => (
              <div key={item} className="rounded-2xl border border-white/10 bg-white/10 px-4 py-3">
                {item}
              </div>
            ))}
          </div>
        </div>

        <form className="rounded-[1.5rem] border border-white/10 bg-white/10 p-8 shadow-soft backdrop-blur">
          <p className="text-sm uppercase tracking-[0.3em] text-cyan-300">VALP SYSTEMS</p>
          <h2 className="mt-4 text-3xl font-semibold">Sign in</h2>
          <div className="mt-6 grid gap-4">
            <div>
              <label htmlFor="email" className="mb-2 block text-sm text-slate-300">
                Email
              </label>
              <input id="email" type="email" className="w-full rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3 outline-none" />
            </div>
            <div>
              <label htmlFor="password" className="mb-2 block text-sm text-slate-300">
                Password
              </label>
              <input id="password" type="password" className="w-full rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3 outline-none" />
            </div>
            <div>
              <label htmlFor="role" className="mb-2 block text-sm text-slate-300">
                Role
              </label>
              <select id="role" className="w-full rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3 outline-none">
                <option>Customer</option>
                <option>Employee</option>
                <option>Admin</option>
              </select>
            </div>
            <div className="flex items-center justify-between text-sm text-slate-300">
              <label className="flex items-center gap-2">
                <input type="checkbox" className="h-4 w-4 rounded border-white/20 bg-slate-950" />
                Remember me
              </label>
              <a href="/login#forgot-password" className="text-cyan-300 hover:text-cyan-200">
                Forgot password?
              </a>
            </div>
            <button type="button" className="rounded-2xl bg-cyan-400 px-4 py-3 font-semibold text-slate-950 transition hover:opacity-90">
              Sign in
            </button>
            <button type="button" className="rounded-2xl border border-cyan-400/40 px-4 py-3 font-semibold text-cyan-200 transition hover:bg-cyan-400/10">
              Create account
            </button>
          </div>
        </form>
      </section>
    </main>
  );
}
