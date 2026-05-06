import { useState } from "react"

export default function AddModal({ onClose, onSubmit, loading }) {
  const [url, setUrl] = useState("")
  const [target, setTarget] = useState("")

  const handleSubmit = () => {
    if (!url.trim() || !target) return
    onSubmit(url.trim(), parseFloat(target))
  }

  return (
    <div className="modal-overlay" onClick={e => e.target === e.currentTarget && onClose()}>
      <div className="modal">
        <div className="modal-header">
          <h2>Add Product</h2>
          <button className="modal-close" onClick={onClose}>
            <span className="material-symbols-outlined">close</span>
          </button>
        </div>

        <div className="form-group">
          <label className="form-label">Amazon URL</label>
          <div className="input-wrapper">
            <span className="material-symbols-outlined input-icon" style={{ fontSize: 20 }}>link</span>
            <input
              className="form-input"
              type="text"
              placeholder="https://www.amazon.in/dp/..."
              value={url}
              onChange={e => setUrl(e.target.value)}
              autoFocus
            />
          </div>
        </div>

        <div className="form-group">
          <label className="form-label">Target Price (₹)</label>
          <div className="input-wrapper">
            <span className="input-prefix">₹</span>
            <input
              className="form-input"
              type="number"
              placeholder="6500"
              value={target}
              onChange={e => setTarget(e.target.value)}
              onKeyDown={e => e.key === "Enter" && handleSubmit()}
            />
          </div>
        </div>

        <div className="form-hint">
          <span className="material-symbols-outlined" style={{ fontSize: 20, color: "var(--primary)", flexShrink: 0 }}>info</span>
          <p>Cron checks prices every 6 hours and emails you when target is hit. You can also trigger a manual check anytime.</p>
        </div>

        <div className="modal-actions">
          <button className="btn-ghost" onClick={onClose}>Cancel</button>
          <button
            className="btn-primary"
            onClick={handleSubmit}
            disabled={loading || !url.trim() || !target}
          >
            {loading ? "Adding..." : "Add Product"}
          </button>
        </div>
      </div>
    </div>
  )
}