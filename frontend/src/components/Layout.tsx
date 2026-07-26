import React from 'react';
import { Link, Outlet, useLocation } from 'react-router-dom';

export default function Layout() {
  const location = useLocation();
  const isActive = (path: string) => location.pathname === path;

  return (
    <div className="flex min-h-screen font-body-md text-body-md antialiased">
      {/* SideNavBar */}
      <aside className="hidden md:flex flex-col h-screen w-64 bg-surface border-r-4 border-black fixed left-0 top-0 z-40 p-gutter gap-4 shadow-[8px_0_0_0_#000000]">
        <div className="mb-8">
          <Link to="/">
            <h1 className="font-headline-md text-headline-md font-black text-ink-primary leading-none">ResearchRadar</h1>
          </Link>
          <p className="font-label-sm text-label-sm mt-2 opacity-70">AI/ML TRACKER</p>
        </div>
        <nav className="flex flex-col gap-2 flex-grow">
          <Link
            to="/dashboard"
            className={`p-3 flex items-center gap-3 no-round transition-all ${
              isActive('/dashboard')
                ? 'bg-primary text-on-primary border-2 border-black active:translate-x-1 active:translate-y-1 active:shadow-none'
                : 'text-ink-primary hover:bg-secondary-container hover:translate-x-1 hover:translate-y-1'
            }`}
          >
            <span className="material-symbols-outlined">dashboard</span>
            <span className="font-body-md">Dashboard</span>
          </Link>
          <Link
            to="/papers"
            className={`p-3 flex items-center gap-3 no-round transition-all ${
              isActive('/papers')
                ? 'bg-primary text-on-primary border-2 border-black active:translate-x-1 active:translate-y-1 active:shadow-none'
                : 'text-ink-primary hover:bg-secondary-container hover:translate-x-1 hover:translate-y-1'
            }`}
          >
            <span className="material-symbols-outlined">description</span>
            <span className="font-body-md">Papers</span>
          </Link>
          <Link
            to="/search"
            className={`p-3 flex items-center gap-3 no-round transition-all ${
              isActive('/search')
                ? 'bg-primary text-on-primary border-2 border-black active:translate-x-1 active:translate-y-1 active:shadow-none'
                : 'text-ink-primary hover:bg-secondary-container hover:translate-x-1 hover:translate-y-1'
            }`}
          >
            <span className="material-symbols-outlined">search</span>
            <span className="font-body-md">Search</span>
          </Link>
          <Link
            to="/ask"
            className={`p-3 flex items-center gap-3 no-round transition-all ${
              isActive('/ask')
                ? 'bg-primary text-on-primary border-2 border-black active:translate-x-1 active:translate-y-1 active:shadow-none'
                : 'text-ink-primary hover:bg-secondary-container hover:translate-x-1 hover:translate-y-1'
            }`}
          >
            <span className="material-symbols-outlined">forum</span>
            <span className="font-body-md">Ask a Paper</span>
          </Link>
          <Link
            to="/queries"
            className={`p-3 flex items-center gap-3 no-round transition-all ${
              isActive('/queries')
                ? 'bg-primary text-on-primary border-2 border-black active:translate-x-1 active:translate-y-1 active:shadow-none'
                : 'text-ink-primary hover:bg-secondary-container hover:translate-x-1 hover:translate-y-1'
            }`}
          >
            <span className="material-symbols-outlined">history</span>
            <span className="font-body-md">Queries</span>
          </Link>
          <Link
            to="/pipeline"
            className={`p-3 flex items-center gap-3 no-round transition-all ${
              isActive('/pipeline')
                ? 'bg-primary text-on-primary border-2 border-black active:translate-x-1 active:translate-y-1 active:shadow-none'
                : 'text-ink-primary hover:bg-secondary-container hover:translate-x-1 hover:translate-y-1'
            }`}
          >
            <span className="material-symbols-outlined">memory</span>
            <span className="font-body-md">Pipeline</span>
          </Link>
        </nav>
        <div className="mt-auto">
          <Link to="/upload" className="block text-center w-full bg-primary text-on-primary font-black py-4 neo-border-thick neo-shadow-md btn-press no-round uppercase tracking-tighter">
            New Analysis
          </Link>
          <div className="mt-4 p-3 neo-border-thin flex items-center gap-3">
            <div className="w-9 h-9 bg-black text-white flex items-center justify-center font-black text-sm flex-shrink-0">DA</div>
            <div>
              <p className="font-label-sm text-[11px] font-black">DR. ARCHIVE</p>
              <p className="font-label-sm text-[10px] opacity-50 uppercase tracking-widest">ADMIN STATUS</p>
            </div>
          </div>
        </div>
      </aside>

      {/* Main Content Area */}
      <main className="flex-grow md:ml-64 flex flex-col min-h-screen">
        {/* TopAppBar */}
        <header className="w-full bg-surface border-b-4 border-black flex items-center justify-between px-gutter py-4 sticky top-0 z-30 shadow-[0_4px_0_0_#000000]">
          <div className="md:hidden">
            <h2 className="font-headline-md text-[24px] font-black uppercase">ResearchRadar</h2>
          </div>
          <div className="hidden md:block">
            <span className="font-label-sm text-ink-primary opacity-50 uppercase tracking-[0.2em]">
              Dashboard / Overview
            </span>
          </div>
          <div className="flex items-center gap-6">
            <div className="relative hidden sm:block">
              <input
                className="bg-white neo-border-thin focus:neo-shadow-md outline-none px-4 py-2 w-64 no-round"
                placeholder="Global search..."
                type="text"
              />
            </div>
            <div className="flex items-center gap-4">
              <button className="material-symbols-outlined p-2 hover:bg-secondary-container transition-colors">notifications</button>
              <button className="material-symbols-outlined p-2 hover:bg-secondary-container transition-colors">settings</button>
            </div>
          </div>
        </header>

        {/* Dynamic Content */}
        <div className="p-8 space-y-8 max-w-7xl mx-auto w-full flex-grow">
          <Outlet />
        </div>

        {/* Footer Log */}
        <div className="w-full p-4 neo-border-thick bg-surface-container-high flex flex-wrap gap-8 items-center font-label-sm overflow-x-auto whitespace-nowrap mt-auto">
          <div className="flex items-center gap-2"><span className="w-2 h-2 bg-green-500"></span> ENGINE_OK</div>
          <div className="ml-auto flex items-center gap-4">
            <span className="">STAY AGGRESSIVE.</span>
            <span className="font-black">RESEARCH RADAR v4.2 &copy; 2024</span>
          </div>
        </div>
      </main>

      {/* Mobile Navigation Shell */}
      <nav className="md:hidden fixed bottom-0 left-0 w-full bg-surface border-t-4 border-black grid grid-cols-5 z-50">
        <Link to="/" className="flex flex-col items-center py-3 border-r-2 border-black bg-primary text-white">
          <span className="material-symbols-outlined">dashboard</span>
          <span className="text-[10px] font-black uppercase mt-1">Home</span>
        </Link>
        <Link to="/papers" className="flex flex-col items-center py-3 border-r-2 border-black">
          <span className="material-symbols-outlined">description</span>
          <span className="text-[10px] font-black uppercase mt-1">Papers</span>
        </Link>
      </nav>
    </div>
  );
}
