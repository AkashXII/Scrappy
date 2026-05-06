import { useState, useEffect } from "react"
import Navbar from "./components/Navbar"
import ProductCard from "./components/ProductCard"
import AddModal from "./components/AddModal"
import EditModal from "./components/EditModal"
import { getProducts, addProduct, deleteProduct, updateTarget, runCheck } from "./api"
import "./index.css"

export default function App() {
  const [products, setProducts] = useState([])
  const [showAdd, setShowAdd] = useState(false)
  const [editProduct, setEditProduct] = useState(null)
  const [loading, setLoading] = useState(false)
  const [checking, setChecking] = useState(false)
  const [toast, setToast] = useState(null)

  const fetchProducts = () =>
    getProducts().then(setProducts).catch(() => showToast("Could not connect to backend"))

  useEffect(() => { fetchProducts() }, [])

  const showToast = (msg) => {
    setToast(msg)
    setTimeout(() => setToast(null), 3000)
  }

  const handleAdd = async (url, target_price) => {
    setLoading(true)
    try {
      const res = await addProduct(url, target_price)
      if (res.detail || res.error) {
        showToast(`Error: ${res.detail || res.error}`)
        return
      }
      showToast(`✓ Added: ${res.title?.slice(0, 40)}...`)
      setShowAdd(false)
      fetchProducts()
    } catch {
      showToast("Failed to add product")
    } finally {
      setLoading(false)
    }
  }

  const handleDelete = async (id) => {
    if (!confirm("Remove this product from tracking?")) return
    await deleteProduct(id)
    showToast("Product removed")
    fetchProducts()
  }

  const handleEdit = async (id, target_price) => {
    setLoading(true)
    try {
      await updateTarget(id, target_price)
      showToast("✓ Target updated!")
      setEditProduct(null)
      fetchProducts()
    } finally {
      setLoading(false)
    }
  }

  const handleRunCheck = async () => {
    setChecking(true)
    try {
      await runCheck()
      showToast("✓ Price check complete!")
      fetchProducts()
    } catch {
      showToast("Check failed")
    } finally {
      setChecking(false)
    }
  }

  return (
    <>
      <Navbar onAdd={() => setShowAdd(true)} onRunCheck={handleRunCheck} checking={checking} />

      <main className="main">
        <div className="container">
          <div className="page-header">
            <h1>Dashboard</h1>
            <p>
              {products.length > 0
                ? `Monitoring ${products.length} product${products.length !== 1 ? "s" : ""}`
                : "No products tracked yet — add one to get started"}
            </p>
          </div>

          <div className="product-grid">
            {products.map(p => (
              <ProductCard
                key={p.id}
                product={p}
                onDelete={handleDelete}
                onEdit={setEditProduct}
              />
            ))}

            <button className="add-card" onClick={() => setShowAdd(true)}>
              <div className="add-icon">
                <span className="material-symbols-outlined">add</span>
              </div>
              <p>Track a product</p>
              <span>Paste an Amazon URL to start</span>
            </button>
          </div>
        </div>
      </main>

      {showAdd && (
        <AddModal
          onClose={() => setShowAdd(false)}
          onSubmit={handleAdd}
          loading={loading}
        />
      )}

      {editProduct && (
        <EditModal
          product={editProduct}
          onClose={() => setEditProduct(null)}
          onSubmit={handleEdit}
          loading={loading}
        />
      )}

      {toast && <div className="toast">{toast}</div>}
    </>
  )
}