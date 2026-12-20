import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { API_BASE } from '../config';

const NAV_LINKS = ['Dashboard', 'Papers', 'Pipeline', 'Ask AI'];
const NAV_PATHS: Record<string, string> = {
  Dashboard: '/dashboard', Papers: '/papers',
  Pipeline: '/pipeline', 'Ask AI': '/ask'
};

const FEATURES = [
  {
    icon: 'description',
    title: 'STRUCTURED SUMMARIES',
    body: 'Each paper keeps its abstract, PDF text, and summary separately so summaries can be regenerated without losing source content.'
  },
  {
    icon: 'forum',
    title: 'GROUNDED AI CHAT',
    body: 'Ask questions about a stored paper. Answers are grounded in its stored abstract, summary, and PDF text, with conversation history.'
  },
  {
    icon: 'sync_alt',
    title: 'RUN HISTORY',
    body: 'Every pipeline run is logged with its type, query, status, timing, and papers found, inserted, or skipped.'
  }
];

type Stats = {
  total_papers: number;
  summarized: number;
  this_week: number;
  monthly_tokens: number;
};

export default function LandingPage() {
  const [stats, setStats] = useState<Stats | null>(null);

  useEffect(() => {
    fetch(`${API_BASE}/api/stats`)
      .then(res => res.json())
      .then(data => setStats(data))
      .catch(() => {});
  }, []);

  const ticker = [
    { label: 'PAPERS_INDEXED', value: stats ? stats.total_papers.toLocaleString() : '—' },
    { label: 'PAPERS_SUMMARIZED', value: stats ? stats.summarized.toLocaleString() : '—' },
    { label: 'INGESTED_THIS_WEEK', value: stats ? stats.this_week.toLocaleString() : '—' },
    { label: 'MONTHLY_TOKENS', value: stats ? stats.monthly_tokens.toLocaleString() : '—' }
  ];

  return (
    <div className="min-h-screen bg-surface font-body-md">
      {/* Top Nav */}
      <header className="fixed top-0 w-full z-50 bg-surface border-b-4 border-black flex items-center justify-between px-8 py-4">
        <Link to="/" className="flex items-center gap-3">
          <span className="font-black text-[20px] tracking-tight">ResearchRadar</span>
        </Link>
        <nav className="hidden md:flex gap-1">
          {NAV_LINKS.map(l => (
            <Link key={l} to={NAV_PATHS[l]} className="px-3 py-1 font-label-sm uppercase neo-border-thin hover:bg-black hover:text-white transition-all">{l}</Link>
          ))}
        </nav>
      </header>

      <main className="pt-[72px]">
        {/* Hero */}
        <section className="border-b-4 border-black grid grid-cols-1 lg:grid-cols-2">
          <div className="p-12 lg:p-16 border-r-4 border-black flex flex-col justify-between min-h-[480px]">
            <span className="font-label-sm opacity-60">[ RESEARCH PAPER WORKSPACE ]</span>
            <div>
              <h1 className="text-[80px] lg:text-[96px] font-black leading-none tracking-tight mb-6">ResearchRadar</h1>
              <p className="font-body-lg max-w-md mb-8">Track, summarize, and query AI/ML research papers with a local library backed by SQLite and ChromaDB.</p>
              <Link to="/dashboard" className="inline-flex items-center gap-3 bg-black text-white font-black uppercase px-8 py-4 neo-border-thick neo-shadow-md hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all">
                Launch Dashboard <span className="material-symbols-outlined">arrow_forward</span>
              </Link>
            </div>
          </div>
          <div className="hidden lg:block bg-black text-white p-8 relative overflow-hidden">
            <div className="absolute inset-0 opacity-10" style={{backgroundImage: 'repeating-linear-gradient(0deg, #fff 0px, #fff 1px, transparent 1px, transparent 40px), repeating-linear-gradient(90deg, #fff 0px, #fff 1px, transparent 1px, transparent 40px)'}}></div>
            <div className="relative z-10 h-full flex flex-col justify-between">
              <div className="flex justify-between font-label-sm opacity-50">
                <span>CORPUS_STATS</span><span>LIVE_API</span>
              </div>
              <div className="grid grid-cols-2 gap-6">
                <div className="border border-white/30 p-6">
                  <span className="font-label-sm opacity-50 block mb-2">TOTAL_PAPERS</span>
                  <span className="text-[48px] font-black leading-none">{stats ? stats.total_papers.toLocaleString() : '—'}</span>
                </div>
                <div className="border border-white/30 p-6">
                  <span className="font-label-sm opacity-50 block mb-2">SUMMARIZED</span>
                  <span className="text-[48px] font-black leading-none">{stats ? stats.summarized.toLocaleString() : '—'}</span>
                </div>
                <div className="border border-white/30 p-6">
                  <span className="font-label-sm opacity-50 block mb-2">THIS_WEEK</span>
                  <span className="text-[48px] font-black leading-none">{stats ? stats.this_week.toLocaleString() : '—'}</span>
                </div>
                <div className="border border-white/30 p-6">
                  <span className="font-label-sm opacity-50 block mb-2">TOKENS_THIS_MONTH</span>
                  <span className="text-[48px] font-black leading-none">{stats ? stats.monthly_tokens.toLocaleString() : '—'}</span>
                </div>
              </div>
              <p className="font-label-sm opacity-50">EMBEDDINGS: all-MiniLM-L6-v2 &nbsp;|&nbsp; STORE: SQLite + ChromaDB</p>
            </div>
          </div>
        </section>

        {/* Pipeline Teaser */}
        <section className="border-b-4 border-black grid grid-cols-1 lg:grid-cols-2">
          <div className="p-12 flex flex-col gap-4">
            <div className="flex items-center gap-3">
              <span className="material-symbols-outlined text-[32px]">schema</span>
              <span className="font-label-sm bg-black text-white px-2 py-1">01 / PIPELINE</span>
            </div>
            <h2 className="text-[40px] font-black uppercase leading-tight">Pipeline</h2>
            <p className="font-body-md opacity-70 max-w-md">Run ingestion manually from the Pipeline tab. Choose a normal ingest or a topic search query, then follow progress and run history.</p>
            <Link to="/pipeline" className="self-start font-label-sm uppercase border-b-2 border-black hover:opacity-60 transition-opacity mt-2">Configure Pipeline →</Link>
          </div>
          <div className="border-l-4 border-black bg-black text-white p-8 flex flex-col gap-3">
            {['NORMAL RUN', 'TOPIC QUERY', 'REPAIR SUMMARIES'].map((t) => (
              <div key={t} className="px-4 py-2 font-label-sm border border-white hover:bg-white hover:text-black transition-all cursor-default">{t}</div>
            ))}
          </div>
        </section>

        {/* Feature Cards */}
        <section className="border-b-4 border-black grid grid-cols-1 md:grid-cols-3">
          {FEATURES.map((f, i) => (
            <div key={i} className={`p-10 flex flex-col gap-4 ${i < 2 ? 'border-r-4 border-black' : ''}`}>
              <div className="flex items-center gap-3">
                <span className="material-symbols-outlined text-[28px]">{f.icon}</span>
                <h3 className="font-label-sm uppercase font-black">{f.title}</h3>
              </div>
              <p className="font-body-md opacity-70">{f.body}</p>
            </div>
          ))}
        </section>

        {/* Stats Ticker */}
        <section className="border-b-4 border-black bg-black text-white">
          <div className="grid grid-cols-1 md:grid-cols-4 divide-y md:divide-y-0 md:divide-x divide-white/20">
            {ticker.map(s => (
              <div key={s.label} className="p-8 flex flex-col gap-2">
                <span className="font-label-sm opacity-50">{s.label}</span>
                <span className="text-[48px] font-black leading-none">{s.value}</span>
              </div>
            ))}
          </div>
        </section>

        {/* Methodology */}
        <section className="border-b-4 border-black grid grid-cols-1 lg:grid-cols-2">
          <div className="p-12 flex flex-col gap-6">
            <h2 className="text-[56px] font-black uppercase leading-tight">How It Works</h2>
            {[
              ['01 / VECTOR DEDUPLICATION', 'Papers are embedded with all-MiniLM-L6-v2 in ChromaDB. Near-duplicates are flagged using cosine similarity.'],
              ['02 / GROUNDED ANSWERS', 'Ask a paper uses the stored abstract, summary, and PDF text as context and preserves the conversation history.'],
              ['03 / LOCAL STORAGE', 'Papers, summaries, run logs, and audit entries live in a local SQLite database.']
            ].map(([h, b]) => (
              <div key={h} className="border-b-2 border-black pb-4">
                <h4 className="font-label-sm uppercase font-black mb-1">{h}</h4>
                <p className="font-body-md opacity-70">{b}</p>
              </div>
            ))}
          </div>
          <div className="border-l-4 border-black bg-secondary-container grid grid-cols-3 gap-1 p-4">
            {Array.from({length: 9}).map((_, i) => (
              <div key={i} className={`neo-border-thin aspect-square ${i % 3 === 0 ? 'bg-black' : 'bg-white'}`}></div>
            ))}
          </div>
        </section>

        {/* CTA */}
        <section className="border-b-4 border-black p-16 text-center">
          <h2 className="text-[64px] font-black uppercase leading-tight mb-4">Open The Dashboard</h2>
          <p className="font-body-lg opacity-70 mb-10">Browse your indexed papers, run the pipeline, or ask questions about a paper.</p>
          <div className="flex flex-wrap gap-4 justify-center">
            <Link to="/dashboard" className="bg-black text-white font-black uppercase px-10 py-4 neo-border-thick neo-shadow-md hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all">LAUNCH DASHBOARD</Link>
            <Link to="/pipeline" className="bg-white text-black font-black uppercase px-10 py-4 neo-border-thick neo-shadow-md hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all">OPEN PIPELINE</Link>
          </div>
        </section>

        {/* Footer */}
        <footer className="bg-black text-white border-t-4 border-black p-12">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <div>
              <h3 className="font-black text-[18px] uppercase mb-3">ResearchRadar</h3>
              <p className="font-body-md opacity-50 text-[14px] max-w-xs">A local research paper workspace: SQLite storage, ChromaDB embeddings, and grounded paper Q&amp;A.</p>
            </div>
            <div>
              <h4 className="font-label-sm uppercase mb-4 opacity-50">Pages</h4>
              <ul className="space-y-2 font-body-md text-[14px] opacity-70">
                {NAV_LINKS.map(l => <li key={l}><Link to={NAV_PATHS[l]} className="hover:opacity-100 transition-opacity">{l}</Link></li>)}
              </ul>
            </div>
          </div>
        </footer>
      </main>
    </div>
  );
}
