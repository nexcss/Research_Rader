import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';

const NAV_LINKS = ['Dashboard', 'Papers', 'Pipeline', 'Ask AI', 'Queries'];
const NAV_PATHS: Record<string, string> = {
  Dashboard: '/dashboard', Papers: '/papers',
  Pipeline: '/pipeline', 'Ask AI': '/ask', Queries: '/queries'
};

const FEATURES = [
  {
    icon: 'description',
    title: 'STRUCTURED SUMMARIES',
    body: 'No more fluff. Get methodology, results, and limitations in a standardized terminal-ready format.',
    lines: ['> PARSING_METRICS...', '> SOTA_COMPARISON: POSITIVE', '> COMPUTE_EFFICIENCY: HIGH']
  },
  {
    icon: 'forum',
    title: 'GROUNDED AI CHAT',
    body: 'Interrogate your library. Answers are directly linked to specific paper coordinates, ensuring 0% hallucination.',
    demo: { q: 'Explain Eq. 4?', a: 'Equation 4 defines the Attention mechanism... [Ref: Vaswani et al.]' }
  },
  {
    icon: 'sync_alt',
    title: 'REVISION TRACKING',
    body: 'Monitor paper updates, errata, and version deltas. Stay ahead of the peer-review cycle with delta alerts.',
    alert: 'CRITICAL_UPDATE: v2.01'
  }
];

