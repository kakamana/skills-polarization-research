"use client";

import { useEffect, useState } from "react";

const API = process.env.NEXT_PUBLIC_API ?? "http://localhost:8000";

type Coef = {
  region: string;
  task: string;
  coef: number;
  ci_low: number;
  ci_high: number;
  n: number;
};

type Payload = {
  coefficients: Coef[];
  by_decade: { region: string; decade: number; polarization_index: number }[];
  polarization_index_series: { region: string; year: number; polarization_index: number }[];
  polarization_index_slope_per_region: Record<string, number>;
  disclaimer: string;
  window: { start: number; end: number; region: string };
};

const REGIONS = ["US", "UAE", "ALL"] as const;

export default function Home() {
  const [region, setRegion] = useState<(typeof REGIONS)[number]>("US");
  const [start, setStart] = useState(1980);
  const [end, setEnd] = useState(2020);
  const [data, setData] = useState<Payload | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    void load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  async function load() {
    setLoading(true);
    const res = await fetch(`${API}/polarization?start=${start}&end=${end}&region=${region}`);
    setData(await res.json());
    setLoading(false);
  }

  const taskLabel: Record<string, string> = {
    routine_cognitive_share: "Routine cognitive",
    routine_manual_share: "Routine manual",
    nonroutine_cognitive_share: "Nonroutine cognitive",
    nonroutine_manual_share: "Nonroutine manual",
  };

  return (
    <main className="min-h-screen p-8 max-w-5xl mx-auto">
      <h1 className="text-3xl font-bold">Workplace Skills Polarization</h1>
      <p className="opacity-70 mb-6">
        Atalay et al. (2018) extended replication — US 1980-2020 vs UAE 2010-2024.
      </p>

      <div className="flex flex-wrap gap-3 mb-6 items-end">
        <label className="flex flex-col text-sm">
          <span className="opacity-70">Region</span>
          <select
            value={region}
            onChange={(e) => setRegion(e.target.value as (typeof REGIONS)[number])}
            className="border rounded-lg px-2 py-1"
          >
            {REGIONS.map((r) => <option key={r} value={r}>{r}</option>)}
          </select>
        </label>
        <label className="flex flex-col text-sm">
          <span className="opacity-70">Start year</span>
          <input
            type="number" min={1980} max={2024} value={start}
            onChange={(e) => setStart(parseInt(e.target.value || "1980"))}
            className="border rounded-lg px-2 py-1 w-24"
          />
        </label>
        <label className="flex flex-col text-sm">
          <span className="opacity-70">End year</span>
          <input
            type="number" min={1980} max={2024} value={end}
            onChange={(e) => setEnd(parseInt(e.target.value || "2020"))}
            className="border rounded-lg px-2 py-1 w-24"
          />
        </label>
        <button
          onClick={load}
          disabled={loading}
          className="rounded-xl px-4 py-2 bg-black text-white disabled:opacity-50"
        >
          {loading ? "Loading..." : "Run"}
        </button>
      </div>

      {data && (
        <>
          <section>
            <h2 className="text-xl font-semibold mb-3">Trend coefficients (per year)</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {data.coefficients.map((c) => (
                <CoefBar key={`${c.region}-${c.task}`} c={c} label={taskLabel[c.task] ?? c.task} />
              ))}
            </div>
          </section>

          <section className="mt-8">
            <h2 className="text-xl font-semibold mb-3">Polarization-index series</h2>
            <PolarizationChart series={data.polarization_index_series} />
            <div className="mt-2 text-xs opacity-70">
              Slopes/yr —{" "}
              {Object.entries(data.polarization_index_slope_per_region)
                .map(([r, s]) => `${r}: ${s.toFixed(4)}`)
                .join(" · ")}
            </div>
          </section>

          <p className="mt-8 text-xs opacity-60 italic">{data.disclaimer}</p>
        </>
      )}
    </main>
  );
}

function CoefBar({ c, label }: { c: Coef; label: string }) {
  const max = 0.006;
  const pct = Math.min(Math.abs(c.coef) / max, 1) * 100;
  const sign = c.coef >= 0 ? "bg-emerald-500" : "bg-rose-500";
  return (
    <div className="rounded-2xl border p-4">
      <div className="flex justify-between text-sm">
        <span>{label}</span>
        <span className="font-mono">{c.coef.toFixed(4)}</span>
      </div>
      <div className="h-2 mt-2 bg-gray-100 rounded">
        <div className={`h-2 rounded ${sign}`} style={{ width: `${pct}%` }} />
      </div>
      <div className="text-xs opacity-60 mt-1">
        95% CI [{c.ci_low.toFixed(4)}, {c.ci_high.toFixed(4)}] · n={c.n}
      </div>
    </div>
  );
}

function PolarizationChart({
  series,
}: {
  series: { region: string; year: number; polarization_index: number }[];
}) {
  if (!series.length) return <div className="text-sm opacity-60">No series in window.</div>;
  const w = 720;
  const h = 200;
  const xs = series.map((p) => p.year);
  const ys = series.map((p) => p.polarization_index);
  const xmin = Math.min(...xs);
  const xmax = Math.max(...xs);
  const ymin = Math.min(...ys);
  const ymax = Math.max(...ys);
  const xx = (x: number) => ((x - xmin) / Math.max(xmax - xmin, 1)) * (w - 40) + 30;
  const yy = (y: number) => h - 20 - ((y - ymin) / Math.max(ymax - ymin, 1e-9)) * (h - 40);
  const byRegion = new Map<string, typeof series>();
  for (const p of series) {
    const arr = byRegion.get(p.region) ?? [];
    arr.push(p);
    byRegion.set(p.region, arr);
  }
  const palette: Record<string, string> = { US: "#0f766e", UAE: "#b45309" };
  return (
    <svg width={w} height={h} className="border rounded">
      {[...byRegion.entries()].map(([r, pts]) => (
        <polyline
          key={r}
          fill="none"
          stroke={palette[r] ?? "#444"}
          strokeWidth={2}
          points={pts.map((p) => `${xx(p.year)},${yy(p.polarization_index)}`).join(" ")}
        />
      ))}
    </svg>
  );
}
