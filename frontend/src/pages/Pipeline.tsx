import React, { useEffect, useState } from 'react';
import { API_BASE } from '../config';

type RunRecord = { id: string; type: string; query: string; initiated: string; operation: string; papers: number; };

export default function Pipeline() {
  const [history, setHistory] = useState<RunRecord[]>([]);
  const [runType, setRunType] = useState<'NORMAL' | 'TOPIC'>('NORMAL');
  const [topicQuery, setTopicQuery] = useState('');
  const [activeRunId, setActiveRunId] = useState<string | null>(null);
  const [activeProgress, setActiveProgress] = useState<number | null>(null);
  const [activeStatusText, setActiveStatusText] = useState<string | null>(null);
  const [lastRunResult, setLastRunResult] = useState<{
    type: string;
    success: boolean;
    timestamp: string;
    statusText: string;
  } | null>(null);

  const fetchHistory = () => {
    fetch(`${API_BASE}/api/pipeline/history`)
      .then(res => res.json())
      .then(data => {
        if (data.history) {
          const parsed = data.history.map((log: any) => ({
            id: log.run_id || `#RUN-${log.id}`,
            type: log.run_type || 'NORMAL',
            query: log.query_text || '-',
            initiated: new Date(log.run_at).toLocaleString(),
            operation: log.status,
            papers: (log.papers_inserted || 0) + (log.papers_updated || 0) + (log.papers_skipped || 0),
          }));
          setHistory(parsed);
        }
      })
      .catch(console.error);
  };

  useEffect(() => {
    fetchHistory();
  }, []);

  useEffect(() => {
    if (!activeRunId) return;
    const interval = setInterval(() => {
      fetch(`${API_BASE}/api/pipeline/progress/${encodeURIComponent(activeRunId)}`)
        .then(res => res.json())
        .then(data => {
          if (data.status === "Completed" || data.status?.startsWith("Failed")) {
            setLastRunResult({
              type: "Pipeline Sequence",
              success: data.status === "Completed",
              timestamp: new Date().toLocaleString(),
              statusText: data.status
            });
            setActiveRunId(null);
            setActiveProgress(null);
            setActiveStatusText(null);
            fetchHistory();
          } else {
            setActiveProgress(data.progress);
            setActiveStatusText(data.status);
          }
        }).catch(console.error);
    }, 1000);
    return () => clearInterval(interval);
  }, [activeRunId]);

  const startPipelineRun = (e: React.FormEvent) => {
    e.preventDefault();
    if (runType === 'TOPIC' && !topicQuery.trim()) return;

    fetch(`${API_BASE}/api/pipeline/run`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        run_type: runType,
        query: runType === 'TOPIC' ? topicQuery.trim() : ''
      })
    })
      .then(async res => {
        const data = await res.json();
        if (res.status === 409) {
          setLastRunResult({
            type: "Pipeline Sequence",
            success: false,
            timestamp: new Date().toLocaleString(),
            statusText: data.message || "A pipeline sequence is already running"
          });
          return;
        }
        const id = data.run_id;
        setActiveRunId(id);
        setActiveProgress(0);
        setActiveStatusText(`Starting ${runType} Run...`);
        fetchHistory();
      })
      .catch(console.error);
  };

  const runRepair = () => {
    fetch(`${API_BASE}/api/pipeline/repair`, { method: 'POST' })
      .then(async res => {
        const data = await res.json();
        if (res.status === 409) {
          setLastRunResult({
            type: "Repair Sequence",
            success: false,
            timestamp: new Date().toLocaleString(),
            statusText: data.message || "A pipeline sequence is already running"
          });
          return;
        }
        setActiveRunId(data.run_id);
        setActiveProgress(0);
        setActiveStatusText('Starting Repair...');
        fetchHistory();
      })
      .catch(console.error);
  };

  return (
    <div className="space-y-6">
      <div className="border-b-4 border-black pb-4">
        <h2 className="font-headline-lg text-[48px] font-black uppercase leading-none">Pipeline Control</h2>
      </div>

      {/* Action Blocks */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-white neo-border-thick neo-shadow-lg p-8 space-y-4 text-black">
          <h3 className="font-black text-[28px] uppercase">Run Ingestion</h3>
          <p className="font-body-md opacity-70">Execute a search and paper ingestion sequence from arXiv.</p>

          <form onSubmit={startPipelineRun} className="space-y-4">
            <div className="space-y-2">
              <label className="font-label-sm font-black uppercase">Run Type</label>
              <div className="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  onClick={() => setRunType('NORMAL')}
                  className={`p-3 font-black uppercase neo-border-thick transition-all ${runType === 'NORMAL' ? 'bg-black text-white' : 'bg-white text-black'}`}
                >
                  Normal Run
                </button>
                <button
                  type="button"
                  onClick={() => setRunType('TOPIC')}
                  className={`p-3 font-black uppercase neo-border-thick transition-all ${runType === 'TOPIC' ? 'bg-black text-white' : 'bg-white text-black'}`}
                >
                  Topic Run
                </button>
              </div>
            </div>

            {runType === 'TOPIC' && (
              <div className="space-y-2">
                <label className="font-label-sm font-black uppercase">Topic Query</label>
                <input
                  type="text"
                  value={topicQuery}
                  onChange={e => setTopicQuery(e.target.value)}
                  placeholder="Enter topic search query..."
                  className="w-full p-3 neo-border-thick outline-none font-body-md bg-white text-black"
                />
              </div>
            )}

            {activeProgress !== null ? (
              <div className="w-full bg-secondary-container neo-border-thick h-14 relative overflow-hidden">
                <div className="bg-black h-full absolute left-0 top-0 transition-all duration-1000" style={{ width: `${activeProgress}%` }}></div>
                <div className="absolute inset-0 flex items-center justify-center font-black uppercase text-white mix-blend-difference">
                  {activeProgress}% - Executing...
                </div>
              </div>
            ) : (
              <button
                type="submit"
                className="w-full flex items-center justify-center gap-3 bg-black text-white font-black uppercase py-4 neo-border-thick neo-shadow-md hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all"
              >
                <span className="material-symbols-outlined text-[18px]">play_arrow</span>
                Execute Sequence
              </button>
            )}
          </form>
        </div>

        <div className="bg-white neo-border-thick neo-shadow-lg p-8 space-y-4 text-black">
          <h3 className="font-black text-[28px] uppercase">Repair Summaries</h3>
          <p className="font-body-md opacity-70">Identify and re-generate malformed or missing summaries.</p>
          <button
            onClick={runRepair}
            className="w-full flex items-center justify-center gap-3 bg-white text-black font-black uppercase py-4 neo-border-thick neo-shadow-md hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all"
          >
            <span className="material-symbols-outlined text-[18px]">build</span>
            Start Repair
          </button>
        </div>
      </div>

      {activeStatusText && (
        <div className="bg-black text-white neo-border-thick p-4 overflow-hidden">
          <span className="font-label-sm opacity-50 mr-4">LIVE PIPELINE STREAM:</span>
          <span className="font-label-sm font-black uppercase">{activeStatusText}</span>
        </div>
      )}

      {lastRunResult && (
        <div className={`neo-border-thick p-4 flex items-center justify-between font-black uppercase ${lastRunResult.success ? 'bg-green-300 text-black' : 'bg-red-400 text-white'}`}>
          <div className="flex items-center gap-3">
            <span className="font-label-sm text-[16px]">
              {lastRunResult.type} {lastRunResult.success ? 'COMPLETED SUCCESSFULLY' : `FAILED: ${lastRunResult.statusText}`}
            </span>
          </div>
          <span className="font-label-sm text-[13px] opacity-80">
            COMPLETED AT: {lastRunResult.timestamp}
          </span>
        </div>
      )}

      {/* Run History Table */}
      <div className="bg-white neo-border-thick neo-shadow-md text-black">
        <div className="p-6 border-b-2 border-black">
          <h3 className="font-black text-[22px] uppercase">Run History</h3>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b-2 border-black">
                {['Sequence ID', 'Type', 'Query', 'Initiated', 'Operation', 'Papers'].map(h => (
                  <th key={h} className="p-4 text-left font-label-sm uppercase opacity-60">{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {history.map((row, i) => (
                <tr key={i} className="border-b border-black/20 hover:bg-secondary-container transition-colors">
                  <td className="p-4 font-black font-label-sm">{row.id}</td>
                  <td className="p-4 font-black font-label-sm">{row.type}</td>
                  <td className="p-4 font-label-sm opacity-80 truncate max-w-[200px]">{row.query}</td>
                  <td className="p-4 font-label-sm opacity-70">{row.initiated}</td>
                  <td className="p-4 font-black font-label-sm">{row.operation}</td>
                  <td className="p-4 font-black font-label-sm text-blue-700">{row.papers.toLocaleString()}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
