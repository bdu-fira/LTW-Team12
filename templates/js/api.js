// api.js
const API_BASE_URL = `http://${window.location.hostname}:8000/api`;

// Lấy session_id
function getSessionId() {
    let sessionId = localStorage.getItem('session_id');
    if (!sessionId) {
        sessionId = 'session_' + Date.now();
        localStorage.setItem('session_id', sessionId);
    }
    return sessionId;
}

// Lấy danh sách sản phẩm từ backend
async function getProducts() {
    try {
        const response = await fetch(`${API_BASE_URL}/products/`);
        return await response.json();
    } catch (error) {
        console.error('Lỗi khi lấy sản phẩm:', error);
        return [];
    }
}

// Thêm vào giỏ hàng
async function addToCart(productId, quantity = 1) {
    const sessionId = getSessionId();
    try {
        const response = await fetch(`${API_BASE_URL}/cart-admin/`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                product: productId,
                quantity: quantity,
                session_id: sessionId
            })
        });
        return await response.json();
    } catch (error) {
        console.error('Lỗi khi thêm vào giỏ:', error);
        return null;
    }
}

// Lấy giỏ hàng
async function getCart() {
    const sessionId = getSessionId();
    try {
        const response = await fetch(`${API_BASE_URL}/my-cart/?session_id=${sessionId}`);
        return await response.json();
    } catch (error) {
        console.error('Lỗi khi lấy giỏ hàng:', error);
        return [];
    }
}