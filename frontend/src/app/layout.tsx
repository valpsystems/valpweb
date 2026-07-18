import type { Metadata } from 'next';
import type { ReactNode } from 'react';
import './globals.css';
import { branding } from '@/config/branding';
import { SiteHeader } from '@/components/SiteHeader';
import { SiteFooter } from '@/components/SiteFooter';

export const metadata: Metadata = {
  title: branding.companyName,
  description: 'Enterprise cloud engineering and platform services.',
  icons: {
    icon: branding.faviconPath,
    apple: branding.appleTouchIconPath,
  },
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-slate-950 text-slate-100">
        <div className="flex min-h-screen flex-col">
          <SiteHeader />
          <div className="flex-1">{children}</div>
          <SiteFooter />
        </div>
      </body>
    </html>
  );
}
