import { useState } from "react"

export default function EditModal({ product, onClose, onSubmit, loading }) {
  const [target, setTarget] = useState(product.target_price)

  return (
    <div className="modal-overlay" onClick={e => e.target === e.currentTarget && onClose()}>
      <div className="modal" style={{ maxWidth: 400 }}>
        <div className="modal-header">
          <h2>Update Target</h2>
          <button className="modal-close" onClick={onClose}>
            <span className="material-symbols-outlined">close</span>
          </button>
        </div>

        <p style={{ fontSize: 13, color: "var(--on-surface-variant)", marginBottom: 20, lineHeight: 1.5 }}>
          {product.title.slice(0, 80)}...
        </p>

        <div className="form-group">
          <label className="form-label">New Target Price (₹)</label>
          <div className="input-wrapper">
            <span className="input-prefix">₹</span>
            <input
              className="form-input"
              type="number"
              value={target}
              onChange={e => setTarget(e.target.value)}
              onKeyDown={e => e.key === "Enter" && onSubmit(product.id, parseFloat(target))}
              autoFocus
            />
          </div>
        </div>

        <div className="modal-actions">
          <button className="btn-ghost" onClick={onClose}>Cancel</button>
          <button
            className="btn-primary"
            onClick={() => onSubmit(product.id, parseFloat(target))}
            disabled={loading || !target}
          >
            {loading ? "Saving..." : "Save"}
          </button>
        </div>
      </div>
    </div>
  )
}