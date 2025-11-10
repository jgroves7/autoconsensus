'use client';
import { useState } from 'react';

export default function SearchBar({ onSearch }: { onSearch: (q: string) => void }) {
  const [q, setQ] = useState("");
  return (
    <div className="flex gap-2 items-center">
      <input className="border rounded-2xl px-4 py-2 w-full" placeholder="Search by make/model (e.g., Honda Civic)" value={q} onChange={e=>setQ(e.target.value)} />
      <button onClick={()=>onSearch(q)} className="px-4 py-2 rounded-2xl shadow bg-white border">Search</button>
    </div>
  );
}

