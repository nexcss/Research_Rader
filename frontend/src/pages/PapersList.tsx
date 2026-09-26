import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';

type Paper = {
  arxiv_id: string;
  title: string;
  authors?: string;
  author?: string;
  published?: string;
  year?: number;
  categories?: string;
  tag?: string;
  summary_status?: string;
  source_url?: string;
  pdf_url?: string;
  abstract?: string;
};

const FILTER_TAGS = ['CS.LG', 'CS.AI', 'CS.CV'];

export default function PapersList() {
  const navigate = useNavigate();
  const [papers, setPapers] = useState<Paper[]>([]);
  const [loading, setLoading] = useState(true);
  const [query, setQuery] = useState('');
  const [activeSearchTerm, setActiveSearchTerm] = useState('');
  const [categoryFilter, setCategoryFilter] = useState<string>('ALL');
  const [statusFilter, setStatusFilter] = useState<string>('ALL');
  const [syncing, setSyncing] = useState(false);
  const [syncMessage, setSyncMessage] = useState<string | null>(null);

  const [selectedPaperId, setSelectedPaperId] = useState<string | null>(null);
  const [selectedPaperDetails, setSelectedPaperDetails] = useState<any | null>(null);
  const [fetchingDetails, setFetchingDetails] = useState(false);

  const fetchAllPapers = () => {
    setLoading(true);
    fetch('http://localhost:8000/api/papers')
      .then(res => res.json())
      .then(data => {
        setPapers(data.papers || []);
        setActiveSearchTerm('');
        setLoading(false);
      })
      .catch(() => setLoading(false));
  };

  const handleSearch = (searchQuery = query) => {
    const trimmed = searchQuery.trim();
    if (!trimmed) {
      fetchAllPapers();
      return;
    }
    setLoading(true);
    setActiveSearchTerm(trimmed);
    fetch(`http://localhost:8000/api/search?q=${encodeURIComponent(trimmed)}`)
      .then(res => res.json())
      .then(data => {
        const results = (data.results || []).map((r: any) => ({
          ...r,
          authors: r.authors || r.author || 'Unknown',
          categories: r.categories || r.tag || 'CS.AI',
          published: r.published || (r.year ? `${r.year}-01-01` : 'N/A'),
          summary_status: r.summary_status || (r.summary ? (r.summary === 'STATUS_HOLD' ? 'STATUS_HOLD' : 'COMPLETED') : 'PENDING'),
        }));
        setPapers(results);
        setLoading(false);
      })
      .catch(() => setLoading(false));
  };

  useEffect(() => {
    fetchAllPapers();
  }, []);

  const handlePaperClick = (arxivId: string) => {
    setSelectedPaperId(arxivId);
    setFetchingDetails(true);
    fetch(`http://localhost:8000/api/papers/${arxivId}`)
      .then(res => res.json())
      .then(data => {
        setSelectedPaperDetails(data);
        setFetchingDetails(false);
      })
      .catch(() => setFetchingDetails(false));
  };

  const handleSync = () => {
    setSyncing(true);
    setSyncMessage("Sync process initiated with backend...");
    fetch('http://localhost:8000/api/pipeline/run', { method: 'POST' })
      .then(res => res.json())
      .then(data => {
        setSyncMessage(data.message || "Sync triggered successfully!");
        setTimeout(() => setSyncMessage(null), 4000);
      })
      .catch(() => {
        setSyncMessage("Sync failed. Ensure backend API is online.");
        setTimeout(() => setSyncMessage(null), 4000);
      })
      .finally(() => setSyncing(false));
  };

  const handleExport = () => {
    const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(papers, null, 2));
    const downloadAnchor = document.createElement('a');
    downloadAnchor.setAttribute("href", dataStr);
    downloadAnchor.setAttribute("download", "research_radar_library.json");
    document.body.appendChild(downloadAnchor);
    downloadAnchor.click();
    downloadAnchor.remove();
  };

  const filtered = papers.filter(p => {
    const catMatch = categoryFilter === 'ALL' || (p.categories || p.tag || '').includes(categoryFilter);
    const statusMatch = statusFilter === 'ALL' || p.summary_status === statusFilter;
    return catMatch && statusMatch;
  });

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="border-b-4 border-black pb-4 flex flex-wrap items-end justify-between gap-4">
        <div>
          <h2 className="font-headline-lg text-[56px] font-black uppercase leading-none">Papers</h2>
          <p className="font-label-sm opacity-60 mt-1">
            {activeSearchTerm ? (
              <>Showing search results for <span className="font-black text-black">"{activeSearchTerm}"</span> ({filtered.length} matches).</>
            ) : (
              <>Showing {papers.length} academic entries stored in your local cache.</>
            )}
          </p>
        </div>
        <div className="flex flex-wrap gap-4">
          <select 
            value={categoryFilter} 
            onChange={e => setCategoryFilter(e.target.value)}
            className="px-3 py-2 font-label-sm uppercase neo-border-thick bg-white hover:bg-secondary-container transition-all outline-none cursor-pointer"
          >
            <option value="ALL">All Categories</option>
            {FILTER_TAGS.map(tag => (
              <option key={tag} value={tag}>{tag}</option>
            ))}
          </select>
          <select 
            value={statusFilter} 
            onChange={e => setStatusFilter(e.target.value)}
            className="px-3 py-2 font-label-sm uppercase neo-border-thick bg-white hover:bg-secondary-container transition-all outline-none cursor-pointer"
          >
            <option value="ALL">All Statuses</option>
            <option value="COMPLETED">Completed</option>
            <option value="PENDING">Pending</option>
            <option value="STATUS_HOLD">Status Hold</option>
          </select>
        </div>
      </div>

      {/* Merged Search Box from Search.tsx */}
      <div className="bg-white neo-border-thick neo-shadow-md p-6">
        <div className="flex gap-0">
          <input
            type="text"
            value={query}
            onChange={e => {
              setQuery(e.target.value);
              if (e.target.value === '' && activeSearchTerm) {
                fetchAllPapers();
              }
            }}
            onKeyDown={e => { if (e.key === 'Enter') handleSearch(); }}
            placeholder="SEARCH FOR PAPERS, AUTHORS, OR TOPIC…"
            className="flex-grow p-4 neo-border-thick border-r-0 outline-none font-body-md text-[16px] md:text-[18px] uppercase placeholder:opacity-40 text-black bg-white"
          />
          {query && (
            <button
              onClick={() => { setQuery(''); fetchAllPapers(); }}
              className="bg-white text-black px-4 neo-border-thick border-r-0 hover:bg-gray-100 transition-colors font-black text-[18px]"
              title="Clear search"
            >
              ✕
            </button>
          )}
          <button 
            onClick={() => handleSearch()}
            className="bg-black text-white px-6 neo-border-thick hover:bg-gray-800 transition-colors flex items-center justify-center gap-2 font-black uppercase text-[15px]"
          >
            <span className="material-symbols-outlined text-[20px]">search</span>
            <span className="hidden sm:inline">Search</span>
          </button>
        </div>
        {activeSearchTerm && (
          <div className="flex items-center justify-between mt-3 font-label-sm">
            <span className="opacity-70">
              Ranked results from semantic vector & SQL search for: <strong className="text-black">"{activeSearchTerm}"</strong>
            </span>
            <button 
              onClick={() => { setQuery(''); fetchAllPapers(); }}
              className="underline font-black uppercase hover:text-red-600 transition-colors ml-2"
            >
              Reset to Full List
            </button>
          </div>
        )}
      </div>

      {syncMessage && (
        <div className="bg-yellow-100 neo-border-thick p-4 text-black font-label-sm uppercase flex items-center justify-between">
          <span>{syncMessage}</span>
          <button onClick={() => setSyncMessage(null)} className="font-black">×</button>
        </div>
      )}

      {/* Top Actions */}
      <div className="flex gap-3 flex-wrap">
        <button
          onClick={handleSync}
          disabled={syncing}
          className="flex items-center gap-2 px-4 py-2 bg-white font-label-sm uppercase neo-border-thick neo-shadow-sm hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all disabled:opacity-50"
        >
          <span className="material-symbols-outlined text-[18px]">sync</span> {syncing ? 'Syncing...' : 'Sync arXiv'}
        </button>
        <button
          onClick={handleExport}
          className="flex items-center gap-2 px-4 py-2 bg-white font-label-sm uppercase neo-border-thick neo-shadow-sm hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all"
        >
          <span className="material-symbols-outlined text-[18px]">download</span> Export Library
        </button>
      </div>

      {loading ? (
        <div className="p-8 bg-white neo-border-thick neo-shadow-md font-label-sm uppercase flex items-center gap-3">
          <span className="material-symbols-outlined text-[20px] animate-spin">progress_activity</span>
          <span>{activeSearchTerm ? 'Searching semantic index...' : 'Loading papers...'}</span>
        </div>
      ) : filtered.length === 0 ? (
        <div className="p-10 bg-white neo-border-thick neo-shadow-md text-center space-y-4">
          <span className="material-symbols-outlined text-[48px] opacity-40">search_off</span>
          <h3 className="font-black text-[22px] uppercase">No Papers Found</h3>
          <p className="font-body-md opacity-70 max-w-md mx-auto">
            {activeSearchTerm 
              ? `No papers matched your search query "${activeSearchTerm}". Try different keywords or reset.`
              : 'No papers currently in cache. Sync with arXiv or upload a paper to get started.'}
          </p>
          {activeSearchTerm && (
            <button
              onClick={() => { setQuery(''); fetchAllPapers(); }}
              className="px-6 py-3 bg-black text-white font-black uppercase neo-border-thick hover:bg-gray-800 transition-colors"
            >
              Reset Search
            </button>
          )}
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filtered.map((paper, idx) => {
            const sourceUrl = paper.source_url || (paper.arxiv_id?.startsWith('http') ? paper.arxiv_id : `https://arxiv.org/abs/${paper.arxiv_id}`);
            return (
              <div 
                key={idx} 
                onClick={() => handlePaperClick(paper.arxiv_id)}
                className="bg-white neo-border-thick neo-shadow-md p-6 flex flex-col gap-3 hover:-translate-y-1 hover:-translate-x-1 hover:shadow-lg transition-all cursor-pointer"
              >
                <div className="flex items-start justify-between gap-2">
                  <span className="font-label-sm bg-black text-white px-2 py-1">{paper.published?.slice(0,10) || 'N/A'}</span>
                  <button onClick={(e) => e.stopPropagation()} className="material-symbols-outlined text-[20px] hover:opacity-60 transition-opacity flex-shrink-0">bookmark</button>
                </div>
                <h3 className="font-black text-[16px] uppercase leading-tight flex-grow">{paper.title}</h3>
                <p className="font-body-md opacity-60 text-[13px]">{paper.authors || paper.author}</p>
                <div className="flex items-center justify-between pt-3 border-t-2 border-black font-label-sm">
                  <span className="px-2 py-1 neo-border-thin">{paper.categories || paper.tag || 'CS.AI'}</span>
                  <span className={`px-2 py-1 neo-border-thin ${
                    paper.summary_status === 'COMPLETED' ? 'bg-green-300' : 'bg-yellow-300'
                  }`}>{paper.summary_status}</span>
                </div>

                {/* Direct Source Link & Ask Action */}
                <div className="flex items-center gap-2 pt-2 border-t border-black/10">
                  <a
                    href={sourceUrl}
                    target="_blank"
                    rel="noreferrer"
                    onClick={(e) => e.stopPropagation()}
                    className="flex-1 flex items-center justify-center gap-1.5 py-2 px-2 bg-white text-black font-label-sm font-black uppercase neo-border-thin hover:bg-secondary-container transition-all text-[12px]"
                    title="Open original arXiv page in new tab"
                  >
                    <span className="material-symbols-outlined text-[16px]">open_in_new</span>
                    <span>Source</span>
                  </a>
                  <button
                    onClick={(e) => {
                      e.stopPropagation();
                      navigate('/ask', { state: { arxivId: paper.arxiv_id } });
                    }}
                    className="flex-1 flex items-center justify-center gap-1.5 py-2 px-2 bg-black text-white font-label-sm font-black uppercase neo-border-thin hover:bg-gray-800 transition-all text-[12px]"
                    title="Ask about this paper"
                  >
                    <span className="material-symbols-outlined text-[16px]">forum</span>
                    <span>Ask Paper</span>
                  </button>
                </div>
              </div>
            );
          })}

          {/* HOT TOPIC card (Math.random() animation preserved as required) */}
          <div className="bg-black text-white neo-border-thick neo-shadow-md p-6 flex flex-col gap-4">
            <div className="flex items-center gap-2">
              <span className="material-symbols-outlined text-red-400 text-[18px]" style={{fontVariationSettings: "'FILL' 1"}}>local_fire_department</span>
              <span className="font-label-sm opacity-60">HOT TOPIC</span>
            </div>
            <h3 className="font-black text-[20px] uppercase leading-tight">Multi-Agent Collaboration in Reasoning Tasks</h3>
            <div className="flex-grow flex items-center justify-center">
              <div className="grid grid-cols-4 gap-1">
                {Array.from({length: 12}).map((_, i) => <div key={i} className="w-5 h-8 border border-white" style={{opacity: Math.random() * 0.7 + 0.3}}></div>)}
              </div>
            </div>
            <button
              onClick={() => navigate('/queries')}
              className="w-full py-3 bg-white text-black font-black uppercase neo-border-thin hover:bg-gray-100 transition-colors"
            >
              Explore Newest Trends
            </button>
          </div>
        </div>
      )}

      {/* Selected Paper Modal */}
      {selectedPaperId && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-6">
          <div className="bg-white neo-border-thick neo-shadow-lg w-full max-w-4xl max-h-[85vh] flex flex-col p-8 gap-4 relative overflow-hidden text-black">
            <button 
              onClick={() => { setSelectedPaperId(null); setSelectedPaperDetails(null); }}
              className="absolute top-4 right-4 bg-black text-white w-8 h-8 flex items-center justify-center font-black neo-border-thin hover:opacity-80 transition-opacity"
            >
              ×
            </button>
            {fetchingDetails ? (
              <div className="p-8 font-label-sm uppercase text-black">Loading full document text...</div>
            ) : selectedPaperDetails ? (
              <>
                <div className="border-b-2 border-black pb-3 text-black flex flex-wrap items-start justify-between gap-4">
                  <div className="flex-1 min-w-[280px]">
                    <span className="font-label-sm bg-black text-white px-2 py-1 uppercase">{selectedPaperDetails.arxiv_id}</span>
                    <h3 className="font-black text-[24px] uppercase mt-2">{selectedPaperDetails.title}</h3>
                    <p className="font-body-md opacity-70 mt-1">{selectedPaperDetails.authors || selectedPaperDetails.author}</p>
                  </div>
                  <div className="flex items-center gap-3">
                    <a
                      href={selectedPaperDetails.source_url || (selectedPaperDetails.arxiv_id?.startsWith('http') ? selectedPaperDetails.arxiv_id : `https://arxiv.org/abs/${selectedPaperDetails.arxiv_id}`)}
                      target="_blank"
                      rel="noreferrer"
                      className="inline-flex items-center gap-1.5 px-4 py-2 bg-white text-black font-label-sm font-black uppercase neo-border-thick hover:bg-secondary-container transition-all"
                    >
                      <span className="material-symbols-outlined text-[18px]">open_in_new</span> Source
                    </a>
                    <button
                      onClick={() => navigate('/ask', { state: { arxivId: selectedPaperDetails.arxiv_id } })}
                      className="inline-flex items-center gap-1.5 px-4 py-2 bg-black text-white font-label-sm font-black uppercase neo-border-thick hover:bg-gray-800 transition-all"
                    >
                      <span className="material-symbols-outlined text-[18px]">forum</span> Ask Paper
                    </button>
                  </div>
                </div>
                <div className="flex-grow overflow-y-auto space-y-4 pr-2 font-body-md text-[14px] text-black">
                  <div>
                    <h4 className="font-black uppercase text-[12px] opacity-50">Abstract</h4>
                    <p className="mt-1 leading-relaxed">{selectedPaperDetails.abstract}</p>
                  </div>
                  {selectedPaperDetails.summary === 'STATUS_HOLD' ? (
                    <div className="mt-4">
                      <div className="bg-yellow-300 neo-border-thick p-4 text-black font-black uppercase mb-4">
                        STATUS HOLD: AI Summarization Failed. Raw text retained. Run Pipeline Repair.
                      </div>
                      <h4 className="font-black uppercase text-[12px] opacity-50">Raw Text</h4>
                      <pre className="mt-1 font-mono text-[12px] bg-secondary-container p-4 neo-border-thin whitespace-pre-wrap max-h-[300px] overflow-y-auto">
                        {selectedPaperDetails.pdf_text || "No PDF text indexed."}
                      </pre>
                    </div>
                  ) : selectedPaperDetails.summary && selectedPaperDetails.summary !== "No summary generated." ? (
                    <div className="mt-4 border-t-2 border-black pt-4">
                      <h4 className="font-black uppercase text-[14px] bg-black text-white inline-block px-2 py-1 mb-2">AI Structured Summary</h4>
                      <div 
                        className="prose prose-sm max-w-none text-black mt-2 font-body-md whitespace-pre-wrap"
                        dangerouslySetInnerHTML={{ __html: selectedPaperDetails.summary.replace(/<summary>|<bullet points>|<results\/conclusion>|<\/summary>|<\/bullet points>|<\/results\/conclusion>/g, (match: string) => {
                          const tag = match.replace(/[<>]/g, '');
                          if (tag.startsWith('/')) return '';
                          return `<h5 class="font-black uppercase mt-4 mb-1 text-[12px] opacity-60">${tag}</h5>`;
                        }) }}
                      />
                    </div>
                  ) : (
                    <div className="mt-4">
                      <h4 className="font-black uppercase text-[12px] opacity-50">Raw Text</h4>
                      <pre className="mt-1 font-mono text-[12px] bg-secondary-container p-4 neo-border-thin whitespace-pre-wrap max-h-[300px] overflow-y-auto">
                        {selectedPaperDetails.pdf_text || "No PDF text indexed."}
                      </pre>
                    </div>
                  )}
                </div>
              </>
            ) : (
              <div className="p-8 font-label-sm uppercase text-red-600">Failed to load paper details.</div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
