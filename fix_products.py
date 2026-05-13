import os

file_path = r"c:\Users\Hieu\Downloads\WEB b2\templates\products.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# We know the content from line 1045 is broken:
# "            <button class="category-btn" data-category="maytinh">\n                <i class="fas fa-calculator"></i> Máy tính\n    }\n"
# It deleted a lot. Let's truncate everything from that point and rebuild it.

broken_marker = '            <button class="category-btn" data-category="maytinh">\n                <i class="fas fa-calculator"></i> Máy tính'
start_idx = content.find(broken_marker)

if start_idx != -1:
    good_part = content[:start_idx + len(broken_marker)]
    
    rest_of_html = """
            </button>
            <button class="category-btn" data-category="dungcu">
                <i class="fas fa-scissors"></i> Dụng cụ
            </button>
            <button class="category-btn" data-category="vanphong">
                <i class="fas fa-briefcase"></i> Văn phòng
            </button>
        </div>
        <div class="search-sort">
            <input type="text" id="productSearch" placeholder="🔍 Tìm kiếm sản phẩm..." class="search-input">
            <select id="sortSelect" class="sort-select">
                <option value="default">Sắp xếp theo</option>
                <option value="price-asc">Giá tăng dần</option>
                <option value="price-desc">Giá giảm dần</option>
                <option value="name-asc">Tên A-Z</option>
            </select>
            <input type="number" id="minPrice" placeholder="Giá từ..." class="search-input" style="max-width: 120px;" min="0">
            <input type="number" id="maxPrice" placeholder="Đến giá..." class="search-input" style="max-width: 120px;" min="0">
            <input type="number" id="itemsLimit" placeholder="SP/Trang" class="search-input" style="max-width: 100px;" value="12" min="1">
            <button onclick="filterAndSortProducts()" style="padding: 0.875rem 1.5rem; border:none; background: linear-gradient(135deg, #6366f1, #ec489a); color:white; border-radius:12px; cursor:pointer; font-weight:bold;">Lọc</button>
        </div>
    </div>
    
    <div class="products" id="product-list">
        <div style="text-align:center; padding:3rem;">
            <div class="loading-spinner"></div>
            <p>Đang tải sản phẩm...</p>
        </div>
    </div>
</div>

<footer class="footer">
    <div class="footer-container">
        <div class="footer-box">
            <h3>✨ ToolShop</h3>
            <p>Dụng cụ học tập chất lượng cao</p>
            <div class="social-links">
                <a href="#"><i class="fab fa-facebook"></i></a>
                <a href="#"><i class="fab fa-instagram"></i></a>
                <a href="#"><i class="fab fa-youtube"></i></a>
            </div>
        </div>
        <div class="footer-box">
            <h3>Hỗ trợ</h3>
            <p>📞 Hotline: 0399881064</p>
            <p>📧 Email: 24050034@student.bdu.edu.vn</p>
        </div>
        <div class="footer-box">
            <h3>Địa chỉ</h3>
            <p>📍 123 Nguyễn Huệ, TP.HCM</p>
        </div>
    </div>
    <p class="copyright">© 2026 ToolShop. All rights reserved.</p>
</footer>

<script>
    let allProducts = [];
    let currentCategory = 'all';

    function showToast(message, isError = false) {
        const toast = document.createElement('div');
        toast.className = `toast ${isError ? 'toast-error' : 'toast-success'}`;
        toast.innerHTML = `<span>${isError ? '❌' : '✅'}</span><span>${message}</span>`;
        document.body.appendChild(toast);
        setTimeout(() => toast.classList.add('show'), 10);
        setTimeout(() => {
            toast.classList.remove('show');
            setTimeout(() => toast.remove(), 300);
        }, 2800);
    }

    function getSessionId() {
        let sessionId = localStorage.getItem('session_id');
        if (!sessionId) {
            sessionId = 'session_' + Date.now();
            localStorage.setItem('session_id', sessionId);
        }
        return sessionId;
    }

    function getDiscountedPrice(originalPrice) {
        const discountPercent = Math.floor(Math.random() * 40) + 10;
        const discountedPrice = Math.floor(originalPrice * (1 - discountPercent / 100));
        return { discountedPrice, discountPercent, oldPrice: originalPrice };
    }

    function getProductCategory(productName) {
        const name = productName.toLowerCase();
        if (name.includes('bút') || name.includes('pen') || name.includes('viết')) return 'but';
        if (name.includes('vở') || name.includes('sách') || name.includes('book') || name.includes('tập')) return 'vo';
        if (name.includes('thước') || name.includes('ruler')) return 'thuoc';
        if (name.includes('máy tính') || name.includes('casio') || name.includes('calculator')) return 'maytinh';
        if (name.includes('kéo') || name.includes('scissors') || name.includes('gọt')) return 'dungcu';
        if (name.includes('bìa') || name.includes('folder') || name.includes('kẹp')) return 'vanphong';
        return 'vanphong';
    }

    async function getProducts() {
        try {
            const response = await fetch(`${API_BASE_URL}/products/`, { headers: { 'ngrok-skip-browser-warning': 'true' } });
            const products = await response.json();
            return products.map(product => ({
                ...product,
                ...getDiscountedPrice(product.price),
                category: getProductCategory(product.name)
            }));
        } catch (error) {
            console.error('Lỗi:', error);
            return [];
        }
    }

    async function addToCart(productId) {
        const sessionId = getSessionId(); 
        try {
            const response = await fetch(`${API_BASE_URL}/cart-admin/`, { 
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    product_id: productId,
                    session_id: sessionId,
                    quantity: 1
                })
            });
            const data = await response.json();
            if (response.ok) {
                return data; 
            } else {
                console.error('Lỗi thêm giỏ:', data);
                return null;
            }
        } catch (error) {
            console.error('Lỗi kết nối:', error);
            return null;
        }
    }

    async function getCart() {
        const sessionId = getSessionId();
        try {
            const response = await fetch(`${API_BASE_URL}/my-cart/?session_id=${sessionId}`, { headers: { 'ngrok-skip-browser-warning': 'true' } });
            const data = await response.json();
            return Array.isArray(data) ? data : [];
        } catch (error) {
            return [];
        }
    }

    async function updateCartCount() {
        const cart = await getCart();
        const total = cart.reduce((sum, item) => sum + (item.quantity || 1), 0);
        const el = document.getElementById("cart-count");
        if (el) el.innerHTML = total;
    }

    async function handleAddToCart(productId) {
        const result = await addToCart(productId);
        if (result && result.id) {
            showToast('Đã thêm vào giỏ hàng!');
            updateCartCount();
        } else {
            showToast('Có lỗi xảy ra!', true);
        }
    }

    async function loadProducts() {
        allProducts = await getProducts();
        filterAndSortProducts();
    }

    function filterAndSortProducts() {
        const searchTerm = document.getElementById('productSearch')?.value.toLowerCase() || '';
        const sortBy = document.getElementById('sortSelect')?.value || 'default';
        const minPriceStr = document.getElementById('minPrice')?.value;
        const maxPriceStr = document.getElementById('maxPrice')?.value;
        const limitStr = document.getElementById('itemsLimit')?.value;
        
        const minPrice = minPriceStr ? parseFloat(minPriceStr) : 0;
        const maxPrice = maxPriceStr ? parseFloat(maxPriceStr) : Infinity;
        const limit = limitStr ? parseInt(limitStr) : 100;

        let filtered = [...allProducts];
        
        if (searchTerm) {
            filtered = filtered.filter(p => p.name.toLowerCase().includes(searchTerm));
        }
        
        if (currentCategory !== 'all') {
            filtered = filtered.filter(p => p.category === currentCategory);
        }

        filtered = filtered.filter(p => p.discountedPrice >= minPrice && p.discountedPrice <= maxPrice);
        
        if (sortBy === 'price-asc') {
            filtered.sort((a, b) => a.discountedPrice - b.discountedPrice);
        } else if (sortBy === 'price-desc') {
            filtered.sort((a, b) => b.discountedPrice - a.discountedPrice);
        } else if (sortBy === 'name-asc') {
            filtered.sort((a, b) => a.name.localeCompare(b.name));
        }
        
        renderProducts(filtered.slice(0, limit));
    }

    function renderProducts(products) {
        const container = document.getElementById('product-list');
        if (products.length === 0) {
            container.innerHTML = `
                <div class="empty-state">
                    <div class="empty-icon">🔍</div>
                    <h3>Không tìm thấy sản phẩm</h3>
                    <p>Thử tìm kiếm với từ khóa khác hoặc nới lỏng bộ lọc giá</p>
                </div>
            `;
            return;
        }
        
        container.innerHTML = products.map(product => `
            <div class="card">
                <div class="card-badge">🔥 HOT</div>
                <div class="sale-badge">-${product.discountPercent}%</div>
                <img src="${getImageUrl(product.image)}" 
                     alt="${product.name}" onerror="this.src='https://placehold.co/300x200?text=ToolShop'">
                <div class="card-body">
                    <h3>${product.name}</h3>
                    <div class="rating">★★★★★ <span>(4.9)</span></div>
                    <div class="price-wrapper">
                        <span class="price">${product.discountedPrice.toLocaleString()}đ</span>
                        <span class="old-price">${product.oldPrice.toLocaleString()}đ</span>
                        <span class="discount">-${product.discountPercent}%</span>
                    </div>
                    <p class="stock">📦 Còn: ${product.stock}</p>
                    <div class="card-actions">
                        <button class="btn-add-cart" onclick="handleAddToCart(${product.id})">🛒 Thêm vào giỏ</button>
                        <a href="detail.html?id=${product.id}" class="btn-detail">🔍 Chi tiết</a>
                    </div>
                </div>
            </div>
        `).join('');
    }

    // Category Filter Event Listeners
    document.querySelectorAll('.category-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            document.querySelectorAll('.category-btn').forEach(b => b.classList.remove('active'));
            e.currentTarget.classList.add('active');
            currentCategory = e.currentTarget.dataset.category;
            filterAndSortProducts();
        });
    });

    document.getElementById('productSearch')?.addEventListener('input', filterAndSortProducts);
    document.getElementById('sortSelect')?.addEventListener('change', filterAndSortProducts);

    function getImageUrl(imagePath) {
        if (!imagePath) return 'https://placehold.co/300x200?text=ToolShop';
        if (imagePath.startsWith('http')) return imagePath;
        if (imagePath.startsWith('/')) return `${API_BASE_URL}${imagePath}`;
        return `${API_BASE_URL}/${imagePath}`;
    }

    // User Menu
    function updateUserMenu() {
        const user = localStorage.getItem('user');
        const token = localStorage.getItem('token');
        const userNameSpan = document.getElementById('userName');
        const dropdown = document.getElementById('dropdown');
        const userMenu = document.getElementById('userMenu');

        if (user && token) {
            userNameSpan.innerHTML = `👤 ${user} ▼`;
            userMenu.onclick = (e) => {
                e.stopPropagation();
                dropdown.classList.toggle('show');
            };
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

    window.onclick = (e) => {
        if (!e.target.closest('.user-menu')) {
            const d = document.getElementById('dropdown');
            if (d) d.classList.remove('show');
        }
    };

    // Initialize
    document.addEventListener('DOMContentLoaded', () => {
        loadProducts();
        updateCartCount();
        updateUserMenu();
        
        // Handle search from URL
        const urlParams = new URLSearchParams(window.location.search);
        const searchQuery = urlParams.get('search');
        if (searchQuery) {
            const searchInput = document.getElementById('productSearch');
            if (searchInput) {
                searchInput.value = searchQuery;
                // Timeout to wait for products to load
                setTimeout(filterAndSortProducts, 500);
            }
        }
    });
</script>
</body>
</html>
"""

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(good_part + rest_of_html)
    print("Fixed products.html successfully.")
else:
    print("Broken marker not found.")
