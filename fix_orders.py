import re

file_path = r"c:\Users\Hieu\Downloads\WEB b2\templates\orders.html"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# I will find the part after the first `return;` inside loadOrders
# Let's locate the try block start
start_marker = "        try {"
end_marker = "    window.onclick = (e) => {"

start_idx = content.find(start_marker)
end_idx = content.find(end_marker)

if start_idx != -1 and end_idx != -1:
    before = content[:start_idx]
    after = content[end_idx:]
    
    new_try_block = """        try {
            const response = await fetch(`${API_BASE_URL}/my-orders/`, {
                headers: { 
                    'Authorization': `Token ${token}`,
                    'Content-Type': 'application/json',
                    'ngrok-skip-browser-warning': 'true'
                }
            });

            if (response.status === 401) {
                localStorage.removeItem('token');
                localStorage.removeItem('user');
                container.innerHTML = `
                    <div class="empty-orders">
                        <div style="font-size:4rem;">🔒</div>
                        <h3 style="margin:1rem 0;">Phiên đăng nhập đã hết hạn</h3>
                        <p>Vui lòng đăng nhập lại để tiếp tục</p>
                        <a href="login.html?redirect=orders.html" class="btn-login">Đăng nhập lại</a>
                    </div>`;
                return;
            }

            if (!response.ok) throw new Error(`Lỗi HTTP: ${response.status}`);

            const orders = await response.json();

            if (!orders || orders.length === 0) {
                container.innerHTML = `
                    <div class="empty-orders">
                        <div style="font-size:4rem;">📦</div>
                        <h3 style="margin:1rem 0;">Chưa có đơn hàng nào</h3>
                        <p>${user ? `Chào ${user}, hãy mua sắm ngay!` : 'Hãy mua sắm để có đơn hàng đầu tiên'}</p>
                        <a href="products.html" class="btn-shop">Mua sắm ngay</a>
                    </div>`;
                return;
            }

            let html = '<div class="orders-grid">';
            for (let order of orders) {
                const orderDate = order.created_at ? new Date(order.created_at).toLocaleDateString('vi-VN') : 'Chưa có ngày';
                const isPaid = order.is_paid;
                html += `
                    <div class="order-card">
                        <div class="order-header">
                            <span class="order-id">#${order.id}</span>
                            <span class="order-status status-${order.status || 'pending'}">${order.status_display || (isPaid ? 'Đã thanh toán' : 'Chờ xử lý')}</span>
                        </div>
                        <div class="order-date">📅 ${orderDate}</div>
                        <div class="order-info">
                            <p>👤 ${order.customer_name || user || 'Khách hàng'}</p>
                            <p>📧 ${order.email || 'Chưa có email'}</p>
                            <p>📍 ${order.address || 'Chưa có địa chỉ'}</p>
                        </div>
                        <div class="order-total">💰 Tổng: ${Math.round(order.total_price || 0).toLocaleString('vi-VN')} ₫</div>
                        <div style="display:flex; gap:10px; flex-wrap:wrap; margin-top:10px;">
                            <button class="btn-view-detail" style="flex:1;" onclick="viewOrderDetail(${order.id})">Xem chi tiết</button>
                            ${order.status === 'pending' ? `<button class="btn-view-detail" style="flex:1; background:#fee2e2; color:#991b1b;" onclick="actionOrder(${order.id}, 'cancel')">Hủy đơn</button>` : ''}
                            ${order.status === 'shipping' ? `<button class="btn-view-detail" style="flex:1; background:#dcfce7; color:#166534;" onclick="actionOrder(${order.id}, 'receive')">Đã nhận hàng</button>` : ''}
                            ${order.status === 'delivered' ? `<button class="btn-view-detail" style="flex:1; background:#fef3c7; color:#92400e;" onclick="actionOrder(${order.id}, 'return')">Trả hàng</button>` : ''}
                            ${(order.status === 'cancelled' || order.status === 'delivered' || order.total_price === 0) ? `<button class="btn-view-detail" style="flex:1; background:#f3f4f6; color:#4b5563;" onclick="actionOrder(${order.id}, 'delete')">Xóa lịch sử</button>` : ''}
                        </div>
                    </div>`;
            }
            html += '</div>';
            container.innerHTML = html;

        } catch (error) {
            container.innerHTML = `
                <div class="empty-orders">
                    <div style="font-size:4rem;">⚠️</div>
                    <h3 style="margin:1rem 0;">Không thể tải đơn hàng</h3>
                    <p>${error.message}</p>
                    <button onclick="loadOrders()" style="margin-top:1rem; padding:0.75rem 2rem; background:#6366f1; color:white; border:none; border-radius:100px; cursor:pointer;">Thử lại</button>
                </div>`;
        }
    }

    function viewOrderDetail(orderId) {
        window.location.href = `${ORDER_DETAIL_PAGE}?id=${orderId}`;
    }

    async function actionOrder(orderId, actionType) {
        let confirmMsg = '';
        if (actionType === 'cancel') confirmMsg = 'Bạn có chắc chắn muốn hủy đơn hàng này không?';
        else if (actionType === 'receive') confirmMsg = 'Xác nhận bạn đã nhận được hàng?';
        else if (actionType === 'return') confirmMsg = 'Bạn muốn gửi yêu cầu trả hàng cho đơn này?';
        else if (actionType === 'delete') confirmMsg = 'Xóa đơn hàng này khỏi lịch sử của bạn?';

        if (!confirm(confirmMsg)) return;

        const token = getValidToken();
        try {
            const method = actionType === 'delete' ? 'DELETE' : 'POST';
            const res = await fetch(`${API_BASE_URL}/orders/${orderId}/${actionType}/`, {
                method: method,
                headers: { 
                    'Authorization': `Token ${token}`,
                    'ngrok-skip-browser-warning': 'true'
                }
            });
            const data = await res.json();
            if (res.ok) {
                showToast(data.message || 'Thành công');
                setTimeout(() => loadOrders(), 1000);
            } else {
                showToast(data.error || 'Có lỗi xảy ra', true);
            }
        } catch (e) {
            showToast('Không kết nối được server', true);
        }
    }

    function searchProduct() {
        const keyword = document.getElementById('searchInput').value.trim();
        if (keyword) window.location.href = `products.html?search=${encodeURIComponent(keyword)}`;
    }

    function updateUserMenu() {
        const user = localStorage.getItem('user');
        const token = getValidToken();
        const userNameSpan = document.getElementById('userName');
        const dropdown = document.getElementById('dropdown');
        const userMenu = document.getElementById('userMenu');

        if (user && token) {
            userNameSpan.innerHTML = `👤 ${user} ▼`;
            userMenu.onclick = (e) => { e.stopPropagation(); dropdown.classList.toggle('show'); };
        } else {
            userNameSpan.innerHTML = '<a href="login.html" style="color:white; text-decoration:none;">🔑 Đăng nhập</a>';
            userMenu.onclick = null;
        }
    }

    function logout() {
        localStorage.clear();
        showToast('Đã đăng xuất');
        setTimeout(() => window.location.reload(), 1000);
    }

"""
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(before + new_try_block + after)
    print("Fixed orders.html")
else:
    print("Markers not found.")
