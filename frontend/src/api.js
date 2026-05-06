const BASE = ""

export const getProducts = () =>
  fetch(`${BASE}/products`).then(r => r.json())

export const addProduct = (url, target_price) =>
  fetch(`${BASE}/products/add`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ url, target_price })
  }).then(r => r.json())

export const deleteProduct = (id) =>
  fetch(`${BASE}/products/${id}`, { method: "DELETE" }).then(r => r.json())

export const updateTarget = (id, target_price) =>
  fetch(`${BASE}/products/${id}/update`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ target_price })
  }).then(r => r.json())

export const runCheck = () =>
  fetch(`${BASE}/run-check`, { method: "POST" }).then(r => r.json())