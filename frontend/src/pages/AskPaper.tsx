import React, { useState, useRef, useEffect } from 'react';
import { useLocation, useSearchParams } from 'react-router-dom';
import { API_BASE } from '../config';

type Message = { role: 'radar' | 'user'; text: string; ts: string; };

export default function AskPaper() {
  const location = useLocation();
  const [searchParams] = useSearchParams();
  const preselectedId = location.state?.arxivId || searchParams.get('arxiv_id');

  const [messages, setMessages] = useState<Message[]>([]);
  const [history, setHistory] = useState<{ role: 'user' | 'assistant'; content: string }[]>([]);
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);

  const [runs, setRuns] = useState<any[]>([]);
  const [selectedRunId, setSelectedRunId] = useState<string>('all');
  const [papers, setPapers] = useState<any[]>([]);
  const [selectedArxivId, setSelectedArxivId] = useState<string>('');
  const [selectedPaper, setSelectedPaper] = useState<any | null>(null);

  const bottomRef = useRef<HTMLDivElement>(null);

  // Fetch runs and papers
  useEffect(() => {
    fetch(`${API_BASE}/api/pipeline/history`)
      .then(res => res.json())
      .then(data => {
        const fetchedRuns = data.history || [];
        setRuns(fetchedRuns);
        if (fetchedRuns.length > 0) {
          // Default to most recent run
          setSelectedRunId(fetchedRuns[0].run_id || 'all');
        }
      })
      .catch(console.error);
  }, []);

  useEffect(() => {
    // Fetch papers filtered by selectedRunId
    const url = selectedRunId && selectedRunId !== 'all' 
      ? `${API_BASE}/api/papers?run_id=${encodeURIComponent(selectedRunId)}`
      : `${API_BASE}/api/papers`;

    fetch(url)
      .then(res => res.json())
      .then(data => {
        const fetchedPapers = data.papers || [];
        setPapers(fetchedPapers);
        const targetId = preselectedId || (fetchedPapers.length > 0 ? fetchedPapers[0].arxiv_id : '');
        if (targetId) {
          handleSelectPaper(targetId);
        } else {
          setSelectedArxivId('');
          setSelectedPaper(null);
          setMessages([]);
        }
      })
      .catch(console.error);
  }, [selectedRunId, preselectedId]);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const handleSelectPaper = async (arxivId: string) => {
    if (!arxivId) return;
    setSelectedArxivId(arxivId);
    setLoading(true);
    setMessages([]);
    setHistory([]);

    try {
      const detailRes = await fetch(`${API_BASE}/api/papers/${arxivId}`);
      const paperData = await detailRes.json();
      setSelectedPaper(paperData);

      const introRes = await fetch(`${API_BASE}/api/papers/${arxivId}/intro`, {
        method: 'POST'
      });
      const introData = await introRes.json();

      const tutorText = introData.answer || `Welcome! I can explain "${paperData.title}". What would you like to know?`;
      setMessages([
        {
          role: 'radar',
          text: tutorText,
          ts: new Date().toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit', second: '2-digit' })
        }
      ]);
      setHistory([
        { role: 'assistant', content: tutorText }
      ]);
    } catch (err) {
      console.error(err);
      setMessages([
        { role: 'radar', text: 'Could not load AI tutor intro. You can still ask questions below.', ts: '--:--:--' }
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleSend = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!query.trim() || !selectedArxivId) return;
    const currentQuery = query.trim();
    const userMsg: Message = {
      role: 'user',
      text: currentQuery,
      ts: new Date().toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit', second: '2-digit' })
    };
    setMessages(prev => [...prev, userMsg]);
    setQuery('');
    setLoading(true);

    const outgoingHistory = [...history];
    setHistory(prev => [...prev, { role: 'user', content: currentQuery }]);

    try {
      const res = await fetch(`${API_BASE}/api/ask`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          arxiv_id: selectedArxivId,
          query: currentQuery,
          history: outgoingHistory
        })
      });
      const data = await res.json();
      const answer = data.answer || 'Processing complete.';
      setMessages(prev => [
        ...prev,
        {
          role: 'radar',
          text: answer,
          ts: new Date().toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit', second: '2-digit' })
        }
      ]);
      setHistory(prev => [...prev, { role: 'assistant', content: answer }]);
    } catch {
      setMessages(prev => [
        ...prev,
        { role: 'radar', text: 'Connection error. Please verify backend is running.', ts: '--:--:--' }
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="border-b-4 border-black pb-4">
        <h2 className="font-headline-lg text-[48px] font-black uppercase leading-none">Ask a Paper</h2>
        <p className="font-label-sm opacity-60 uppercase mt-1">Plain-language paper tutor & interactive Q&A</p>
      </div>

      {/* Run Selector & Paper Selector */}
      <div className="bg-white neo-border-thick neo-shadow-md p-6 space-y-4 text-black">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="space-y-2">
            <label className="font-label-sm font-black uppercase opacity-70 block">Select Pipeline Run Filter</label>
            <select
              value={selectedRunId}
              onChange={e => setSelectedRunId(e.target.value)}
              className="w-full p-3 neo-border-thick outline-none font-body-md bg-white text-black cursor-pointer"
            >
              <option value="all">All Papers</option>
              {runs.map(r => (
                <option key={r.run_id || r.id} value={r.run_id || r.id}>
                  {r.run_type || 'NORMAL'} — {r.query_text || 'Default Search'} ({new Date(r.run_at).toLocaleString()})
                </option>
              ))}
            </select>
          </div>

          <div className="space-y-2">
            <label className="font-label-sm font-black uppercase opacity-70 block">Select Ingested Paper</label>
            <select
              value={selectedArxivId}
              onChange={e => handleSelectPaper(e.target.value)}
              className="w-full p-3 neo-border-thick outline-none font-body-md bg-white text-black cursor-pointer"
              disabled={papers.length === 0}
            >
              {papers.length === 0 ? (
                <option value="">No papers in this run</option>
              ) : (
                papers.map(p => (
                  <option key={p.arxiv_id} value={p.arxiv_id}>{p.title}</option>
                ))
              )}
            </select>
          </div>
        </div>
      </div>

      {/* Main Grid: Chat & Reference Sidebar / Run History */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 flex flex-col bg-white neo-border-thick neo-shadow-md min-h-[520px]">
          <div className="p-4 border-b-2 border-black bg-secondary-container flex items-center justify-between text-black">
            <div className="flex items-center gap-2">
              <span className="material-symbols-outlined text-[20px]">school</span>
              <span className="font-label-sm font-black uppercase">AI Tutor Mode: {selectedPaper?.title || "No Paper Selected"}</span>
            </div>
          </div>

          <div className="flex-grow p-6 space-y-4 overflow-y-auto max-h-[480px]">
            {messages.map((m, i) => (
              <div key={i} className={`flex flex-col gap-1 ${m.role === 'user' ? 'items-end' : 'items-start'}`}>
                {m.role === 'radar' ? (
                  <div className="bg-surface-container-high neo-border-thin p-5 max-w-[90%] text-black space-y-2">
                    <p className="font-body-md whitespace-pre-wrap leading-relaxed">{m.text}</p>
                    <span className="font-label-sm opacity-40 mt-1 block">TUTOR-AI // {m.ts}</span>
                  </div>
                ) : (
                  <div className="bg-black text-white neo-border-thin p-4 max-w-[90%]">
                    <p className="font-body-md italic">&ldquo;{m.text}&rdquo;</p>
                    <span className="font-label-sm opacity-40 mt-1 block text-right">STUDENT // {m.ts}</span>
                  </div>
                )}
              </div>
            ))}
            {loading && (
              <div className="flex items-center gap-2 font-label-sm opacity-60 text-black p-2">
                <span className="material-symbols-outlined text-[18px] animate-spin">progress_activity</span>
                <span>Tutor is thinking...</span>
              </div>
            )}
            <div ref={bottomRef} />
          </div>

          <div className="border-t-4 border-black">
            <form onSubmit={handleSend} className="flex">
              <input
                type="text"
                value={query}
                onChange={e => setQuery(e.target.value)}
                placeholder="Ask your tutor any question about this paper..."
                disabled={!selectedArxivId || loading}
                className="flex-grow p-4 outline-none font-body-md bg-white text-black disabled:bg-gray-100"
              />
              <button
                type="submit"
                disabled={!selectedArxivId || !query.trim() || loading}
                className="bg-black text-white px-6 font-label-sm uppercase flex items-center gap-2 hover:bg-gray-800 transition-colors disabled:opacity-50"
              >
                Ask <span className="material-symbols-outlined text-[18px]">send</span>
              </button>
            </form>
          </div>
        </div>

        {/* Reference Panel & Run History Panel */}
        <div className="space-y-6 text-black">
          <div className="bg-white neo-border-thick neo-shadow-md p-6 space-y-4">
            <div className="border-b-2 border-black pb-2 flex justify-between items-center">
              <h3 className="font-label-sm uppercase font-black">Paper Reference</h3>
              {selectedPaper?.arxiv_id && (
                <span className="font-label-sm bg-black text-white px-2 py-0.5">#{selectedPaper.arxiv_id}</span>
              )}
            </div>

            <div>
              <span className="font-label-sm opacity-50">TITLE</span>
              <h4 className="font-black text-[16px] uppercase mt-1 leading-snug">{selectedPaper?.title || "No Paper Selected"}</h4>
            </div>

            <div>
              <span className="font-label-sm opacity-50">AUTHORS</span>
              <p className="font-body-md text-[13px] mt-1 font-bold">{selectedPaper?.authors || "Unknown"}</p>
            </div>

            {selectedPaper?.abstract && (
              <div>
                <span className="font-label-sm opacity-50">ABSTRACT</span>
                <p className="font-body-md text-[12px] opacity-70 mt-1 max-h-[160px] overflow-y-auto leading-relaxed border-l-2 border-black/30 pl-2">
                  {selectedPaper.abstract}
                </p>
              </div>
            )}
          </div>

          {/* Run History Panel */}
          <div className="bg-white neo-border-thick neo-shadow-md p-6 space-y-3">
            <h3 className="font-label-sm uppercase font-black border-b-2 border-black pb-2">Run History & Counts</h3>
            <div className="space-y-2 max-h-[220px] overflow-y-auto">
              {runs.map((r, i) => (
                <div key={i} className="p-3 neo-border-thin text-xs space-y-1 bg-secondary-container">
                  <div className="flex justify-between font-black uppercase">
                    <span>{r.run_type || 'NORMAL'}</span>
                    <span className="text-blue-700">Papers: {(r.papers_inserted || 0) + (r.papers_updated || 0)}</span>
                  </div>
                  <p className="opacity-70 truncate">{r.query_text || 'Default Search'}</p>
                  <p className="opacity-50 text-[10px]">{new Date(r.run_at).toLocaleString()}</p>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
