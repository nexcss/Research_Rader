import React, { useEffect, useState } from 'react';

type RunRecord = { id: string; initiated: string; operation: string; papers: number; };

export default function Pipeline() {
  const [status, setStatus] = useState<any>(null);

  const [history, setHistory] = useState<RunRecord[]>([]);

  const [ingestRunId, setIngestRunId] = useState<string | null>(null);
  const [ingestProgress, setIngestProgress] = useState<number | null>(null);

  const [repairRunId, setRepairRunId] = useState<string | null>(null);
  const [repairProgress, setRepairProgress] = useState<number | null>(null);

  const [activeStatusText, setActiveStatusText] = useState<string | null>(null);
  const [lastRunResult, setLastRunResult] = useState<{
    type: string;
    success: boolean;
    timestamp: string;
    statusText: string;
  } | null>(null);

  const fetchHistory = () => {
    fetch('http://localhost:8000/api/pipeline/history')
      .then(res => res.json())
      .then(data => {
        if (data.history) {
          const parsed = data.history.map((log: any) => ({
            id: `#RUN-${log.id}`,
            initiated: new Date(log.run_at).toLocaleString(),
            operation: log.status,
            papers: (log.papers_found || 0) + (log.papers_updated || 0) + (log.papers_inserted || 0) + (log.papers_skipped || 0),
          }));
          setHistory(parsed);
        }
      })
      .catch(console.error);
  };

  useEffect(() => {
    fetch('http://localhost:8000/api/pipeline')
      .then(res => res.json())
      .then(data => setStatus(data))
      .catch(console.error);

    fetchHistory();
  }, []);

  useEffect(() => {
    let interval = setInterval(() => {
      if (ingestRunId) {
        fetch(`http://localhost:8000/api/pipeline/progress/${encodeURIComponent(ingestRunId)}`)
          .then(res => res.json())
          .then(data => {
            if (data.status === "Completed" || data.status?.startsWith("Failed")) {
              setLastRunResult({
                type: "Ingestion Sequence",
                success: data.status === "Completed",
                timestamp: new Date().toLocaleString(),
                statusText: data.status
              });
              setIngestRunId(null);
              setIngestProgress(null);
              setActiveStatusText(null);
              fetchHistory();
            } else {
              setIngestProgress(data.progress);
              setActiveStatusText(data.status);
            }
          }).catch(console.error);
      }
      if (repairRunId) {
        fetch(`http://localhost:8000/api/pipeline/progress/${encodeURIComponent(repairRunId)}`)
          .then(res => res.json())
          .then(data => {
            if (data.status === "Completed" || data.status?.startsWith("Failed")) {
              setLastRunResult({
                type: "Repair Sequence",
                success: data.status === "Completed",
                timestamp: new Date().toLocaleString(),
                statusText: data.status
              });
              setRepairRunId(null);
              setRepairProgress(null);
              setActiveStatusText(null);
              fetchHistory();
            } else {
              setRepairProgress(data.progress);
              setActiveStatusText(data.status);
            }
          }).catch(console.error);
      }
    }, 1000);
    return () => clearInterval(interval);
  }, [ingestRunId, repairRunId]);

  const runIngestion = () => {
    fetch('http://localhost:8000/api/pipeline/run', { method: 'POST' })
      .then(async res => {
        const data = await res.json();
        if (res.status === 409) {
          setLastRunResult({
            type: "Ingestion Sequence",
            success: false,
            timestamp: new Date().toLocaleString(),
            statusText: data.message || "A pipeline sequence is already running"
          });
          return;
        }
        const id = data.run_id;
        setIngestRunId(id);
        setIngestProgress(0);
        setActiveStatusText('Starting Ingestion...');
        fetchHistory();
      })
      .catch(console.error);
  };

  const runRepair = () => {
    fetch('http://localhost:8000/api/pipeline/repair', { method: 'POST' })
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
        const id = data.run_id;
        setRepairRunId(id);
        setRepairProgress(0);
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
        <div className="bg-white neo-border-thick neo-shadow-lg p-8 space-y-4">
          <div className="flex items-start justify-between">
            <div>
              <span className="material-symbols-outlined text-[32px]">cloud_download</span>
              <span className="font-label-sm ml-2 bg-black text-white px-2 py-1">SYSTEM_01</span>
            </div>
          </div>
          <h3 className="font-black text-[28px] uppercase">Run Ingestion</h3>
          <p className="font-body-md opacity-70">Trigger a full fetch from ArXiv, BioRxiv, and internal storage. Syncs latest metadata and downloads PDFs for vectorization.</p>
          {ingestProgress !== null ? (
            <div className="w-full bg-secondary-container neo-border-thick h-14 relative overflow-hidden">
              <div className="bg-black h-full absolute left-0 top-0 transition-all duration-1000" style={{ width: `${ingestProgress}%` }}></div>
              <div className="absolute inset-0 flex items-center justify-center font-black uppercase text-white mix-blend-difference">
                {ingestProgress}% - Executing...
              </div>
            </div>
          ) : (
            <button
              onClick={runIngestion}
              className="w-full flex items-center justify-center gap-3 bg-black text-white font-black uppercase py-4 neo-border-thick neo-shadow-md hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all"
            >
              <span className="material-symbols-outlined text-[18px]">play_arrow</span>
              Execute Sequence
            </button>
          )}
        </div>

        <div className="bg-white neo-border-thick neo-shadow-lg p-8 space-y-4">
          <div>
            <span className="material-symbols-outlined text-[32px]">auto_fix_high</span>
          </div>
          <h3 className="font-black text-[28px] uppercase">Repair Summaries</h3>
          <p className="font-body-md opacity-70">Identify and re-generate malformed or hallucinated summaries. Uses GPT-4o for validation of existing indices.</p>
          {repairProgress !== null ? (
            <div className="w-full bg-secondary-container neo-border-thick h-14 relative overflow-hidden">
              <div className="bg-white h-full absolute left-0 top-0 transition-all duration-1000 border-r-4 border-black" style={{ width: `${repairProgress}%` }}></div>
              <div className="absolute inset-0 flex items-center justify-center font-black uppercase mix-blend-difference text-white">
                {repairProgress}% - Repairing...
              </div>
            </div>
          ) : (
            <button
              onClick={runRepair}
              className="w-full flex items-center justify-center gap-3 bg-white text-black font-black uppercase py-4 neo-border-thick neo-shadow-md hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all"
            >
              <span className="material-symbols-outlined text-[18px]">build</span>
              Start Repair
            </button>
          )}
        </div>
      </div>

      {/* Live Stream Ticker - Only visible during active run */}
      {activeStatusText && (
        <div className="bg-black text-white neo-border-thick p-4 overflow-hidden">
          <span className="font-label-sm opacity-50 mr-4">LIVE PIPELINE STREAM:</span>
          <span className="font-label-sm font-black uppercase">{activeStatusText}</span>
        </div>
      )}

      {/* Last Execution Sequence Result Status Banner */}
      {lastRunResult && (
        <div className={`neo-border-thick p-4 flex items-center justify-between font-black uppercase ${lastRunResult.success ? 'bg-green-300 text-black' : 'bg-red-400 text-white'
          }`}>
          <div className="flex items-center gap-3">
            <span className="material-symbols-outlined text-[24px]">
              {lastRunResult.success ? 'check_circle' : 'error'}
            </span>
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
      <div className="bg-white neo-border-thick neo-shadow-md">
        <div className="p-6 border-b-2 border-black">
          <h3 className="font-black text-[22px] uppercase">Run History</h3>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b-2 border-black">
                {['Sequence ID', 'Initiated', 'Operation', 'Papers'].map(h => (
                  <th key={h} className="p-4 text-left font-label-sm uppercase opacity-60">{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {history.map((row, i) => (
                <tr key={i} className="border-b border-black/20 hover:bg-secondary-container transition-colors">
                  <td className="p-4 font-black font-label-sm">{row.id}</td>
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
