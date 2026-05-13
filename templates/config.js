/**
 * ToolShop - Cấu hình API
 * 
 * ⚠️ KHI ĐỔI LINK NGROK: Chỉ cần sửa dòng NGROK_URL bên dưới
 * Tất cả các trang sẽ tự động dùng link mới
 * 
 * Mặc định dùng localhost:8000 (chạy local)
 * Nếu dùng ngrok, đổi NGROK_URL thành link ngrok của bạn
 */

// ======= CẤU HÌNH - CHỈ SỬA DÒNG NÀY =======
const NGROK_URL = 'https://garnett-overhaughty-subacridly.ngrok-free.dev';
// ============================================

// API base URL (không cần sửa)
const API_BASE_URL = NGROK_URL + '/api';

// Header bắt buộc cho ngrok free (tự động thêm nếu dùng ngrok)
const NGROK_HEADERS = NGROK_URL.includes('ngrok') ? {
    'ngrok-skip-browser-warning': 'true'
} : {};

// Helper fetch có sẵn header ngrok
async function apiFetch(url, options = {}) {
    const headers = {
        ...NGROK_HEADERS,
        ...(options.headers || {})
    };
    return fetch(API_BASE_URL + url, { ...options, headers });
}

// Helper fetch có token auth
async function apiAuth(url, options = {}) {
    const token = localStorage.getItem('token');
    const headers = {
        'Content-Type': 'application/json',
        'Authorization': `Token ${token}`,
        ...NGROK_HEADERS,
        ...(options.headers || {})
    };
    return fetch(API_BASE_URL + url, { ...options, headers });
}

// Helper lấy URL ảnh đúng
function getImageUrl(imagePath) {
    if (!imagePath) return 'https://placehold.co/300x200?text=ToolShop';
    if (imagePath.startsWith('http')) return imagePath;
    return NGROK_URL + imagePath;
}