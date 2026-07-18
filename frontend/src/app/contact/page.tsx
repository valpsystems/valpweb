import { ContactForm } from '@/components/ContactForm';

export default function ContactPage() {
  return (
    <main className="min-h-screen bg-[radial-gradient(circle_at_top_left,_rgba(6,182,212,0.14),_transparent_35%),linear-gradient(135deg,_#020617_0%,_#0f172a_100%)] px-6 py-20 text-slate-100">
      <section className="mx-auto max-w-6xl rounded-[2rem] border border-white/10 bg-white/10 p-8 shadow-soft backdrop-blur-xl sm:p-10">
        <p className="text-sm uppercase tracking-[0.35em] text-cyan-300">Contact</p>
        <h1 className="mt-4 text-4xl font-semibold sm:text-5xl">Let's discuss your next platform milestone.</h1>
        <p className="mt-6 max-w-3xl text-lg text-slate-300">
          Reach out to begin planning an architecture, migration, or modernization engagement.
        </p>
        <ContactForm />
      </section>
    </main>
  );
}
