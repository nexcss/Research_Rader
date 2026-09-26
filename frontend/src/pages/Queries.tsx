import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';

export default function Queries() {
  const navigate = useNavigate();
  const [queryParam, setQueryParam] = useState('');
  const [initializing, setInitializing] = useState(false);
  const [statusMsg, setStatusMsg] = useState<string | null>(null);
  const [savedQueries, setSavedQueries] = useState<any[]>([]);
  const [metrics, setMetrics] = useState<{ total_tracks?: number; daily_hits?: number; latency_ms?: number } | null>(null);
  const [sourcePriority, setSourcePriority] = useState('arXiv (Primary)');
  const [frequency, setFrequency] = useState('Daily');

  const fetchQueries = () => {
    fetch('http://localhost:8000/api/queries')
      .then(res => res.json())
      .then(data => {
        setSavedQueries(data.queries || []);
        if (data.metrics) {
          setMetrics(data.metrics);
        }
      })
      .catch(console.error);
  };

  useEffect(() => {
    fetchQueries();
  }, []);

  const handleInit = () => {
    if (!queryParam.trim()) {
      setStatusMsg("Please input a search parameter first.");
      return;
    }
    setInitializing(true);
    setStatusMsg("Initializing query pipeline...");

    fetch('http://localhost:8000/api/queries', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query_text: queryParam })
    })
      .then(res => res.json())
      .then(data => {
        setInitializing(false);
        if (data.status === 'ERROR') {
          setStatusMsg(data.message);
        } else {
          setStatusMsg("Engine tracking active!");
          setQueryParam('');
          fetchQueries();
        }
        setTimeout(() => setStatusMsg(null), 3000);
      })
      .catch(() => {
        setInitializing(false);
        setStatusMsg("Failed to initialize query engine.");
        setTimeout(() => setStatusMsg(null), 3000);
      });
  };

  const handleDelete = (id: number) => {
    fetch(`http://localhost:8000/api/queries/${id}`, { method: 'DELETE' })
      .then(res => res.json())
      .then(() => {
        fetchQueries();
      })
      .catch(console.error);
  };

  return (
    <div className="space-y-6">
      <div className="border-b-4 border-black pb-4">
        <h2 className="font-headline-lg text-[48px] font-black uppercase leading-none">Saved Queries</h2>
        <p className="font-label-sm opacity-60 uppercase mt-1">Advanced Monitoring & Neural Pipelines</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Configure Query */}
        <div className="lg:col-span-2 bg-white neo-border-thick neo-shadow-lg p-8 space-y-6">
          <div className="flex items-center gap-3 border-b-2 border-black pb-4">
            <span className="material-symbols-outlined text-[24px]">add_circle</span>
            <h3 className="font-black text-[22px] uppercase">Configure New Query</h3>
          </div>
          <div className="space-y-2">
            <label className="font-label-sm uppercase">Query Parameters</label>
            <input
              value={queryParam}
              onChange={e => setQueryParam(e.target.value)}
              placeholder="e.g. 'Multimodal Learning in Medical Imaging'"
              className="w-full p-4 neo-border-thin outline-none focus:neo-shadow-sm font-body-md"
            />
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="space-y-2">
              <label className="font-label-sm uppercase">Source Priority</label>
              <select 
                value={sourcePriority} 
                onChange={e => setSourcePriority(e.target.value)}
                className="w-full p-3 neo-border-thin outline-none bg-white font-body-md"
              >
                <option>arXiv (Primary)</option>
                <option>OpenReview</option>
                <option>GitHub</option>
                <option>BioRxiv</option>
              </select>
            </div>
            <div className="space-y-2">
              <label className="font-label-sm uppercase">Update Frequency</label>
              <select 
                value={frequency} 
                onChange={e => setFrequency(e.target.value)}
                className="w-full p-3 neo-border-thin outline-none bg-white font-body-md"
              >
                <option>Daily</option>
                <option>Hourly</option>
                <option>Weekly</option>
              </select>
            </div>
          </div>
          {statusMsg && (
            <div className="bg-yellow-100 neo-border-thick p-4 text-black font-label-sm uppercase flex items-center justify-between">
              <span>{statusMsg}</span>
              <button onClick={() => setStatusMsg(null)} className="font-black">×</button>
            </div>
          )}
          <button
            onClick={handleInit}
            disabled={initializing}
            className="w-full flex items-center justify-center gap-3 bg-black text-white font-black uppercase py-4 neo-border-thick neo-shadow-md hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all disabled:opacity-50"
          >
            <span className="material-symbols-outlined text-[18px]">rocket_launch</span>
            {initializing ? 'Initializing...' : 'Initialize Query Engine'}
          </button>
        </div>

        {/* Stats Sidebar */}
        <div className="bg-surface-container-high neo-border-thick neo-shadow-md p-6 space-y-4 text-black">
          <h3 className="font-label-sm uppercase font-black border-b-2 border-black pb-2">Query Statistics</h3>
          <div className="flex justify-between items-center py-2 border-b border-black/20">
            <span className="font-body-md opacity-70">Total Tracks</span>
            <span className="font-black">{savedQueries.length} Active</span>
          </div>
          <div className="flex justify-between items-center py-2 border-b border-black/20">
            <span className="font-body-md opacity-70">Daily Hits</span>
            <span className="font-black">{metrics ? `${metrics.daily_hits} Matches` : '0'}</span>
          </div>
          <div className="flex justify-between items-center py-2 border-b border-black/20">
            <span className="font-body-md opacity-70">Latency</span>
            <span className="font-black">{metrics ? `${metrics.latency_ms}ms` : '--'}</span>
          </div>
        </div>
      </div>

      {/* Saved Query Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 text-black">
        {savedQueries.map((q) => (
          <div key={q.id} className="bg-white neo-border-thick neo-shadow-md p-6 flex flex-col gap-3 hover:-translate-y-1 hover:-translate-x-1 hover:shadow-lg transition-all">
            <div className="flex items-center justify-between">
              <span className="font-label-sm bg-black text-white px-2 py-1">TRACKING</span>
              <button 
                onClick={() => handleDelete(q.id)}
                className="material-symbols-outlined text-[20px] hover:text-red-600 transition-colors"
              >
                delete
              </button>
            </div>
            <h3 className="font-black text-[20px] uppercase leading-tight">{q.query_text}</h3>
            <p className="font-body-md opacity-70 text-[12px] flex-grow">Created at {new Date(q.created_at).toLocaleDateString()}</p>
          </div>
        ))}

        {/* New Pipeline dashed card */}
        <div
          onClick={() => navigate('/pipeline')}
          className="border-4 border-dashed border-black p-6 flex flex-col items-center justify-center gap-3 hover:bg-secondary-container transition-all cursor-pointer min-h-[180px]"
        >
          <span className="material-symbols-outlined text-[40px]">manage_search</span>
          <span className="font-label-sm uppercase font-black">New Pipeline</span>
        </div>
      </div>
    </div>
  );
}
