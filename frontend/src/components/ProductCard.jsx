export default function ProductCard({ product, onDelete, onEdit }) {
  const { id, title, target_price, lowest_recorded, last_alerted } = product
  const current = lowest_recorded
  const hit = current !== null && current <= target_price
  const diff = current !== null ? (current - target_price).toFixed(0) : null

  return (
    <div className={`card ${hit ? "target-hit" : ""}`}>
      {/* Header row */}
      <div className="card-header">
        <span className={`badge ${hit ? "badge-green" : "badge-gray"}`}>
          {hit ? "✓ Target Hit" : "Tracking"}
        </span>
        <div className="card-actions">
          <button className="icon-btn edit" onClick={() => onEdit(product)} title="Edit target">
            <span className="material-symbols-outlined" style={{ fontSize: 18 }}>edit</span>
          </button>
          <button className="icon-btn delete" onClick={() => onDelete(id)} title="Delete">
            <span className="material-symbols-outlined" style={{ fontSize: 18 }}>delete</span>
          </button>
        </div>
      </div>

      {/* Title */}
      <div>
        <p className="card-title" title={title}>{title}</p>
        <p className="card-source">Amazon.in</p>
      </div>

      {/* Prices */}
      <div className="card-prices">
        <div>
          <p className="price-label">Lowest Recorded</p>
          <p className={`price-value ${hit ? "primary" : "dark"}`}>
            {current !== null ? `₹${current.toLocaleString("en-IN")}` : "—"}
          </p>
        </div>
        <div style={{ textAlign: "right" }}>
          <p className="price-label">Target</p>
          <p className="price-value muted">₹{target_price.toLocaleString("en-IN")}</p>
        </div>
      </div>

      {/* Footer */}
      <div className="card-footer">
        {hit ? (
          <span className="footer-status green">
            <span className="material-symbols-outlined" style={{ fontSize: 16 }}>check_circle</span>
            Target reached!
          </span>
        ) : (
          <span className="footer-status muted">
            {diff !== null ? `₹${Math.abs(diff).toLocaleString("en-IN")} away` : "No data yet"}
          </span>
        )}
        <span className="footer-meta">
          {last_alerted ? `Alerted ${last_alerted}` : "Not alerted yet"}
        </span>
      </div>
    </div>
  )
}