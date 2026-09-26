import React, { useState, useRef, useEffect } from 'react';
import { useLocation, useSearchParams } from 'react-router-dom';

type Message = { role: 'radar' | 'user'; text: string; ts: string; };

export default function AskPaper() {
  const location = useLocation();
  const [searchParams] = useSearchParams();
  const preselectedId = location.state?.arxivId || searchParams.get('arxiv_id');

  const [messages, setMessages] = useState<Message[]>([]);
  const [history, setHistory] = useState<{ role: 'user' | 'assistant'; content: string }[]>([]);
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);
  
  const [papers, setPapers] = useState<any[]>([]);
  const [selectedArxivId, setSelectedArxivId] = useState<string>('');
  const [selectedPaper, setSelectedPaper] = useState<any | null>(null);

  // External arXiv Search State
  const [searchTopic, setSearchTopic] = useState('');
  const [searchingArxiv, setSearchingArxiv] = useState(false);
  const [searchResults, setSearchResults] = useState<any[]>([]);
  const [ingestingId, setIngestingId] = useState<string | null>(null);

  const bottomRef = useRef<HTMLDivElement>(null);

  const fetchStoredPapers = async () => {
    try {
      const res = await fetch('http://localhost:8000/api/papers');
      const data = await res.json();
      const fetchedPapers = data.papers || [];
      setPapers(fetchedPapers);
      return fetchedPapers;
    } catch (err) {
      console.error('Failed to load papers:', err);
      return [];
    }
  };

  useEffect(() => {
    fetchStoredPapers().then(fetched => {
      const targetId = preselectedId || (fetched.length > 0 ? fetched[0].arxiv_id : '');
      if (targetId) {
        handleSelectPaper(targetId);
      }
    });
  }, [preselectedId]);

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
      // 1. Fetch paper details
      const detailRes = await fetch(`http://localhost:8000/api/papers/${arxivId}`);
      const paperData = await detailRes.json();
      setSelectedPaper(paperData);

      // 2. Fetch unprompted tutor plain-language introduction
      const introRes = await fetch(`http://localhost:8000/api/papers/${arxivId}/intro`, {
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

  const handleSearchArxiv = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!searchTopic.trim()) return;
    setSearchingArxiv(true);
    setSearchResults([]);
    try {
      const res = await fetch('http://localhost:8000/api/arxiv/search', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: searchTopic.trim() })
      });
      const data = await res.json();
      setSearchResults(data.results || []);
    } catch (err) {
      console.error('arXiv search failed:', err);
    } finally {
      setSearchingArxiv(false);
    }
  };

  const handleIngestAndSelect = async (paper: any) => {
    setIngestingId(paper.arxiv_id);
    try {
      const res = await fetch('http://localhost:8000/api/arxiv/ingest', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(paper)
      });
      const data = await res.json();
      if (data.paper) {
        setSearchResults([]);
        setSearchTopic('');
        await fetchStoredPapers();
        await handleSelectPaper(data.paper.arxiv_id);
      }
    } catch (err) {
      console.error('Failed to ingest paper:', err);
    } finally {
      setIngestingId(null);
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
      const res = await fetch('http://localhost:8000/api/ask', {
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
      {/* Header */}
      <div className="border-b-4 border-black pb-4">
        <h2 className="font-headline-lg text-[48px] font-black uppercase leading-none">Ask a Paper</h2>
        <p className="font-label-sm opacity-60 uppercase mt-1">Plain-language paper tutor & interactive Q&A</p>
      </div>

      {/* Dual Selector: Pick Stored Paper OR Search arXiv */}
      <div className="bg-white neo-border-thick neo-shadow-md p-6 space-y-4 text-black">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* Mode A: Select Stored Paper */}
          <div className="space-y-2">
            <label className="font-label-sm font-black uppercase opacity-70 block">Option A: Select Ingested Paper</label>
            <select 
              value={selectedArxivId}
              onChange={e => handleSelectPaper(e.target.value)}
              className="w-full p-3 neo-border-thick outline-none font-body-md bg-white text-black cursor-pointer"
            >
              {papers.map(p => (
                <option key={p.arxiv_id} value={p.arxiv_id}>{p.title}</option>
              ))}
            </select>
          </div>

          {/* Mode B: Search & Ingest from arXiv */}
          <div className="space-y-2">
            <label className="font-label-sm font-black uppercase opacity-70 block">Option B: Find & Ingest New Paper from arXiv</label>
            <form onSubmit={handleSearchArxiv} className="flex gap-2">
              <input
                type="text"
                value={searchTopic}
                onChange={e => setSearchTopic(e.target.value)}
                placeholder="Type topic or paper title (e.g. LLM Reasoning)..."
                className="flex-grow p-3 neo-border-thick outline-none font-body-md bg-white text-black"
              />
              <button
                type="submit"
                disabled={searchingArxiv || !searchTopic.trim()}
                className="px-5 py-3 bg-black text-white font-label-sm uppercase neo-border-thick neo-shadow-sm hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all disabled:opacity-50 flex items-center gap-1"
              >
                <span className="material-symbols-outlined text-[18px]">search</span>
                {searchingArxiv ? 'Searching...' : 'Search'}
              </button>
            </form>
          </div>
        </div>

        {/* External arXiv Search Results Modal / List */}
        {searchResults.length > 0 && (
          <div className="mt-4 border-t-2 border-black pt-4 space-y-3">
            <div className="flex justify-between items-center">
              <span className="font-label-sm font-black uppercase text-blue-700">Found {searchResults.length} Match(es) on arXiv — Pick one to ingest & tutor:</span>
              <button onClick={() => setSearchResults([])} className="font-black text-[14px] hover:underline">Dismiss</button>
            </div>
            <div className="space-y-3 max-h-[260px] overflow-y-auto pr-2">
              {searchResults.map(p => (
                <div key={p.arxiv_id} className="neo-border-thin p-4 bg-secondary-container flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
                  <div className="space-y-1 max-w-[80%]">
                    <h4 className="font-black text-[15px] uppercase">{p.title}</h4>
                    <p className="font-body-md text-[12px] opacity-70">Authors: {p.authors}</p>
                    <p className="font-body-md text-[12px] line-clamp-2">{p.abstract}</p>
                  </div>
                  <button
                    onClick={() => handleIngestAndSelect(p)}
                    disabled={ingestingId === p.arxiv_id}
                    className="w-full md:w-auto px-4 py-2 bg-black text-white font-label-sm uppercase neo-border-thick hover:bg-gray-800 transition-colors whitespace-nowrap disabled:opacity-50"
                  >
                    {ingestingId === p.arxiv_id ? 'Ingesting...' : 'Ingest & Select'}
                  </button>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>

      {/* Main Grid: Chat & Reference Sidebar */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Chat / Tutor Panel */}
        <div className="lg:col-span-2 flex flex-col bg-white neo-border-thick neo-shadow-md min-h-[520px]">
          <div className="p-4 border-b-2 border-black bg-secondary-container flex items-center justify-between">
            <div className="flex items-center gap-2">
              <span className="material-symbols-outlined text-[20px]">school</span>
              <span className="font-label-sm font-black uppercase text-black">AI Tutor Mode: {selectedPaper?.title || "No Paper Selected"}</span>
            </div>
            <span className="font-label-sm bg-black text-white px-2 py-0.5 uppercase text-[11px]">PLAIN-LANGUAGE TUTOR</span>
          </div>

          <div className="flex-grow p-6 space-y-4 overflow-y-auto max-h-[480px]">
            {messages.map((m, i) => (
              <div key={i} className={`flex flex-col gap-1 ${ m.role === 'user' ? 'items-end' : 'items-start' }`}>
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

          {/* Question Input */}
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

        {/* Real Reference Panel Sidebar */}
        <div className="space-y-4 text-black">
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
              <p className="font-body-md text-[13px] mt-1 font-bold">{selectedPaper?.authors || "Unknown Authors"}</p>
            </div>

            <div className="grid grid-cols-2 gap-3">
              <div className="neo-border-thin p-3 text-center">
                <p className="font-label-sm opacity-50">YEAR</p>
                <p className="font-black text-[18px]">{selectedPaper?.year || (selectedPaper?.published ? new Date(selectedPaper.published).getFullYear() : "2024")}</p>
              </div>
              <div className="neo-border-thin p-3 text-center">
                <p className="font-label-sm opacity-50">TAG / CATEGORY</p>
                <p className="font-black text-[14px] truncate">{selectedPaper?.tag || selectedPaper?.categories || "CS.AI"}</p>
              </div>
            </div>

            {selectedPaper?.source_url || selectedPaper?.arxiv_id ? (
              <a
                href={selectedPaper?.source_url || `https://arxiv.org/abs/${selectedPaper?.arxiv_id}`}
                target="_blank"
                rel="noreferrer"
                className="w-full flex items-center justify-center gap-2 py-3 bg-white text-black font-label-sm uppercase neo-border-thick neo-shadow-sm hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all block text-center"
              >
                <span className="material-symbols-outlined text-[16px]">open_in_new</span>
                View Original Paper
              </a>
            ) : null}

            <div>
              <span className="font-label-sm opacity-50">ABSTRACT</span>
              <p className="font-body-md text-[12px] opacity-70 mt-1 max-h-[160px] overflow-y-auto leading-relaxed border-l-2 border-black/30 pl-2">
                {selectedPaper?.abstract || "No abstract available."}
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
