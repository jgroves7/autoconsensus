async function getData(id: string) {
  const API = process.env.NEXT_PUBLIC_API_BASE || 'http://localhost:8000';
  const [vRes, rRes] = await Promise.all([
    fetch(`${API}/vehicles/${id}`, { cache: 'no-store' }),
    fetch(`${API}/vehicles/${id}/reviews`, { cache: 'no-store' })
  ]);
  return { vehicle: await vRes.json(), reviews: await rRes.json() };
}

export default async function VehiclePage({ params }: { params: { id: string }}) {
  const { vehicle, reviews } = await getData(params.id);
  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-semibold">{vehicle.year} {vehicle.make} {vehicle.model}</h1>
      <div className="grid gap-4">
        {reviews.map((r: any) => (
          <div key={r.id} className="p-4 bg-white rounded-2xl shadow border">
            {r.title && <div className="font-semibold">{r.title}</div>}
            <div className="text-sm opacity-70">{r.source_url}</div>
            {r.body && <p className="mt-2 text-sm leading-6">{r.body}</p>}
          </div>
        ))}
        {!reviews.length && <div className="opacity-70">No reviews yet.</div>}
      </div>
    </div>
  );
}

