import { branding } from '@/config/branding';

export function SiteFooter() {
  return (
    <footer className="border-t border-white/10 bg-slate-950/90">
      <div className="mx-auto flex max-w-7xl flex-col gap-6 px-6 py-10 text-sm text-slate-400 md:flex-row md:items-center md:justify-between">
        <div>
          <p className="font-semibold text-white">{branding.companyName}</p>
          <p>Enterprise cloud engineering, platform modernization, and AI-ready architecture.</p>
        </div>
        <div className="flex gap-4">
          <a href="/privacy" className="transition hover:text-cyan-300">Privacy</a>
          <a href="/terms" className="transition hover:text-cyan-300">Terms</a>
          <a href="/contact" className="transition hover:text-cyan-300">Contact</a>
        </div>
      </div>
    </footer>
  );
}
