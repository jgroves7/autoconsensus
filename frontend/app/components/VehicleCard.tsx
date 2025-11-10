import Link from 'next/link';

export default function VehicleCard({ v }: { v: any }) {
  return (
    <Link href={`/vehicle/${v.id}`} className="block">
      <div className="p-4 bg-white rounded-2xl shadow border">
        <div className="text-lg font-semibold">{v.year} {v.make} {v.model}{v.trim ? ` ${v.trim}`: ''}</div>
        <div className="text-sm opacity-70">View details & reviews →</div>
      </div>
    </Link>
  );
}

