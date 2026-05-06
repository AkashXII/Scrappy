export default function Navbar({ onAdd, onRunCheck, checking }) {
  return (
    <nav className="navbar">
      <span className="navbar-logo">Scrappy</span>
      <div className="navbar-actions">
        <button className="btn-outline" onClick={onRunCheck} disabled={checking}>
          {checking ? "Checking..." : "Run Price Check"}
        </button>
        <button className="btn-primary" onClick={onAdd}>
          + Add Product
        </button>
      </div>
    </nav>
  )
}