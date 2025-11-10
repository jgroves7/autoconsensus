'use client';
import { useState, useEffect } from 'react';
import SearchBar from './components/SearchBar';
import VehicleCard from './components/VehicleCard';

const API = process.env.NEXT_PUBLIC_API_BASE || 'http://localhost:8000';

export default function Home() {
  const [items, setItems] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  async function doSearch(q = '') {
    setLoading(true);
    const res = await fetch(`${API}/vehicles?q=${encodeURIComponent(q)}`);
    setItems(await res.json());
    setLoading(false);
  }

  useEffect(()=>{ doSearch('toyota'); },[]);

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">AutoConsensus</h1>
      <p className="opacity-80">Quickly gauge real‑world issues from owner reports across the web.</p>
      <SearchBar onSearch={doSearch} />
      {loading && <div>Loading…</div>}
      <div className="grid gap-4 md:grid-cols-2">
        {items.map(v=> <VehicleCard key={v.id} v={v} />)}
      </div>
    </div>
  );
}

