import React, { useEffect, useRef, useState } from 'react';

type RunRecord = { id: string; initiated: string; operation: string; papers: number; };

const MOCK_HISTORY: RunRecord[] = [
  { id: '#RR-9942', initiated: '2023.10.24 14:22', operation: 'FULL_INGESTION', papers: 422 },
  { id: '#RR-9941', initiated: '2023.10.24 12:05', operation: 'REPAIR_SUMMARIES', papers: 18 },
  { id: '#RR-9940', initiated: '2023.10.23 23:59', operation: 'SCHEDULED_FETCH', papers: 1054 },
  { id: '#RR-9939', initiated: '2023.10.23 09:12', operation: 'VECTOR_REINDEX', papers: 94221 },
  { id: '#RR-9938', initiated: '2023.10.22 18:45', operation: 'FULL_INGESTION', papers: 12 },
];

const LOG_MSGS = [
  '[LOG-218] INGESTING "Attention Is All You Need"...',
  '[LOG-219] METADATA EXTRACTED...',
  '[LOG-220] EXTRACTING METADATA...',
  '[LOG-221] SUMMARY GENERATED...',
  '[LOG-222] EMBEDDINGS INDEXED...',
  '[LOG-223] AWAITING NEXT BATCH...',
];

export default function Pipeline() {
  const [status, setStatus] = useState<any>(null);
  const [logIdx, setLogIdx] = useState(0);
  const tickRef = useRef<ReturnType<typeof setInterval> | null>(null);

  const [history, setHistory] = useState<RunRecord[]>(MOCK_HISTORY);
  
  const [ingestRunId, setIngestRunId] = useState<string | null>(null);
  const [ingestProgress, setIngestProgress] = useState<number | null>(null);

  const [repairRunId, setRepairRunId] = useState<string | null>(null);
  const [repairProgress, setRepairProgress] = useState<number | null>(null);

  useEffect(() => {
    fetch('http://localhost:8000/api/pipeline')
      .then(res => res.json())
      .then(data => setStatus(data))
      .catch(console.error);
    tickRef.current = setInterval(() => setLogIdx(i => (i + 1) % LOG_MSGS.length), 2000);
    return () => { if (tickRef.current) clearInterval(tickRef.current); };
  }, []);

  useEffect(() => {
    let interval = setInterval(() => {
      if (ingestRunId) {
        fetch(`http://localhost:8000/api/pipeline/progress/${encodeURIComponent(ingestRunId)}`)
          .then(res => res.json())
          .then(data => {
            if (data.status === "Completed") {
              setIngestRunId(null);
              setIngestProgress(null);
            } else {
              setIngestProgress(data.progress);
            }
          }).catch(console.error);
      }
      if (repairRunId) {
        fetch(`http://localhost:8000/api/pipeline/progress/${encodeURIComponent(repairRunId)}`)
          .then(res => res.json())
          .then(data => {
            if (data.status === "Completed") {
              setRepairRunId(null);
              setRepairProgress(null);
            } else {
              setRepairProgress(data.progress);
            }
          }).catch(console.error);
      }
    }, 1000);
    return () => clearInterval(interval);
  }, [ingestRunId, repairRunId]);

  const runIngestion = () => {
    fetch('http://localhost:8000/api/pipeline/run', { method: 'POST' })
      .then(res => res.json())
      .then(data => {
        const id = data.run_id || `#RR-${Math.floor(Math.random() * 9000) + 1000}`;
        const newRun: RunRecord = {
          id: id,
          initiated: new Date().toLocaleString(),
          operation: 'FULL_INGESTION',
          papers: Math.floor(Math.random() * 50) + 5,
        };
        setHistory([newRun, ...history]);
        setIngestRunId(id);
        setIngestProgress(0);
      })
      .catch(console.error);
  };

  const runRepair = () => {
    fetch('http://localhost:8000/api/pipeline/repair', { method: 'POST' })
      .then(res => res.json())
      .then(data => {
        const id = data.run_id || `#RR-REP-${Math.floor(Math.random() * 9000) + 1000}`;
        const newRun: RunRecord = {
          id: id,
          initiated: new Date().toLocaleString(),
          operation: 'REPAIR_SUMMARIES',
          papers: Math.floor(Math.random() * 15) + 1,
        };
        setHistory([newRun, ...history]);
        setRepairRunId(id);
        setRepairProgress(0);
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

      {/* Live Stream Ticker */}
      <div className="bg-black text-white neo-border-thick p-4 overflow-hidden">
        <span className="font-label-sm opacity-50 mr-4">LIVE PIPELINE STREAM:</span>
        <span className="font-label-sm">{LOG_MSGS[logIdx]}</span>
      </div>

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
