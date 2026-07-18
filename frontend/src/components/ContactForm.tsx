"use client";

import { FormEvent, useState } from 'react';

interface ContactFormState {
  name: string;
  company: string;
  email: string;
  phone: string;
  subject: string;
  message: string;
}

const initialState: ContactFormState = {
  name: '',
  company: '',
  email: '',
  phone: '',
  subject: '',
  message: '',
};

export function ContactForm() {
  const [form, setForm] = useState<ContactFormState>(initialState);
  const [status, setStatus] = useState<'idle' | 'success' | 'error'>('idle');
  const [feedback, setFeedback] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleChange = (field: keyof ContactFormState, value: string) => {
    setForm((current) => ({ ...current, [field]: value }));
  };

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setIsSubmitting(true);
    setStatus('idle');
    setFeedback('');

    const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? 'http://localhost:8000';

    try {
      const response = await fetch(`${apiUrl}/api/contact`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name: form.name,
          company: form.company || undefined,
          email: form.email,
          phone: form.phone || undefined,
          subject: form.subject,
          message: form.message,
        }),
      });

      if (!response.ok) {
        throw new Error('Unable to submit your request right now.');
      }

      setStatus('success');
      setFeedback('Thanks! Your message has been received and our team will follow up soon.');
      setForm(initialState);
    } catch (error) {
      setStatus('error');
      setFeedback(error instanceof Error ? error.message : 'Something went wrong. Please try again.');
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="mt-10 grid gap-4 rounded-[1.5rem] border border-white/10 bg-slate-900/70 p-6 shadow-[0_20px_50px_-20px_rgba(6,182,212,0.35)] md:grid-cols-2">
      <div className="md:col-span-2">
        <label className="mb-2 block text-sm text-slate-300" htmlFor="name">
          Name
        </label>
        <input
          id="name"
          required
          value={form.name}
          onChange={(event) => handleChange('name', event.target.value)}
          className="w-full rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3 text-slate-100 outline-none ring-0"
        />
      </div>

      <div>
        <label className="mb-2 block text-sm text-slate-300" htmlFor="email">
          Email
        </label>
        <input
          id="email"
          type="email"
          required
          value={form.email}
          onChange={(event) => handleChange('email', event.target.value)}
          className="w-full rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3 text-slate-100 outline-none ring-0"
        />
      </div>

      <div>
        <label className="mb-2 block text-sm text-slate-300" htmlFor="company">
          Company
        </label>
        <input
          id="company"
          value={form.company}
          onChange={(event) => handleChange('company', event.target.value)}
          className="w-full rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3 text-slate-100 outline-none ring-0"
        />
      </div>

      <div>
        <label className="mb-2 block text-sm text-slate-300" htmlFor="phone">
          Phone
        </label>
        <input
          id="phone"
          value={form.phone}
          onChange={(event) => handleChange('phone', event.target.value)}
          className="w-full rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3 text-slate-100 outline-none ring-0"
        />
      </div>

      <div className="md:col-span-2">
        <label className="mb-2 block text-sm text-slate-300" htmlFor="subject">
          Subject
        </label>
        <input
          id="subject"
          required
          value={form.subject}
          onChange={(event) => handleChange('subject', event.target.value)}
          className="w-full rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3 text-slate-100 outline-none ring-0"
        />
      </div>

      <div className="md:col-span-2">
        <label className="mb-2 block text-sm text-slate-300" htmlFor="message">
          Message
        </label>
        <textarea
          id="message"
          required
          rows={5}
          value={form.message}
          onChange={(event) => handleChange('message', event.target.value)}
          className="w-full rounded-2xl border border-white/10 bg-slate-950/70 px-4 py-3 text-slate-100 outline-none ring-0"
        />
      </div>

      <div className="md:col-span-2 flex flex-col gap-3">
        <button
          type="submit"
          disabled={isSubmitting}
          className="w-full rounded-2xl bg-gradient-to-r from-cyan-400 to-blue-500 px-4 py-3 font-semibold text-slate-950 transition hover:opacity-90 disabled:cursor-not-allowed disabled:opacity-70"
        >
          {isSubmitting ? 'Sending...' : 'Send message'}
        </button>

        {feedback ? (
          <p className={`rounded-2xl px-4 py-3 text-sm ${status === 'success' ? 'bg-emerald-500/10 text-emerald-300' : 'bg-rose-500/10 text-rose-300'}`}>
            {feedback}
          </p>
        ) : null}
      </div>
    </form>
  );
}
