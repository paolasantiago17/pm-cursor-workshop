/**
 * WKT-105: Reports tab performance — large dataset rendering.
 */
import React, { useMemo, useState } from "react";

interface ReportRow {
  id: string;
  metric: string;
  value: number;
}

export function ReportsTab({ rows }: { rows: ReportRow[] }) {
  const [filter, setFilter] = useState("");
  const visible = useMemo(
    () => rows.filter((r) => r.metric.toLowerCase().includes(filter.toLowerCase())),
    [rows, filter]
  );

  return (
    <div className="reports-tab" data-ticket="WKT-105">
      <input
        type="search"
        placeholder="Filter metrics…"
        value={filter}
        onChange={(e) => setFilter(e.target.value)}
      />
      <table>
        <thead>
          <tr>
            <th>Metric</th>
            <th>Value</th>
          </tr>
        </thead>
        <tbody>
          {visible.map((r) => (
            <tr key={r.id}>
              <td>{r.metric}</td>
              <td>{r.value}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default ReportsTab;
