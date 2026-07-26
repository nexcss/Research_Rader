import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';

type Stats = {
  total_papers: number;
  summarized: number;
  this_week: number;
  system_status: string;
  monthly_tokens: number;
};

export default function Dashboard() {
  const [stats, setStats] = useState<Stats | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetch('http://localhost:8000/api/stats')
      .then(res => {
        if (!res.ok) {
          throw new Error(`HTTP error! status: ${res.status}`);
        }
        return res.json();
      })
      .then(data => setStats(data))
      .catch(err => {
        console.error(err);
        setError(err.message || 'Failed to fetch core data');
      });
  }, []);

  if (error) {
    return (
      <div className="p-8 space-y-4">
        <div className="bg-red-100 neo-border-thick border-red-500 p-6 text-red-700">
          <h3 className="text-xl font-black uppercase mb-2">Connection Error</h3>
          <p className="font-label-sm uppercase">Failed to connect to the backend server.</p>
          <p className="font-body-md mt-2 text-[12px] opacity-70">Error: {error}</p>
          <p className="font-body-md mt-4 text-[13px]">
            Please ensure that the FastAPI backend server is running at <code className="bg-white/50 px-1 py-0.5">http://localhost:8000</code>.
            You can start it by running:
            <code className="block bg-black text-white p-3 mt-2 font-mono text-[12px]">uvicorn api.server:app --reload --port 8000</code>
          </p>
        </div>
      </div>
    );
  }

  if (!stats) return <div className="p-8 font-label-sm uppercase">Loading Core Data...</div>;

  const tokenQuotaPercent = Math.min(Math.round((stats.monthly_tokens / 100000) * 100), 100);

  return (
    <>
      <div className="flex justify-between items-end border-b-4 border-black pb-4">
        <h2 className="font-headline-lg text-[72px] font-black uppercase leading-none">SYSTEM.OVERVIEW</h2>
        <span className="font-label-sm">v4.2.0</span>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        <div className="bg-white neo-border-thick neo-shadow-lg p-6 flex flex-col gap-2 hover:-translate-y-1 hover:-translate-x-1 hover:shadow-[10px_10px_0px_0px_#000000] transition-all">
          <span className="font-label-sm uppercase opacity-60">Total Papers</span>
          <span className="text-[64px] font-black leading-none">{stats.total_papers}</span>
          <div className="flex items-center gap-1 mt-auto font-label-sm opacity-70">
            <span className="material-symbols-outlined text-[14px]">trending_up</span>
            +12% vs last month
          </div>
        </div>
        <div className="bg-white neo-border-thick neo-shadow-lg p-6 flex flex-col gap-2 hover:-translate-y-1 hover:-translate-x-1 hover:shadow-[10px_10px_0px_0px_#000000] transition-all">
          <span className="font-label-sm uppercase opacity-60">Summarized</span>
          <span className="text-[64px] font-black leading-none">{stats.summarized}</span>
          <div className="flex items-center gap-1 mt-auto font-label-sm opacity-70">
            <span className="material-symbols-outlined text-[14px]">bar_chart</span>
            7.5 Ratio
          </div>
        </div>
        <div className="bg-white neo-border-thick neo-shadow-lg p-6 flex flex-col gap-2 hover:-translate-y-1 hover:-translate-x-1 hover:shadow-[10px_10px_0px_0px_#000000] transition-all">
          <span className="font-label-sm uppercase opacity-60">This Week</span>
          <span className="text-[64px] font-black leading-none">{stats.this_week}</span>
          <div className="flex items-center gap-1 mt-auto font-label-sm opacity-70">
            <span className="material-symbols-outlined text-[14px]">schedule</span>
            Awaiting feed
          </div>
        </div>
        <div className="bg-primary text-white neo-border-thick neo-shadow-lg p-6 flex flex-col items-center justify-center gap-2 hover:-translate-y-1 hover:-translate-x-1 hover:shadow-[10px_10px_0px_0px_#000000] transition-all">
          <span className="font-label-sm uppercase opacity-60">System Health</span>
          <span className="material-symbols-outlined text-[80px]" style={{fontVariationSettings: "'FILL' 1"}}>check_circle</span>
          <span className="font-body-md font-black uppercase tracking-widest mt-2">{stats.system_status}</span>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-1 bg-white neo-border-thick neo-shadow-lg p-8 space-y-6">
          <div className="border-b-2 border-black pb-2">
            <h3 className="text-[24px] font-black uppercase">AI Usage This Month</h3>
          </div>
          <div className="space-y-2">
            <div className="flex justify-between font-black uppercase text-[14px]">
              <span>Token Quota (100k)</span><span>{tokenQuotaPercent}%</span>
            </div>
            <div className="w-full h-8 neo-border-thin bg-white overflow-hidden">
              <div className="bg-black h-full" style={{width: `${tokenQuotaPercent}%`}}></div>
            </div>
            <p className="font-label-sm text-[10px] mt-1 opacity-70">{stats.monthly_tokens.toLocaleString()} tokens used</p>
          </div>
          <p className="font-label-sm opacity-60 text-[11px] leading-relaxed">Next reset in 12 days. System performance optimized for current load capacity.</p>
        </div>

        <div className="lg:col-span-2 bg-white neo-border-thick neo-shadow-lg p-8 flex flex-col">
          <div className="border-b-2 border-black pb-2 mb-6 flex justify-between items-center">
            <h3 className="text-[24px] font-black uppercase">Paper Ingestion (14 Days)</h3>
            <span className="font-label-sm bg-black text-white px-2 py-1">REALTIME_LOG</span>
          </div>
          <div className="flex-grow flex items-end w-full">
            <svg className="w-full h-48 overflow-visible" preserveAspectRatio="none" viewBox="0 0 700 200">
              <path d="M 0 180 L 50 150 L 100 170 L 150 100 L 200 120 L 250 40 L 300 80 L 350 60 L 400 140 L 450 110 L 500 160 L 550 30 L 600 50 L 650 70 L 700 60" fill="none" stroke="black" strokeLinejoin="miter" strokeWidth="5"/>
            </svg>
          </div>
          <div className="grid grid-cols-7 text-center font-label-sm opacity-50 mt-2">
            {['MON','TUE','WED','THU','FRI','SAT','SUN'].map(d => <span key={d}>{d}</span>)}
          </div>
        </div>
      </div>

      <div className="relative overflow-hidden bg-black text-white neo-border-thick neo-shadow-lg flex flex-col items-center justify-center p-8 text-center gap-4">
        <span className="material-symbols-outlined text-[64px]" style={{fontVariationSettings: "'FILL' 1"}}>terminal</span>
        <h4 className="text-[32px] font-black uppercase">Core Processor Active</h4>
        <p className="max-w-xs font-body-md">The ResearchRadar neural core is scanning 4,200+ preprint servers globally. New data packets incoming in 04m 22s.</p>
        <Link
          to="/pipeline"
          className="mt-4 px-8 py-3 bg-white text-black font-black uppercase neo-border-thick neo-shadow-sm hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all block text-center"
        >
          View Logs
        </Link>
      </div>
    </>
  );
}

