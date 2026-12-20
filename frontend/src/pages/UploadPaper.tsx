import React, { useState, useRef } from 'react';
import { API_BASE } from '../config';

export default function UploadPaper() {
  const [dragOver, setDragOver] = useState(false);
  const [file, setFile] = useState<File | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [submitStatus, setSubmitStatus] = useState<string | null>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    setDragOver(false);
    const droppedFile = e.dataTransfer.files[0];
    if (droppedFile && droppedFile.type === 'application/pdf') {
      setFile(droppedFile);
    } else {
      setSubmitStatus("Only PDF files are supported.");
    }
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) {
      setSubmitStatus("Please provide a PDF file.");
      return;
    }
    setSubmitting(true);
    setSubmitStatus("Uploading PDF paper...");

    const formData = new FormData();
    formData.append("file", file);

    fetch(`${API_BASE}/api/upload`, {
      method: 'POST',
      body: formData
    })
      .then(async res => {
        const data = await res.json();
        if (res.ok) {
          setSubmitStatus("Paper uploaded successfully. Summary will be generated later.");
          setFile(null);
        } else {
          setSubmitStatus(data.detail || "Upload failed.");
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
    <div className="space-y-6 text-black">
      <div className="border-b-4 border-black pb-4">
        <h2 className="font-headline-lg text-[48px] font-black uppercase leading-none">Upload Paper</h2>
      </div>

      <div className="bg-white neo-border-thick neo-shadow-md p-8 space-y-6">
        <div
          onDragOver={e => { e.preventDefault(); setDragOver(true); }}
          onDragLeave={() => setDragOver(false)}
          onDrop={handleDrop}
          onClick={() => inputRef.current?.click()}
          className={`border-4 border-dashed border-black p-12 flex flex-col items-center justify-center gap-4 cursor-pointer transition-all ${
            dragOver ? 'bg-secondary-container' : 'bg-white hover:bg-surface-container-high'
          }`}
        >
          <input
            ref={inputRef}
            type="file"
            accept=".pdf"
            className="hidden"
            onChange={e => {
              const f = e.target.files?.[0];
              if (f) setFile(f);
            }}
          />
          <div className="w-20 h-20 bg-black flex items-center justify-center">
            <span className="material-symbols-outlined text-white text-[40px]" style={{fontVariationSettings: "'FILL' 1"}}>cloud_upload</span>
          </div>
          <h3 className="font-headline-md text-[28px] font-black uppercase text-center">
            {file ? file.name : 'Drop Your PDF Paper Here'}
          </h3>
          <p className="font-label-sm opacity-60 uppercase">PDF files only</p>
          <button
            type="button"
            onClick={e => { e.stopPropagation(); inputRef.current?.click(); }}
            className="mt-2 px-8 py-3 bg-white text-black font-black uppercase neo-border-thick neo-shadow-sm hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all"
          >Browse PDF</button>
        </div>

        {submitStatus && (
          <div className="bg-yellow-100 neo-border-thick p-4 text-black font-label-sm uppercase flex items-center justify-between">
            <span>{submitStatus}</span>
            <button onClick={() => setSubmitStatus(null)} className="font-black">×</button>
          </div>
        )}

        <button
          onClick={handleSubmit}
          disabled={submitting || !file}
          className="w-full bg-black text-white font-black uppercase py-4 neo-border-thick neo-shadow-md hover:translate-x-1 hover:translate-y-1 hover:shadow-none transition-all disabled:opacity-50"
        >
          {submitting ? 'Uploading...' : 'Upload PDF'}
        </button>
      </div>
    </div>
  );
}
