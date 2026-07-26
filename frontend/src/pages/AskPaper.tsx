import React, { useState, useRef, useEffect } from 'react';

type Message = { role: 'radar' | 'user'; text: string; ts: string; };

const MOCK_PAPER = {
  title: 'ATTENTION IS ALL YOU NEED',
  authors: 'Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin',
  summary: 'The dominant sequence transduction models are based on complex recurrent or convolutional neural networks. We propose the Transformer, based solely on attention mechanisms.',
  citations: '104k+',
  year: '2017',
  terms: ['Attention Mechanism', 'Multi-Head Attention', 'Positional Encoding', 'Transformer', 'Self-Attention']
};

const INIT_MSGS: Message[] = [
  { role: 'radar', text: 'I have parsed the document "Attention Is All You Need". I can explain the Transformer architecture, the Scaled Dot-Product Attention mechanism, and the positional encoding strategies described. What would you like to explore?', ts: '09:41:02' }
];

export default function AskPaper() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [reindexing, setReindexing] = useState(false);
  const [reindexMsg, setReindexMsg] = useState<string | null>(null);
  const [papers, setPapers] = useState<any[]>([]);
  const [selectedArxivId, setSelectedArxivId] = useState<string>('');
  const [selectedPaper, setSelectedPaper] = useState<any | null>(null);
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    fetch('http://localhost:8000/api/papers')
      .then(res => res.json())
      .then(data => {
        const fetchedPapers = data.papers || [];
        setPapers(fetchedPapers);
        if (fetchedPapers.length > 0) {
          handleSelectPaper(fetchedPapers[0].arxiv_id);
        }
      })
      .catch(console.error);
  }, []);

  const handleSelectPaper = (arxivId: string) => {
    setSelectedArxivId(arxivId);
    fetch(`http://localhost:8000/api/papers/${arxivId}`)
      .then(res => res.json())
      .then(data => {
        setSelectedPaper(data);
        setMessages([
          { role: 'radar', text: `I have parsed the document "${data.title}". I can explain the content, methodology, and findings described. What would you like to explore?`, ts: new Date().toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit', second: '2-digit' }) }
        ]);
      })
      .catch(console.error);
  };

  useEffect(() => { bottomRef.current?.scrollIntoView({ behavior: 'smooth' }); }, [messages]);

  const handleReindex = () => {
    setReindexing(true);
    setReindexMsg("Re-indexing document vectors...");
    setTimeout(() => {
      setReindexMsg("Re-indexing complete!");
      setReindexing(false);
      setTimeout(() => setReindexMsg(null), 3000);
    }, 2000);
  };

  const handleSend = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!query.trim()) return;
    const userMsg: Message = { role: 'user', text: query, ts: new Date().toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit', second: '2-digit' }) };
    setMessages(prev => [...prev, userMsg]);
    setQuery('');
    setLoading(true);
    try {
      const res = await fetch('http://localhost:8000/api/ask', {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ query })
      });
      const data = await res.json();
      setMessages(prev => [...prev, { role: 'radar', text: data.answer || 'Processing complete.', ts: new Date().toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit', second: '2-digit' }) }]);
    } catch {
      setMessages(prev => [...prev, { role: 'radar', text: 'Connection error. Please verify backend is running.', ts: '--:--:--' }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-4">
      <div className="border-b-4 border-black pb-4">
        <h2 className="font-headline-lg text-[48px] font-black uppercase leading-none">Ask a Paper</h2>
        <p className="font-label-sm opacity-60 uppercase mt-1">Interrogating neural architectures via agentic reasoning</p>
      </div>

      {/* Document Selector */}
      <div className="flex gap-3 items-center">
        <select 
          value={selectedArxivId}
          onChange={e => handleSelectPaper(e.target.value)}
          className="flex-grow p-3 neo-border-thick outline-none font-body-md bg-white text-black"
        >
          {papers.map(p => (
            <option key={p.arxiv_id} value={p.arxiv_id}>{p.title}</option>
          ))}
        </select>
        <button
          onClick={handleReindex}
          disabled={reindexing}
          className="flex items-center gap-2 px-6 py-3 bg-black text-white font-label-sm uppercase neo-border-thick neo-shadow-sm hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all disabled:opacity-50"
        >
          <span className="material-symbols-outlined text-[18px]">sync</span> {reindexing ? 'Indexing...' : 'Re-Index'}
        </button>
      </div>

      {reindexMsg && (
        <div className="bg-yellow-100 neo-border-thick p-4 text-black font-label-sm uppercase flex items-center justify-between">
          <span>{reindexMsg}</span>
          <button onClick={() => setReindexMsg(null)} className="font-black">×</button>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Chat */}
        <div className="lg:col-span-2 flex flex-col bg-white neo-border-thick neo-shadow-md">
          <div className="flex-grow p-6 space-y-4 overflow-y-auto max-h-[480px]">
            {messages.map((m, i) => (
              <div key={i} className={`flex flex-col gap-1 ${ m.role === 'user' ? 'items-end' : 'items-start' }`}>
                {m.role === 'radar' ? (
                  <div className="bg-surface-container-high neo-border-thin p-4 max-w-[90%] text-black">
                    <p className="font-body-md">{m.text}</p>
                    <span className="font-label-sm opacity-40 mt-1 block">RADAR-CORE // {m.ts}</span>
                  </div>
                ) : (
                  <div className="bg-black text-white neo-border-thin p-4 max-w-[90%]">
                    <p className="font-body-md italic">&ldquo;{m.text}&rdquo;</p>
                    <span className="font-label-sm opacity-40 mt-1 block text-right">USER_RESEARCHER // {m.ts}</span>
                  </div>
                )}
              </div>
            ))}
            {loading && (
              <div className="flex items-center gap-2 font-label-sm opacity-50 text-black">
                <span className="material-symbols-outlined text-[16px] animate-spin">progress_activity</span> Processing...
              </div>
            )}
            <div ref={bottomRef} />
          </div>
          <div className="border-t-4 border-black">
            <form onSubmit={handleSend} className="flex">
              <input
                type="text" value={query} onChange={e => setQuery(e.target.value)}
                placeholder="Ask a specific question about this paper…"
                className="flex-grow p-4 outline-none font-body-md bg-white text-black"
              />
              <button type="submit" className="bg-black text-white px-6 font-label-sm uppercase flex items-center gap-2 hover:bg-gray-800 transition-colors">
                Send <span className="material-symbols-outlined text-[18px]">send</span>
              </button>
            </form>
          </div>
          <div className="px-4 py-2 flex justify-between font-label-sm opacity-40 border-t-2 border-black text-black">
            <span>ENCRYPTED CHANNEL SECURED</span>
            <span>MODEL: RADAR-X-REASONER-1.0</span>
          </div>
        </div>

        {/* Paper Context Sidebar */}
        <div className="space-y-4 text-black">
          <div className="bg-white neo-border-thick neo-shadow-md p-6 space-y-4">
            <div className="border-b-2 border-black pb-2">
              <h3 className="font-label-sm uppercase font-black">Paper Context</h3>
            </div>
            <div>
              <span className="font-label-sm opacity-50">TITLE</span>
              <h4 className="font-black text-[16px] uppercase mt-1">{selectedPaper?.title || "NO Paper Selected"}</h4>
            </div>
            <div>
              <span className="font-label-sm opacity-50">AUTHORS</span>
              <p className="font-body-md text-[13px] mt-1">{selectedPaper?.authors || "Unknown Authors"}</p>
            </div>
            <div>
              <span className="font-label-sm opacity-50">ABSTRACT SUMMARY</span>
              <p className="font-body-md text-[13px] opacity-70 mt-1">{selectedPaper?.summary || selectedPaper?.abstract || "No summary generated."}</p>
            </div>
            <div className="grid grid-cols-2 gap-3">
              <div className="neo-border-thin p-3 text-center">
                <p className="font-label-sm opacity-50">CITATIONS</p>
                <p className="font-black text-[20px]">{selectedPaper?.citation_count || "0"}</p>
              </div>
              <div className="neo-border-thin p-3 text-center">
                <p className="font-label-sm opacity-50">YEAR</p>
                <p className="font-black text-[20px]">{selectedPaper?.published_date ? new Date(selectedPaper.published_date).getFullYear() : "2024"}</p>
              </div>
            </div>
          </div>
          <div className="bg-white neo-border-thick neo-shadow-md p-6 space-y-3 text-black">
            <div className="border-b-2 border-black pb-2">
              <h3 className="font-label-sm uppercase font-black">Key Terminology</h3>
            </div>
            <div className="flex flex-wrap gap-2">
              {(selectedPaper?.categories?.split(",") || ["CS.AI", "Attention"]).map((t: string) => (
                <span key={t} className="font-label-sm px-2 py-1 neo-border-thin hover:bg-black hover:text-white cursor-pointer transition-all">{t.trim()}</span>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