export default function LandingPage() {
  const [stats, setStats] = useState<any>(null);

  useEffect(() => {
    fetch('http://localhost:8000/api/stats')
      .then(res => res.json())
      .then(data => setStats(data))
      .catch(() => {});
  }, []);

  return (
    <div className="min-h-screen bg-surface font-body-md">
      {/* Top Nav */}
      <header className="fixed top-0 w-full z-50 bg-surface border-b-4 border-black flex items-center justify-between px-8 py-4">
        <Link to="/" className="flex items-center gap-3">
          <span className="font-black text-[20px] tracking-tight">ResearchRadar</span>
          <span className="font-label-sm bg-black text-white px-2 py-1">ALPHA V.01</span>
        </Link>
        <nav className="hidden md:flex gap-1">
          {NAV_LINKS.map(l => (
            <Link key={l} to={NAV_PATHS[l]} className="px-3 py-1 font-label-sm uppercase neo-border-thin hover:bg-black hover:text-white transition-all">{l}</Link>
          ))}
        </nav>
        <div className="flex items-center gap-4">
          <button className="material-symbols-outlined p-2 hover:bg-secondary-container transition-colors">notifications</button>
          <button className="material-symbols-outlined p-2 hover:bg-secondary-container transition-colors">settings</button>
          <button className="material-symbols-outlined p-2 neo-border-thin hover:bg-black hover:text-white transition-all">account_circle</button>
        </div>
      </header>

      <main className="pt-[72px]">
        {/* Hero */}
        <section className="border-b-4 border-black grid grid-cols-1 lg:grid-cols-2">
          <div className="p-12 lg:p-16 border-r-4 border-black flex flex-col justify-between min-h-[480px]">
            <span className="font-label-sm opacity-60">[ SYSTEM_LOG: BOOT_SEQUENCE_COMPLETE ]</span>
            <div>
              <h1 className="text-[80px] lg:text-[96px] font-black leading-none tracking-tight mb-6">ResearchRadar</h1>
              <p className="font-body-lg max-w-md mb-8">Sovereign intelligence for AI/ML research. Track, summarize, and query the bleeding edge of innovation with neo-brutalist precision.</p>
              <Link to="/dashboard" className="inline-flex items-center gap-3 bg-black text-white font-black uppercase px-8 py-4 neo-border-thick neo-shadow-md hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all">
                Launch Dashboard <span className="material-symbols-outlined">arrow_forward</span>
              </Link>
            </div>
          </div>
          <div className="hidden lg:block bg-black text-white p-8 relative overflow-hidden">
            <div className="absolute inset-0 opacity-10" style={{backgroundImage: 'repeating-linear-gradient(0deg, #fff 0px, #fff 1px, transparent 1px, transparent 40px), repeating-linear-gradient(90deg, #fff 0px, #fff 1px, transparent 1px, transparent 40px)'}}></div>
            <div className="relative z-10 h-full flex flex-col justify-between">
              <div className="flex justify-between font-label-sm opacity-50">
                <span>DATA_STREAM // PEER_23</span><span>NEURAL_LINK // ACTIVE</span>
              </div>
              <div className="text-center">
                <p className="font-label-sm mb-2">[ REAL_TIME_LATENT_SPACE_VISUALIZATION ]</p>
                <div className="inline-grid grid-cols-6 gap-1">
                  {Array.from({length: 36}).map((_, i) => (
                    <div key={i} className="w-8 h-8 border border-white opacity-20 hover:opacity-80 transition-all cursor-default" style={{opacity: Math.random() * 0.8 + 0.1}}></div>
                  ))}
                </div>
              </div>
              <p className="font-label-sm opacity-50">COGNITIVE MAP V.4 &nbsp;|&nbsp; SYSTEM STATUS: ONLINE</p>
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
            <h2 className="text-[40px] font-black uppercase leading-tight">Scheduled Pipeline</h2>
            <p className="font-body-md opacity-70 max-w-md">Automated ingestion of ArXiv, OpenReview, and GitHub. Set your keywords, define your filters, and let the radar scan the horizon 24/7.</p>
            <Link to="/pipeline" className="self-start font-label-sm uppercase border-b-2 border-black hover:opacity-60 transition-opacity mt-2">Configure Pipeline →</Link>
          </div>
          <div className="border-l-4 border-black bg-black text-white p-8 flex flex-col gap-3">
            {['TRANSFORMERS', 'DIFFUSION', 'LLM_ARCH', 'STABLE_DIFFUSION'].map((t, i) => (
              <div key={t} className={`px-4 py-2 font-label-sm border border-white ${i < 3 ? 'opacity-100' : 'opacity-30'} hover:bg-white hover:text-black transition-all cursor-pointer`}>{t}</div>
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
              {f.lines && (
                <div className="font-label-sm space-y-1 bg-surface p-4 neo-border-thin">
                  {f.lines.map(l => <div key={l} className="opacity-70">{l}</div>)}
                </div>
              )}
              {f.demo && (
                <div className="space-y-2">
                  <div className="bg-black text-white font-label-sm px-3 py-2">{f.demo.q}</div>
                  <div className="neo-border-thin bg-white font-label-sm px-3 py-2 opacity-70">{f.demo.a}</div>
                </div>
              )}
              {f.alert && (
                <div className="bg-red-100 neo-border-thin border-red-500 font-label-sm px-3 py-2 text-red-700 flex justify-between">
                  <span>{f.alert}</span><span className="font-black">!</span>
                </div>
              )}
            </div>
          ))}
        </section>

        {/* Stats Ticker */}
        <section className="border-b-4 border-black bg-black text-white">
          <div className="grid grid-cols-1 md:grid-cols-4 divide-y md:divide-y-0 md:divide-x divide-white/20">
            {[
              { label: 'PAPERS_INDEXED', value: stats ? stats.total_papers.toLocaleString() : '47' },
              { label: 'PAPERS_SUMMARIZED', value: stats ? stats.summarized.toLocaleString() : '45' },
              { label: 'INGESTED_THIS_WEEK', value: stats ? stats.this_week.toLocaleString() : '22' }
            ].map(s => (
              <div key={s.label} className="p-8 flex flex-col gap-2">
                <span className="font-label-sm opacity-50">{s.label}</span>
                <span className="text-[48px] font-black leading-none">{s.value}</span>
              </div>
            ))}
            <div className="p-8 flex items-center justify-end">
              <div className="flex items-center gap-3 font-label-sm">
                <span className="w-3 h-3 bg-green-400"></span>
                <span>SYSTEM_LIVE_STATUS_OK</span>
              </div>
            </div>
          </div>
        </section>

        {/* Machine Methodology */}
        <section className="border-b-4 border-black grid grid-cols-1 lg:grid-cols-2">
          <div className="p-12 flex flex-col gap-6">
            <h2 className="text-[56px] font-black uppercase leading-tight">The Machine<br/>Methodology</h2>
            {[['01 / VECTOR SOVEREIGNTY', "We don't just store PDFs. We vector-map every semantic nuance, creating a high-dimensional atlas of human knowledge."],
              ['02 / ZERO HALLUCINATION', 'Every AI answer is grounded in coordinates from your actual papers. No fabrication. No drift.'],
              ['03 / SOVEREIGN DATA', 'Your library, your embeddings, your models. Run on-premise or in your private cloud.']].map(([h, b]) => (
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
          <h2 className="text-[64px] font-black uppercase leading-tight mb-4">Stop Reading.<br/>Start Knowing.</h2>
          <p className="font-body-lg opacity-70 mb-10">Join the researchers using Radar to dominate their fields.</p>
          <div className="flex flex-wrap gap-4 justify-center">
            <Link to="/dashboard" className="bg-black text-white font-black uppercase px-10 py-4 neo-border-thick neo-shadow-md hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all">ACCESS BETA</Link>
            <button className="bg-white text-black font-black uppercase px-10 py-4 neo-border-thick neo-shadow-md hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all">DOCUMENTATION</button>
          </div>
        </section>

        {/* Footer */}
        <footer className="bg-black text-white border-t-4 border-black p-12">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div>
              <h3 className="font-black text-[18px] uppercase mb-3">ResearchRadar</h3>
              <p className="font-body-md opacity-50 text-[14px] max-w-xs">The ultimate analytical shell for modern machine learning research. Designed for those who demand structural clarity in an era of chaos.</p>
              <div className="flex gap-4 mt-6 font-label-sm opacity-50">
                <button className="hover:opacity-100 transition-opacity">X</button>
                <button className="hover:opacity-100 transition-opacity">GH</button>
                <button className="hover:opacity-100 transition-opacity">IN</button>
              </div>
            </div>
            <div>
              <h4 className="font-label-sm uppercase mb-4 opacity-50">Platform</h4>
              <ul className="space-y-2 font-body-md text-[14px] opacity-70">
                {['Dashboard', 'API Reference', 'CLI Tooling', 'Security'].map(l => <li key={l}><Link to="/dashboard" className="hover:opacity-100 transition-opacity">{l}</Link></li>)}
              </ul>
            </div>
            <div>
              <h4 className="font-label-sm uppercase mb-4 opacity-50">Legal</h4>
              <ul className="space-y-2 font-body-md text-[14px] opacity-70">
                {['Privacy Policy', 'Terms of Service', 'Data Governance'].map(l => <li key={l}><button className="hover:opacity-100 transition-opacity">{l}</button></li>)}
              </ul>
            </div>
          </div>
        </footer>
      </main>
    </div>
  );
}
