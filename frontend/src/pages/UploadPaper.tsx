import React, { useState, useRef, useEffect } from 'react';

const PIPELINE_STEPS = [
  { label: 'VALIDATING PDF', status: 'waiting', progress: 0 },
  { label: 'EXTRACTING TEXT', status: 'waiting', progress: 0 },
  { label: 'ANALYZING CITATIONS', status: 'waiting', progress: 0 },
  { label: 'GENERATING SUMMARY', status: 'waiting', progress: 0 },
  { label: 'INDEXING EMBEDDINGS', status: 'waiting', progress: 0 },
];

export default function UploadPaper() {
  const [dragOver, setDragOver] = useState(false);
  const [file, setFile] = useState<File | null>(null);
  const [title, setTitle] = useState('');
  const [author, setAuthor] = useState('');
  const [date, setDate] = useState('');
  const [field, setField] = useState('Natural Language Processing');
  const [abstract, setAbstract] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const [submitStatus, setSubmitStatus] = useState<string | null>(null);
  const [pipelineSteps, setPipelineSteps] = useState(PIPELINE_STEPS);
  const [activeRunId, setActiveRunId] = useState<string | null>(null);
  const [lastRun, setLastRun] = useState<string | null>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    fetch('http://localhost:8000/api/pipeline')
      .then(res => res.json())
      .then(data => {
        if (data.last_run) {
          setLastRun(new Date(data.last_run).toLocaleString());
        }
      })
      .catch(console.error);
  }, []);

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    setDragOver(false);
    setFile(e.dataTransfer.files[0] ?? null);
  };

  useEffect(() => {
    if (!activeRunId) return;
    const interval = setInterval(() => {
      fetch(`http://localhost:8000/api/pipeline/progress/${encodeURIComponent(activeRunId)}`)
        .then(res => res.json())
        .then(data => {
          const progress = data.progress || 0;
          const status = data.status;

          // Map 0-100 to steps
          const newSteps = [
            { label: 'VALIDATING PDF', status: progress > 20 ? 'done' : progress > 0 ? 'active' : 'waiting', progress: progress > 20 ? 100 : Math.round((progress / 20) * 100) },
            { label: 'EXTRACTING TEXT', status: progress > 40 ? 'done' : progress > 20 ? 'active' : 'waiting', progress: progress > 40 ? 100 : Math.round(((progress - 20) / 20) * 100) },
            { label: 'ANALYZING CITATIONS', status: progress > 60 ? 'done' : progress > 40 ? 'active' : 'waiting', progress: progress > 60 ? 100 : Math.round(((progress - 40) / 20) * 100) },
            { label: 'GENERATING SUMMARY', status: progress > 80 ? 'done' : progress > 60 ? 'active' : 'waiting', progress: progress > 80 ? 100 : Math.round(((progress - 60) / 20) * 100) },
            { label: 'INDEXING EMBEDDINGS', status: status === 'Completed' ? 'done' : progress > 80 ? 'active' : 'waiting', progress: status === 'Completed' ? 100 : Math.round(((progress - 80) / 20) * 100) },
          ];

          setPipelineSteps(newSteps);

          if (status === 'Completed') {
            setActiveRunId(null);
            setSubmitStatus("Paper ingestion sequence completed successfully!");
            setTimeout(() => setSubmitStatus(null), 5000);
          }
        })
        .catch(console.error);
    }, 1000);
    return () => clearInterval(interval);
  }, [activeRunId]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) {
      setSubmitStatus("Please provide a PDF file.");
      return;
    }
    setSubmitting(true);
    setSubmitStatus("Submitting paper request...");

    const formData = new FormData();
    formData.append("file", file);
    formData.append("title", title);
    formData.append("author", author);
    formData.append("field", field);

    fetch('http://localhost:8000/api/upload', {
      method: 'POST',
      body: formData
    })
      .then(res => res.json())
      .then(data => {
        setSubmitStatus(data.message || "Paper upload initiated!");
        if (data.run_id) {
          setActiveRunId(data.run_id);
        }
        setTimeout(() => setSubmitStatus(null), 5000);
      })
      .catch(() => {
        setSubmitStatus("Failed to submit paper request.");
        setTimeout(() => setSubmitStatus(null), 5000);
      })
      .finally(() => setSubmitting(false));
  };

  return (
    <div className="space-y-6">
      <div className="border-b-4 border-black pb-4">
        <h2 className="font-headline-lg text-[48px] font-black uppercase leading-none">Upload Paper</h2>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Left: Upload + Metadata */}
        <div className="lg:col-span-2 space-y-6">
          {/* Drop Zone */}
          <div
            onDragOver={e => { e.preventDefault(); setDragOver(true); }}
            onDragLeave={() => setDragOver(false)}
            onDrop={handleDrop}
            onClick={() => inputRef.current?.click()}
            className={`border-4 border-dashed border-black p-12 flex flex-col items-center justify-center gap-4 cursor-pointer transition-all ${
              dragOver ? 'bg-secondary-container' : 'bg-white hover:bg-surface-container-high'
            }`}
          >
            <input ref={inputRef} type="file" accept=".pdf,.docx,.tex" className="hidden" onChange={e => setFile(e.target.files?.[0] ?? null)} />
            <div className="w-20 h-20 bg-black flex items-center justify-center">
              <span className="material-symbols-outlined text-white text-[40px]" style={{fontVariationSettings: "'FILL' 1"}}>cloud_upload</span>
            </div>
            <h3 className="font-headline-md text-[28px] font-black uppercase text-center">
              {file ? file.name : 'Drop Your Paper Here'}
            </h3>
            <p className="font-label-sm opacity-60 uppercase">PDF, DOCX or LaTeX up to 50MB</p>
            <button
              type="button"
              onClick={e => { e.stopPropagation(); inputRef.current?.click(); }}
              className="mt-2 px-8 py-3 bg-white text-black font-black uppercase neo-border-thick neo-shadow-sm hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all"
            >Browse Files</button>
          </div>

          {/* Metadata Form */}
          <div className="bg-white neo-border-thick neo-shadow-md p-8 space-y-6">
            <div className="border-b-2 border-black pb-2">
              <h3 className="text-[22px] font-black uppercase">Metadata Info</h3>
            </div>
            {submitStatus && (
              <div className="bg-yellow-100 neo-border-thick p-4 text-black font-label-sm uppercase flex items-center justify-between">
                <span>{submitStatus}</span>
                <button onClick={() => setSubmitStatus(null)} className="font-black">×</button>
              </div>
            )}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div className="space-y-2">
                <label className="font-label-sm uppercase">Document Title</label>
                <input value={title} onChange={e => setTitle(e.target.value)} placeholder="e.g. Attention Is All You Need" className="w-full p-3 neo-border-thin outline-none focus:neo-shadow-sm font-body-md" />
              </div>
              <div className="space-y-2">
                <label className="font-label-sm uppercase">Primary Author</label>
                <input value={author} onChange={e => setAuthor(e.target.value)} placeholder="e.g. Vaswani, A." className="w-full p-3 neo-border-thin outline-none focus:neo-shadow-sm font-body-md" />
              </div>
              <div className="space-y-2">
                <label className="font-label-sm uppercase">Publication Date</label>
                <input type="date" value={date} onChange={e => setDate(e.target.value)} className="w-full p-3 neo-border-thin outline-none focus:neo-shadow-sm font-body-md" />
              </div>
              <div className="space-y-2">
                <label className="font-label-sm uppercase">Field of Study</label>
                <input value={field} onChange={e => setField(e.target.value)} className="w-full p-3 neo-border-thin outline-none focus:neo-shadow-sm font-body-md" />
              </div>
            </div>
            <div className="space-y-2">
              <label className="font-label-sm uppercase">Initial Abstract <span className="opacity-50">(Optional)</span></label>
              <textarea value={abstract} onChange={e => setAbstract(e.target.value)} placeholder="Paste abstract text for faster indexing..." rows={4} className="w-full p-3 neo-border-thin outline-none focus:neo-shadow-sm font-body-md resize-none" />
            </div>
            <button
              onClick={handleSubmit}
              disabled={submitting}
              className="w-full bg-black text-white font-black uppercase py-4 neo-border-thick neo-shadow-md hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all disabled:opacity-50"
            >
              {submitting ? 'Submitting...' : 'Submit Paper'}
            </button>
          </div>
        </div>

        {/* Right: Processing Pipeline */}
        <div className="space-y-4">
          <div className="bg-white neo-border-thick neo-shadow-md p-6 space-y-4">
            <div className="border-b-2 border-black pb-2">
              <h3 className="text-[18px] font-black uppercase">Processing Pipeline</h3>
            </div>
            {pipelineSteps.map((step, i) => (
              <div key={i} className={`p-3 neo-border-thin flex items-center justify-between gap-3 ${
                step.status === 'done' ? 'bg-black text-white' :
                step.status === 'active' ? 'bg-surface-container-high' :
                'opacity-40'
              }`}>
                <div className="flex items-center gap-2">
                  <span className="material-symbols-outlined text-[18px]" style={step.status === 'done' ? {fontVariationSettings: "'FILL' 1"} : {}}>
                    {step.status === 'done' ? 'check_circle' : step.status === 'active' ? 'pending' : 'radio_button_unchecked'}
                  </span>
                  <span className="font-label-sm uppercase">{step.label}</span>
                </div>
                <span className="font-label-sm">{step.status === 'done' ? 'DONE' : step.status === 'active' ? `${step.progress}%` : 'WAITING'}</span>
              </div>
            ))}
          </div>

          <div className="bg-yellow-50 neo-border-thick p-4 space-y-1">
            <p className="font-label-sm font-black">SYSTEM NOTE:</p>
            <p className="font-label-sm opacity-70">Pipeline is operating at peak capacity. Average ingestion time: 42s per 50 pages.</p>
          </div>

          <div className="bg-black text-white neo-border-thick p-6 flex flex-col items-center justify-center gap-3 min-h-[160px]">
            <span className="material-symbols-outlined text-[40px]">history</span>
            <span className="font-label-sm opacity-70 uppercase">Last Pipeline Run</span>
            <span className="font-headline-md font-black uppercase text-center">{lastRun || "No runs yet"}</span>
          </div>
        </div>
      </div>
    </div>
  );
}
