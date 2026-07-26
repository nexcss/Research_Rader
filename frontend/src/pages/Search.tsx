import React, { useState, useEffect } from 'react';

const FILTERS = ['ALL', 'RECENT', 'BY AUTHOR', 'CITATIONS', 'OPEN ACCESS'];

export default function Search() {
  const [query, setQuery] = useState('');
  const [activeFilter, setActiveFilter] = useState('ALL');
  const [viewGrid, setViewGrid] = useState(true);
  const [results, setResults] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  const handleSearch = (searchQuery = query) => {
    setLoading(true);
    fetch(`http://localhost:8000/api/search?q=${encodeURIComponent(searchQuery)}`)
      .then(res => res.json())
      .then(data => {
        setResults(data.results || []);
        setLoading(false);
      })
      .catch(() => setLoading(false));
  };

  useEffect(() => {
    handleSearch('');
  }, []);

  return (
    <div className="space-y-6 relative text-black">
      <div className="border-b-4 border-black pb-4">
        <h2 className="font-headline-lg text-[48px] font-black uppercase leading-none text-black">Search Engine</h2>
      </div>

      {/* Hero */}
      <div className="bg-white neo-border-thick neo-shadow-lg p-10">
        <h3 className="text-[56px] font-black uppercase leading-none mb-6 text-black">Find Knowledge.</h3>
        <div className="flex gap-0">
          <input
            type="text"
            value={query}
            onChange={e => setQuery(e.target.value)}
            onKeyDown={e => { if (e.key === 'Enter') handleSearch(); }}
            placeholder="SEARCH FOR PAPERS, AUTHORS, OR DOI…"
            className="flex-grow p-4 neo-border-thick border-r-0 outline-none font-body-md text-[18px] uppercase placeholder:opacity-30 text-black bg-white"
          />
          <button 
            onClick={() => handleSearch()}
            className="bg-black text-white px-6 neo-border-thick hover:bg-gray-800 transition-colors"
          >
            <span className="material-symbols-outlined">search</span>
          </button>
        </div>
      </div>

      {/* Filters */}
      <div className="flex flex-wrap items-center gap-2">
        {FILTERS.map(f => (
          <button
            key={f}
            onClick={() => setActiveFilter(f)}
            className={`px-4 py-2 font-label-sm uppercase neo-border-thin transition-all ${
              activeFilter === f ? 'bg-black text-white' : 'bg-white hover:bg-secondary-container'
            }`}
          >{f}</button>
        ))}
        <div className="ml-auto flex gap-2">
          <button onClick={() => setViewGrid(true)} className={`p-2 neo-border-thin transition-all ${viewGrid ? 'bg-black text-white' : 'bg-white hover:bg-secondary-container'}`}>
            <span className="material-symbols-outlined text-[18px]">grid_view</span>
          </button>
          <button onClick={() => setViewGrid(false)} className={`p-2 neo-border-thin transition-all ${!viewGrid ? 'bg-black text-white' : 'bg-white hover:bg-secondary-container'}`}>
            <span className="material-symbols-outlined text-[18px]">view_list</span>
          </button>
        </div>
      </div>

      {/* Results */}
      {loading ? (
        <div className="p-8 bg-white neo-border-thick neo-shadow-md font-label-sm uppercase text-black">
          <span className="material-symbols-outlined text-[16px] animate-spin align-middle mr-2">progress_activity</span> Searching...
        </div>
      ) : results.length === 0 ? (
        <div className="p-8 bg-white neo-border-thick neo-shadow-md font-label-sm uppercase text-black">
          No papers matched your search query. Try another keyword.
        </div>
      ) : (
        <div className={`grid gap-6 ${viewGrid ? 'grid-cols-1 md:grid-cols-2' : 'grid-cols-1'}`}>
          {results.map((r, i) => (
            <div key={i} className={`bg-white neo-border-thick neo-shadow-md p-6 flex flex-col gap-3 hover:-translate-y-1 hover:-translate-x-1 hover:shadow-lg transition-all ${r.featured ? 'md:col-span-1' : ''}`}>
              <div className="flex items-start justify-between">
                <div className="flex gap-2 flex-wrap">
                  <span className="font-label-sm bg-black text-white px-2 py-1">{r.tag}</span>
                  {r.featured && <span className="font-label-sm bg-yellow-300 text-black px-2 py-1">FEATURED</span>}
                </div>
                <div className="flex gap-2">
                  <button className="material-symbols-outlined text-[20px] hover:opacity-60 transition-opacity">bookmark</button>
                  {r.featured && <button className="material-symbols-outlined text-[20px] hover:opacity-60 transition-opacity">star</button>}
                </div>
              </div>
              <h3 className="font-black text-[20px] uppercase leading-tight">{r.title}</h3>
              <p className="font-body-md opacity-70 text-[14px]">{r.abstract}</p>
              <div className="flex items-center justify-between mt-auto font-label-sm pt-4 border-t-2 border-black">
                <span className="uppercase opacity-70">{r.author}</span>
                <div className="flex items-center gap-4">
                  {r.citations && <span className="font-black">CITED BY {r.citations}</span>}
                  <span className="font-black">{r.year}</span>
                  {r.featured && (
                    <button className="bg-black text-white font-black px-4 py-2 neo-border-thin hover:bg-gray-800 transition-colors">DOWNLOAD PDF</button>
                  )}
                </div>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* FAB */}
      <button className="fixed bottom-24 right-8 w-14 h-14 bg-black text-white neo-border-thick neo-shadow-md flex items-center justify-center hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all z-30">
        <span className="material-symbols-outlined text-[28px]">add</span>
      </button>
    </div>
  );
}
