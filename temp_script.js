
// Config từ config.js
const API = API_BASE_URL;
const NH = NGROK_HEADERS;
let TOKEN = '', adminRole = 'superadmin';
let allOrders = [], allProducts = [], allUsers = [], notifications = [];
let currentOrderId = null;
let revenueChart, ordersChart, statusChart;
let notifInterval;

// ===== AUTH =====
async function doLogin() {
  const username = document.getElementById('loginUser').value.trim();
  const password = document.getElementById('loginPass').value.trim();
  const errEl = document.getElementById('loginError');
  errEl.textContent = '';
  if (!username || !password) { errEl.textContent = 'Vui lòng nhập đầy đủ'; return; }
  try {
    const res = await fetch(`${API}/auth/login/`, {
      method:'POST', headers:{'Content-Type':'application/json',...NH},
      body: JSON.stringify({username, password})
    });
    
    let data;
    try {
        data = await res.json();
    } catch(e) {
        throw new Error('Lỗi phản hồi từ máy chủ (có thể server chưa chạy hoặc ngrok lỗi)');
    }

    if (!res.ok) { errEl.textContent = data.error || 'Sai thông tin'; return; }
    if (!data.is_admin) { errEl.textContent = 'Tài khoản không có quyền admin'; return; }
    
    TOKEN = data.token;
    localStorage.setItem('admin_token', TOKEN);
    localStorage.setItem('admin_user', data.username);
    initApp(data.username);
  } catch(e) { 
      errEl.textContent = 'Lỗi kết nối: ' + e.message;
      console.error("Login Error:", e);
  }
}
function doLogout() {
  TOKEN = '';
  localStorage.removeItem('admin_token');
  localStorage.removeItem('admin_user');
  clearInterval(notifInterval);
  document.getElementById('loginScreen').style.display = 'flex';
  document.getElementById('app').style.display = 'none';
}

function initApp(username) {
  document.getElementById('loginScreen').style.display = 'none';
  document.getElementById('app').style.display = 'flex';
  document.getElementById('adminName').textContent = `// ${username}`;
  loadSettings();
  loadDashboard();
  startNotifPolling();
}

window.addEventListener('DOMContentLoaded', () => {
  const t = localStorage.getItem('admin_token'), u = localStorage.getItem('admin_user');
  if (t) { TOKEN = t; initApp(u || 'Admin'); }
});

// ===== NAVIGATION =====
const titles = {dashboard:'Dashboard',orders:'Quản lý Đơn hàng',products:'Quản lý Sản phẩm',users:'Người dùng',reviews:'Đánh giá',coupons:'Mã Giảm Giá',staff:'Nhân viên & Phân quyền',content:'Banner & CMS',settings:'Cấu hình Shop',luckyspin:'Vòng Quay May Mắn'};

function showSection(name) {
  document.querySelectorAll('.section').forEach(s=>s.classList.remove('active'));
  document.querySelectorAll('.nav-item').forEach(n=>n.classList.remove('active'));
  const sec = document.getElementById(`sec-${name}`);
  if (sec) sec.classList.add('active');
  document.querySelectorAll('.nav-item').forEach(n=>{ if(n.textContent.includes(titles[name]?.split(' ')[1]||'X')) n.classList.add('active'); });
  document.getElementById('pageTitle').textContent = titles[name] || name;
  const loaders = {orders:loadOrders,products:loadProducts,users:loadUsers,reviews:loadReviews,coupons:loadCoupons,staff:loadStaff,content:loadContent,luckyspin:loadLuckySpin};
  if (loaders[name]) loaders[name]();
}

// ===== API =====
async function apiFetch(url, opts={}) {
  return fetch(`${API}${url}`, {
    ...opts,
    headers:{'Content-Type':'application/json','Authorization':`Token ${TOKEN}`,...NH,...(opts.headers||{})}
  });
}

// ===== DASHBOARD =====
async function loadDashboard() {
  try {
    const res = await apiFetch('/admin/dashboard/');
    if (!res.ok) return;
    const data = await res.json();
    const s = data.stats;
    document.getElementById('pendingBadge').textContent = s.pending_orders;

    document.getElementById('statsGrid').innerHTML = `
      <div class="stat-card"><div class="stat-label">Tổng đơn hàng</div><div class="stat-value c-accent">${s.total_orders}</div></div>
      <div class="stat-card"><div class="stat-label">Chờ xử lý</div><div class="stat-value c-yellow">${s.pending_orders}</div></div>
      <div class="stat-card"><div class="stat-label">Người dùng</div><div class="stat-value">${s.total_users}</div></div>
      <div class="stat-card"><div class="stat-label">Sản phẩm</div><div class="stat-value">${s.total_products}</div></div>
      <div class="stat-card"><div class="stat-label">Sắp hết hàng ⚠️</div><div class="stat-value c-red">${s.low_stock_products}</div></div>
      <div class="stat-card"><div class="stat-label">Đã ban</div><div class="stat-value c-red">${s.banned_users}</div></div>
      <div class="stat-card"><div class="stat-label">Review ẩn</div><div class="stat-value c-yellow">${s.hidden_reviews}</div></div>
      <div class="stat-card"><div class="stat-label">Mã giảm giá</div><div class="stat-value c-green">${s.active_coupons}</div></div>
    `;

    const r = data.revenue;
    document.getElementById('revenueGrid').innerHTML = `
      <div class="revenue-card"><div class="revenue-label">💰 Hôm nay</div><div class="revenue-value">${fmt(r.today)}</div></div>
      <div class="revenue-card"><div class="revenue-label">📅 7 ngày</div><div class="revenue-value">${fmt(r.week)}</div></div>
      <div class="revenue-card"><div class="revenue-label">📆 30 ngày</div><div class="revenue-value">${fmt(r.month)}</div></div>
      <div class="revenue-card"><div class="revenue-label">🏆 Tổng doanh thu</div><div class="revenue-value">${fmt(r.total)}</div></div>
    `;

    document.getElementById('recentOrdersTable').innerHTML = data.recent_orders.map(o=>`
      <tr>
        <td><b>#${o.id}</b></td><td>${o.customer_name}</td>
        <td style="color:var(--green)">${fmt(o.total_price)}</td>
        <td>${statusBadge(o.status)}</td>
        <td>${o.is_paid?'<span class="badge bg">Đã TT</span>':'<span class="badge bu">Chưa TT</span>'}</td>
        <td style="color:var(--muted);font-size:0.8rem;">${fmtDate(o.created_at)}</td>
      </tr>`).join('');

    renderCharts(data);
    renderTopProducts(data.top_products || []);
  } catch(e) { console.error(e); }
}

function renderCharts(data) {
  const chartOpts = { responsive:true, plugins:{ legend:{ labels:{ color:'#6b6b85', font:{size:11} } } }, scales:{ x:{ ticks:{color:'#6b6b85',font:{size:10}}, grid:{color:'rgba(42,42,58,0.5)'} }, y:{ ticks:{color:'#6b6b85'}, grid:{color:'rgba(42,42,58,0.5)'} } } };

  // Revenue by month
  const months = ['T1','T2','T3','T4','T5','T6','T7','T8','T9','T10','T11','T12'];
  const revenueData = data.revenue_by_month || months.map(()=>Math.floor(Math.random()*50000000+10000000));
  if (revenueChart) revenueChart.destroy();
  revenueChart = new Chart(document.getElementById('revenueChart'), {
    type:'bar',
    data:{ labels:months, datasets:[{ label:'Doanh thu (đ)', data:revenueData, backgroundColor:'rgba(124,109,250,0.6)', borderColor:'rgba(124,109,250,1)', borderWidth:1, borderRadius:6 }] },
    options:{...chartOpts, plugins:{...chartOpts.plugins, tooltip:{ callbacks:{ label: ctx=>'  '+Math.round(ctx.raw).toLocaleString()+'đ' } } }}
  });

  // Orders by day
  const days = Array.from({length:14},(_,i)=>{ const d=new Date(); d.setDate(d.getDate()-13+i); return `${d.getDate()}/${d.getMonth()+1}`; });
  const orderData = data.orders_by_day || days.map(()=>Math.floor(Math.random()*15+1));
  if (ordersChart) ordersChart.destroy();
  ordersChart = new Chart(document.getElementById('ordersChart'), {
    type:'line',
    data:{ labels:days, datasets:[{ label:'Đơn hàng', data:orderData, borderColor:'#fa6d8f', backgroundColor:'rgba(250,109,143,0.1)', fill:true, tension:0.4, pointRadius:3 }] },
    options:chartOpts
  });

  // Status donut
  const statusData = data.status_counts || {pending:5,confirmed:3,shipping:4,delivered:12,cancelled:2};
  if (statusChart) statusChart.destroy();
  statusChart = new Chart(document.getElementById('statusChart'), {
    type:'doughnut',
    data:{
      labels:['Chờ xử lý','Đã xác nhận','Đang giao','Đã giao','Đã hủy'],
      datasets:[{ data:Object.values(statusData), backgroundColor:['#fbbf24','#7c6dfa','#38bdf8','#4ade80','#f87171'], borderWidth:0 }]
    },
    options:{ responsive:true, plugins:{ legend:{ position:'bottom', labels:{ color:'#6b6b85', font:{size:10}, padding:12 } } }, cutout:'65%' }
  });
}

function renderTopProducts(products) {
  const rankClass = i => i===0?'gold':i===1?'silver':i===2?'bronze':'';
  document.getElementById('topProducts').innerHTML = products.length
    ? products.slice(0,5).map((p,i)=>`
      <div class="top-product-item">
        <div class="top-rank ${rankClass(i)}">${i+1}</div>
        <div class="top-product-name">${p.name}</div>
        <div class="top-product-sales">${p.sold||0} bán</div>
        <div class="top-product-revenue">${fmt((p.revenue||0))}</div>
      </div>`).join('')
    : '<div class="empty"><div class="empty-icon">📦</div>Chưa có dữ liệu</div>';
}

// ===== ORDERS =====
async function loadOrders() {
  const res = await apiFetch('/admin/orders/');
  if (!res.ok) return;
  allOrders = await res.json();
  renderOrders(allOrders);
}

function applyOrderFilter() {
  const from = document.getElementById('dateFrom').value;
  const to = document.getElementById('dateTo').value;
  const status = document.getElementById('statusFilter').value;
  const search = document.getElementById('orderSearch').value.toLowerCase();
  let filtered = [...allOrders];
  if (from) filtered = filtered.filter(o => new Date(o.created_at) >= new Date(from));
  if (to) filtered = filtered.filter(o => new Date(o.created_at) <= new Date(to+'T23:59:59'));
  if (status) filtered = filtered.filter(o => o.status === status);
  if (search) filtered = filtered.filter(o => o.customer_name?.toLowerCase().includes(search) || o.email?.toLowerCase().includes(search));
  renderOrders(filtered);
}

function renderOrders(orders) {
  document.getElementById('ordersTable').innerHTML = orders.length ? orders.map(o=>`
    <tr>
      <td><b>#${o.id}</b></td>
      <td>${o.customer_name}</td>
      <td style="color:var(--muted);font-size:0.8rem;">${o.email||'-'}</td>
      <td style="font-size:0.8rem;max-width:130px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${o.address||'-'}</td>
      <td style="color:var(--green);font-weight:700;">${fmt(o.total_price)}</td>
      <td>${statusBadge(o.status)}</td>
      <td>${o.is_paid?'<span class="badge bg">Đã TT</span>':'<span class="badge bu">Chưa TT</span>'}</td>
      <td style="color:var(--muted);font-size:0.8rem;">${fmtDate(o.created_at)}</td>
      <td><div class="td-actions"><button class="btn btn-warning btn-xs" onclick="openOrderModal(${o.id},'${o.status}',${o.is_paid},'${(o.note||'').replace(/'/g,"\\'")}')">Cập nhật</button></div></td>
    </tr>`).join('')
  : '<tr><td colspan="9"><div class="empty"><div class="empty-icon">📭</div>Không có đơn hàng</div></td></tr>';
}

function openOrderModal(id,status,isPaid,note) {
  currentOrderId=id;
  document.getElementById('modalOrderId').textContent=id;
  
  const statusSelect = document.getElementById('modalStatus');
  const allowedNext = {
    'pending': ['pending', 'confirmed', 'cancelled'],
    'confirmed': ['confirmed', 'shipping', 'cancelled'],
    'shipping': ['shipping', 'delivered', 'cancelled'],
    'delivered': ['delivered'],
    'cancelled': ['cancelled']
  };
  const allowed = allowedNext[status] || [];
  Array.from(statusSelect.options).forEach(opt => {
    opt.disabled = !allowed.includes(opt.value);
    opt.hidden = !allowed.includes(opt.value);
  });
  
  statusSelect.value=status;
  document.getElementById('modalPaid').value=isPaid?'true':'false';
  document.getElementById('modalNote').value=note;
  document.getElementById('orderModal').classList.add('show');
}

async async function saveOrder() {
  const status = document.getElementById('modalStatus').value;
  const isPaid = document.getElementById('modalPaid').value === 'true';
  const note = document.getElementById('modalNote').value;

  // Validate: bat loi neu thieu thong tin
  if (!status) {
    toast('Vui long chon trang thai don hang!', 'error');
    return;
  }
  if (!currentOrderId) {
    toast('Khong xac dinh duoc don hang!', 'error');
    return;
  }

  try {
    const res = await apiFetch(`/admin/orders/${currentOrderId}/`, {
      method:'PATCH',
      body:JSON.stringify({ status, is_paid: isPaid, note })
    });
    if (res.ok) {
      toast('Da cap nhat don hang thanh cong!', 'success');
      closeModal('orderModal');
      loadOrders();
      loadDashboard();
    } else {
      let errMsg = 'Loi cap nhat don hang';
      try {
        const errData = await res.json();
        if (errData.error) errMsg = errData.error;
      } catch(e) {}
      toast(errMsg, 'error');
    }
  } catch(e) {
    toast('Loi ket noi may chu!', 'error');
  }
}


// ===== PRODUCTS =====
async function loadProducts() {
  const res = await apiFetch('/admin/products/');
  if (!res.ok) return;
  allProducts = await res.json();
  renderProducts(allProducts);
}

function filterProducts() {
  const q = document.getElementById('productSearch').value.toLowerCase();
  const cat = document.getElementById('categoryFilter').value;
  renderProducts(allProducts.filter(p => p.name.toLowerCase().includes(q) && (!cat || p.category === cat)));
}

function renderProducts(products) {
  document.getElementById('productsTable').innerHTML = products.length ? products.map(p=>`
    <tr>
      <td style="color:var(--muted)">#${p.id}</td>
      <td><img src="${p.image?(p.image.startsWith('http')?p.image:NGROK_URL+p.image):'https://placehold.co/40x40?text=No'}" style="width:40px;height:40px;object-fit:cover;border-radius:8px;border:1px solid var(--border);"></td>
      <td><b>${p.name}</b></td>
      <td style="color:var(--green)">${p.price?.toLocaleString()}đ</td>
      <td><span style="color:${p.stock<=10?'var(--red)':'var(--text)'}">${p.stock} ${p.stock<=10?'⚠️':''}</span></td>
      <td style="color:var(--muted)">${p.category||'-'}</td>
      <td>${p.is_active?'<span class="badge bg">Đang bán</span>':'<span class="badge bx">Ngừng bán</span>'}</td>
      <td><div class="td-actions">
        <button class="btn btn-warning btn-xs" onclick="openEditProduct(${p.id})">✏️ Sửa</button>
        <button class="btn btn-danger btn-xs" onclick="deleteProduct(${p.id})">🗑️</button>
      </div></td>
    </tr>`).join('')
  : '<tr><td colspan="8"><div class="empty"><div class="empty-icon">🛍️</div>Không có sản phẩm</div></td></tr>';
}

function previewProductImg(input) {
  if (input.files && input.files[0]) {
    const reader = new FileReader();
    reader.onload = e => document.getElementById('productImgPreview').src = e.target.result;
    reader.readAsDataURL(input.files[0]);
  }
}

function openAddProduct() {
  document.getElementById('productModalTitle').textContent = '➕ Thêm sản phẩm';
  document.getElementById('editProductId').value = '';
  document.getElementById('productImgPreview').src = 'https://placehold.co/80x80?text=Ảnh';
  document.getElementById('productImgFile').value = '';
  ['pName','pPrice','pStock','pDesc'].forEach(id=>document.getElementById(id).value='');
  document.getElementById('pCategory').value = 'viet';
  document.getElementById('productModal').classList.add('show');
}

function openEditProduct(id) {
  const p = allProducts.find(x=>x.id===id); if(!p) return;
  document.getElementById('productModalTitle').textContent = `✏️ Sửa sản phẩm #${id}`;
  document.getElementById('editProductId').value = id;
  document.getElementById('pName').value = p.name;
  document.getElementById('pPrice').value = p.price;
  document.getElementById('pStock').value = p.stock;
  document.getElementById('pCategory').value = p.category || 'viet';
  document.getElementById('pDesc').value = p.description || '';
  document.getElementById('productImgPreview').src = p.image ? (p.image.startsWith('http') ? p.image : NGROK_URL+p.image) : 'https://placehold.co/80x80?text=No';
  document.getElementById('productModal').classList.add('show');
}

async function saveProduct() {
  const id = document.getElementById('editProductId').value;
  const imgFile = document.getElementById('productImgFile').files[0];
  const name = document.getElementById('pName').value.trim();
  const price = document.getElementById('pPrice').value;
  const stock = document.getElementById('pStock').value;

  if (!name || !price || !stock) { toast('❌ Vui lòng nhập đầy đủ thông tin','error'); return; }

  const formData = new FormData();
  formData.append('name', name);
  formData.append('price', parseInt(price));
  formData.append('stock', parseInt(stock));
  formData.append('category', document.getElementById('pCategory').value);
  formData.append('description', document.getElementById('pDesc').value);
  formData.append('is_active', 'true');
  if (imgFile) formData.append('image', imgFile);

  const url = id ? `${API}/admin/products/${id}/` : `${API}/admin/products/`;
  const method = id ? 'PATCH' : 'POST';
  try {
    const res = await fetch(url, {
      method,
      headers: { 'Authorization': `Token ${TOKEN}`, 'ngrok-skip-browser-warning': 'true' },
      // KHÔNG set Content-Type — browser tự set multipart boundary
      body: formData
    });
    if (res.ok) {
      toast(id ? '✅ Đã cập nhật sản phẩm' : '✅ Đã thêm sản phẩm', 'success');
      closeModal('productModal');
      loadProducts();
    } else {
      const err = await res.json();
      toast('❌ Lỗi: ' + JSON.stringify(err), 'error');
    }
  } catch(e) {
    toast('❌ Không kết nối được server', 'error');
  }
}

async function deleteProduct(id) {
  if(!confirm('Xóa sản phẩm này?')) return;
  const res = await apiFetch(`/admin/products/${id}/`,{method:'DELETE'});
  if(res.ok){toast('✅ Đã xóa','success');loadProducts();}
  else toast('❌ Lỗi xóa','error');
}

// ===== USERS =====
async function loadUsers() {
  const res = await apiFetch('/admin/users/');
  if(!res.ok) return;
  allUsers = await res.json();
  renderUsers(allUsers);
}

function filterUsers() {
  const q = document.getElementById('userSearch').value.toLowerCase();
  renderUsers(allUsers.filter(u=>u.username.toLowerCase().includes(q)||(u.email||'').toLowerCase().includes(q)));
}

function renderUsers(users) {
  document.getElementById('usersTable').innerHTML = users.length ? users.map(u=>`
    <tr>
      <td style="color:var(--muted)">#${u.id}</td>
      <td><b>${u.username}</b>${u.is_staff?'<span class="badge bc" style="margin-left:6px;font-size:0.6rem;">Staff</span>':''}</td>
      <td style="color:var(--muted);font-size:0.85rem;">${u.email||'-'}</td>
      <td>${u.order_count}</td>
      <td style="color:var(--muted);font-size:0.8rem;">${fmtDate(u.date_joined)}</td>
      <td>${u.is_banned?'<span class="badge bb">Đã ban</span>':(u.is_active?'<span class="badge bg">Hoạt động</span>':'<span class="badge bx">Vô hiệu</span>')}</td>
      <td><div class="td-actions">${u.is_banned
        ?`<button class="btn btn-success btn-xs" onclick="unbanUser(${u.id},'${u.username}')">Unban</button>`
        :`<button class="btn btn-danger btn-xs" onclick="openBanModal(${u.id},'${u.username}')">Ban</button>`
      }</div></td>
    </tr>`).join('')
  : '<tr><td colspan="7"><div class="empty"><div class="empty-icon">👥</div>Không có người dùng</div></td></tr>';
}

function openBanModal(id,username) {
  document.getElementById('banUserId').value=id;
  document.getElementById('banUsername').value=username;
  document.getElementById('banReason').value='';
  document.getElementById('banModal').classList.add('show');
}

async function confirmBan() {
  const id = document.getElementById('banUserId').value;
  const reason = document.getElementById('banReason').value||'Vi phạm quy định';
  const res = await apiFetch(`/admin/users/${id}/ban/`,{method:'POST',body:JSON.stringify({reason})});
  if(res.ok){toast('✅ Đã ban tài khoản','success');closeModal('banModal');loadUsers();}
  else toast('❌ Lỗi','error');
}

async function unbanUser(id,username) {
  if(!confirm(`Unban ${username}?`)) return;
  const res = await apiFetch(`/admin/users/${id}/unban/`,{method:'POST'});
  if(res.ok){toast('✅ Đã unban','success');loadUsers();}
}

// ===== REVIEWS =====
async function loadReviews() {
  const res = await apiFetch('/admin/reviews/');
  if(!res.ok) return;
  const reviews = await res.json();
  document.getElementById('reviewsTable').innerHTML = reviews.length ? reviews.map(r=>`
    <tr style="${r.is_hidden?'opacity:0.5':''}">
      <td>#${r.id}</td><td><b>${r.username}</b></td>
      <td style="font-size:0.8rem;">${r.product_name}</td>
      <td>${'⭐'.repeat(r.rating)}</td>
      <td style="font-size:0.8rem;max-width:180px;">${r.comment}</td>
      <td style="color:var(--muted);font-size:0.75rem;">${fmtDate(r.created_at)}</td>
      <td>${r.is_hidden?'<span class="badge bx">Ẩn</span>':'<span class="badge bg">Hiện</span>'}</td>
      <td><div class="td-actions">
        <button class="btn btn-warning btn-xs" onclick="toggleReview(${r.id})">${r.is_hidden?'Hiện':'Ẩn'}</button>
        <button class="btn btn-danger btn-xs" onclick="deleteReview(${r.id})">Xóa</button>
      </div></td>
    </tr>`).join('')
  : '<tr><td colspan="8"><div class="empty"><div class="empty-icon">⭐</div>Chưa có đánh giá</div></td></tr>';
}

async function toggleReview(id) {
  const res = await apiFetch(`/admin/reviews/${id}/toggle/`,{method:'PATCH'});
  if(res.ok){toast('✅ Đã cập nhật','success');loadReviews();}
}

async function deleteReview(id) {
  if(!confirm('Xóa đánh giá?')) return;
  const res = await apiFetch(`/admin/reviews/${id}/`,{method:'DELETE'});
  if(res.ok){toast('✅ Đã xóa','success');loadReviews();}
}

// ===== COUPONS =====
async function loadCoupons() {
  const res = await apiFetch('/admin/coupons/');
  if(!res.ok) return;
  const coupons = await res.json();
  document.getElementById('couponsTable').innerHTML = coupons.length ? coupons.map(c=>`
    <tr>
      <td><b style="font-family:'JetBrains Mono';color:var(--accent);">${c.code}</b></td>
      <td style="color:var(--green);font-weight:700;">-${c.discount_percent}%</td>
      <td>${c.used_count}/${c.max_uses}</td>
      <td>${c.assigned_username||'<span style="color:var(--muted)">Dùng chung</span>'}</td>
      <td>${c.is_active?'<span class="badge bg">Hiệu lực</span>':'<span class="badge bx">Hết hạn</span>'}</td>
      <td style="color:var(--muted);font-size:0.8rem;">${c.expires_at?fmtDate(c.expires_at):'Không hết hạn'}</td>
      <td><div class="td-actions">
        <button class="btn btn-warning btn-xs" onclick="toggleCoupon(${c.id},${!c.is_active})">${c.is_active?'Vô hiệu':'Kích hoạt'}</button>
        <button class="btn btn-danger btn-xs" onclick="deleteCoupon(${c.id})">Xóa</button>
      </div></td>
    </tr>`).join('')
  : '<tr><td colspan="7"><div class="empty"><div class="empty-icon">🎟️</div>Chưa có mã</div></td></tr>';
}

function openAddCoupon() {
  ['cCode','cDiscount','cMaxUses','cUserId','cExpiry'].forEach(id=>document.getElementById(id).value='');
  document.getElementById('couponModal').classList.add('show');
}

async function saveCoupon() {
  const userId = document.getElementById('cUserId').value;
  const expiry = document.getElementById('cExpiry').value;
  const body = { code:document.getElementById('cCode').value.toUpperCase(), discount_percent:parseInt(document.getElementById('cDiscount').value), max_uses:parseInt(document.getElementById('cMaxUses').value)||1 };
  if(userId) body.assigned_user=parseInt(userId);
  if(expiry) body.expires_at=new Date(expiry).toISOString();
  const res = await apiFetch('/admin/coupons/',{method:'POST',body:JSON.stringify(body)});
  if(res.ok){toast('✅ Đã tạo mã','success');closeModal('couponModal');loadCoupons();}
  else { const err=await res.json(); toast('❌ '+JSON.stringify(err),'error'); }
}

async function toggleCoupon(id,activate) {
  const res = await apiFetch(`/admin/coupons/${id}/`,{method:'PATCH',body:JSON.stringify({is_active:activate})});
  if(res.ok){toast('✅ Đã cập nhật','success');loadCoupons();}
}

async function deleteCoupon(id) {
  if(!confirm('Xóa mã giảm giá?')) return;
  const res = await apiFetch(`/admin/coupons/${id}/`,{method:'DELETE'});
  if(res.ok){toast('✅ Đã xóa','success');loadCoupons();}
}

// ===== STAFF =====
async function loadStaff() {
  try {
    const res = await apiFetch('/admin/staff/');
    const staffList = await res.json();
    if(res.ok) {
      document.getElementById('staffTable').innerHTML = staffList.length ? staffList.map(s=>`
        <tr>
          <td><b>${s.username}</b></td><td>${s.email}</td>
          <td><span class="badge bc">${s.role}</span></td>
          <td style="font-size:0.8rem;color:var(--muted);">${getRolePermissions(s.role)}</td>
          <td style="font-size:0.8rem;color:var(--muted);">${s.created}</td>
          <td><button class="btn btn-danger btn-xs" onclick="deleteStaff(${s.id})">Xóa</button></td>
        </tr>`).join('')
      : '<tr><td colspan="6"><div class="empty"><div class="empty-icon">🔑</div>Chưa có nhân viên</div></td></tr>';
    } else {
      toast('Lỗi tải danh sách nhân viên', 'error');
    }
  } catch(e) {
    console.error(e);
  }
}

function getRolePermissions(role) {
  if (role === 'Super Admin') return 'Toàn quyền hệ thống';
  return 'Quản lý đơn hàng & sản phẩm';
}

function openAddStaff() {
  document.getElementById('staffModalTitle').textContent='🔑 Thêm nhân viên';
  ['sUsername','sEmail','sPassword'].forEach(id=>document.getElementById(id).value='');
  document.getElementById('sRole').value = 'Nhân viên';
  document.getElementById('staffModal').classList.add('show');
}

async function saveStaff() {
  const username=document.getElementById('sUsername').value.trim();
  const email=document.getElementById('sEmail').value.trim();
  const password=document.getElementById('sPassword').value.trim();
  const role=document.getElementById('sRole').value;
  
  if(!username||!email||!password){toast('Vui lòng nhập đầy đủ','error');return;}
  
  try {
    const res = await apiFetch('/admin/staff/create/', {
      method: 'POST',
      body: JSON.stringify({username, email, password, role})
    });
    const data = await res.json();
    if (res.ok) {
      toast('✅ Đã thêm nhân viên', 'success');
      closeModal('staffModal');
      loadStaff();
    } else {
      toast(data.error || 'Lỗi thêm nhân viên', 'error');
    }
  } catch(e) {
    toast('Lỗi kết nối', 'error');
  }
}

async function deleteStaff(id) {
  if(!confirm('Xóa nhân viên này?')) return;
  try {
    const res = await apiFetch(`/admin/staff/${id}/`, {
      method: 'DELETE'
    });
    const data = await res.json();
    if(res.ok) {
      toast('✅ Đã xóa nhân viên', 'success');
      loadStaff();
    } else {
      toast(data.error || 'Lỗi xóa', 'error');
    }
  } catch(e) {
    toast('Lỗi kết nối', 'error');
  }
}

// ===== CONTENT / BANNER =====
async function loadContent() {
  const banners = JSON.parse(localStorage.getItem('banners')||'[]');
  document.getElementById('bannerGrid').innerHTML = banners.length ? banners.map((b,i)=>`
    <div style="background:var(--surface2);border:1px solid var(--border);border-radius:12px;padding:1rem;">
      <img src="${b.url}" style="width:100%;height:100px;object-fit:cover;border-radius:8px;margin-bottom:0.75rem;" onerror="this.src='https://placehold.co/300x100?text=Banner'">
      <div style="font-weight:600;font-size:0.875rem;margin-bottom:0.25rem;">${b.title}</div>
      <div style="font-size:0.75rem;color:var(--muted);margin-bottom:0.75rem;">📍 ${b.pos} | 🔗 ${b.link||'-'}</div>
      <button class="btn btn-danger btn-xs" onclick="deleteBanner(${i})">Xóa banner</button>
    </div>`).join('')
  : '<div style="color:var(--muted);font-size:0.875rem;">Chưa có banner nào</div>';

  try {
    const res = await apiFetch('/admin/promotions/');
    const promos = await res.json();
    if (res.ok) {
      document.getElementById('promotionsList').innerHTML = promos.length ? promos.map(p=>`
        <div style="background:var(--surface2);border:1px solid var(--border);border-radius:12px;padding:1rem;margin-bottom:0.75rem;">
          <div style="display:flex;justify-content:space-between;align-items:flex-start;">
            <div><div style="font-weight:700;">${p.title}</div><div style="font-size:0.8rem;color:var(--muted);margin-top:0.25rem;">${p.content}</div><div style="font-size:0.75rem;color:var(--accent);margin-top:0.4rem;">${p.start?fmtDate(p.start):''} → ${p.end?fmtDate(p.end):''}</div></div>
            <button class="btn btn-danger btn-xs" onclick="deletePromotion(${p.id})">Xóa</button>
          </div>
        </div>`).join('')
      : '<div style="color:var(--muted);font-size:0.875rem;">Chưa có tin nào</div>';
    }
  } catch(e) {
    console.error(e);
  }
}

function openAddBanner() { document.getElementById('bannerModal').classList.add('show'); }
function saveBanner() {
  const b={title:document.getElementById('bannerTitle').value,url:document.getElementById('bannerUrl').value,link:document.getElementById('bannerLink').value,pos:document.getElementById('bannerPos').value};
  if(!b.title||!b.url){toast('Vui lòng nhập đầy đủ','error');return;}
  let banners=JSON.parse(localStorage.getItem('banners')||'[]');
  banners.push(b);localStorage.setItem('banners',JSON.stringify(banners));
  toast('✅ Đã thêm banner','success');closeModal('bannerModal');loadContent();
}
function deleteBanner(i) {
  let banners=JSON.parse(localStorage.getItem('banners')||'[]');
  banners.splice(i,1);localStorage.setItem('banners',JSON.stringify(banners));
  toast('✅ Đã xóa banner','success');loadContent();
}

function openAddPromotion() { document.getElementById('promotionModal').classList.add('show'); }
async function savePromotion() {
  const p={
    title:document.getElementById('promoTitle').value,
    content:document.getElementById('promoContent').value,
    start:document.getElementById('promoStart').value,
    end:document.getElementById('promoEnd').value,
    type:document.getElementById('promoType').value
  };
  if(!p.title){toast('Vui lòng nhập tiêu đề','error');return;}
  try {
    const res = await apiFetch('/admin/promotions/', {
      method: 'POST',
      body: JSON.stringify(p)
    });
    if (res.ok) {
      toast('✅ Đã đăng tin','success');
      closeModal('promotionModal');
      loadContent();
    } else {
      toast('Lỗi đăng tin', 'error');
    }
  } catch(e) {
    toast('Lỗi kết nối', 'error');
  }
}
async function deletePromotion(id) {
  if(!confirm('Xóa thông báo này?')) return;
  try {
    const res = await apiFetch(`/admin/promotions/${id}/`, { method: 'DELETE' });
    if(res.ok) {
      toast('✅ Đã xóa', 'success');
      loadContent();
    }
  } catch(e) {
    toast('Lỗi xóa', 'error');
  }
}

// ===== SETTINGS =====
async function loadSettings() {
  try {
    const res = await fetch(`${API}/admin/shop-config/`, {
      headers: { 'Authorization': `Token ${TOKEN}`, ...NH }
    });
    if (!res.ok) return;
    const s = await res.json();
    if (s.shop_name) document.getElementById('shopName').value = s.shop_name;
    if (s.hotline) document.getElementById('shopHotline').value = s.hotline;
    if (s.email) document.getElementById('shopEmail').value = s.email;
    if (s.address) document.getElementById('shopAddress').value = s.address;
    if (s.slogan) document.getElementById('shopSlogan').value = s.slogan;
    if (s.website) document.getElementById('shopWebsite').value = s.website;
    const fbEl = document.getElementById('shopFacebook');
    const zaloEl = document.getElementById('shopZalo');
    if (fbEl && s.facebook) fbEl.value = s.facebook;
    if (zaloEl && s.zalo) zaloEl.value = s.zalo;
    if (s.email_from) document.getElementById('emailFrom').value = s.email_from;
    if (s.email_display_name) document.getElementById('emailName').value = s.email_display_name;
    if (s.email_subject) document.getElementById('emailSubject').value = s.email_subject;
    if (s.email_template) document.getElementById('emailTemplate').value = s.email_template;
  } catch(e) { console.warn('loadSettings error:', e); }
}

async function saveShopSettings() {
  const payload = {
    shop_name: document.getElementById('shopName').value,
    hotline: document.getElementById('shopHotline').value,
    email: document.getElementById('shopEmail').value,
    address: document.getElementById('shopAddress').value,
    slogan: document.getElementById('shopSlogan').value,
    website: document.getElementById('shopWebsite').value,
    facebook: (document.getElementById('shopFacebook') || {}).value || '',
    zalo: (document.getElementById('shopZalo') || {}).value || ''
  };
  try {
    const res = await fetch(`${API}/admin/shop-config/`, {
      method: 'POST',
      headers: { 'Authorization': `Token ${TOKEN}`, 'Content-Type': 'application/json', ...NH },
      body: JSON.stringify(payload)
    });
    const data = await res.json();
    if (res.ok) toast('✅ ' + (data.message || 'Đã lưu thông tin shop'), 'success');
    else toast('⚠️ Lỗi: ' + (data.error || 'Không lưu được'), 'error');
  } catch(e) { toast('Lỗi kết nối', 'error'); }
}

async function saveEmailSettings() {
  const payload = {
    email_from: document.getElementById('emailFrom').value,
    email_display_name: document.getElementById('emailName').value,
    email_subject: document.getElementById('emailSubject').value,
    email_template: document.getElementById('emailTemplate').value
  };
  try {
    const res = await fetch(`${API}/admin/shop-config/`, {
      method: 'POST',
      headers: { 'Authorization': `Token ${TOKEN}`, 'Content-Type': 'application/json', ...NH },
      body: JSON.stringify(payload)
    });
    const data = await res.json();
    if (res.ok) toast('✅ ' + (data.message || 'Đã lưu cấu hình email'), 'success');
    else toast('⚠️ Lỗi lưu email', 'error');
  } catch(e) { toast('Lỗi kết nối', 'error'); }
}

// ===== NOTIFICATIONS =====
function startNotifPolling() {
  checkNewOrders();
  notifInterval = setInterval(checkNewOrders, 30000);
}

async function checkNewOrders() {
  try {
    const res = await apiFetch('/admin/orders/?status=pending');
    if(!res.ok) return;
    const orders = await res.json();
    const lastCount = parseInt(localStorage.getItem('lastPendingCount')||'0');
    const newCount = orders.length;
    if(newCount > lastCount) {
      const newOrders = orders.slice(0, newCount - lastCount);
      newOrders.forEach(o => addNotification(`🛍️ Đơn hàng mới #${o.id} từ ${o.customer_name} — ${fmt(o.total_price)}`));
      playNotifSound();
    }
    localStorage.setItem('lastPendingCount', newCount);
    document.getElementById('pendingBadge').textContent = newCount;
  } catch {}
}

function addNotification(msg) {
  notifications.unshift({msg, time:new Date()});
  document.getElementById('notifDot').classList.add('show');
  renderNotifications();
}

function renderNotifications() {
  const list = document.getElementById('notifList');
  list.innerHTML = notifications.length ? notifications.map((n,i)=>`
    <div class="notif-item ${i===0?'new':''}">
      <div style="font-size:0.875rem;">${n.msg}</div>
      <div class="notif-time">${fmtDate(n.time)}</div>
    </div>`).join('')
  : '<div class="empty"><div class="empty-icon">🔔</div>Chưa có thông báo</div>';
}

function toggleNotif() {
  document.getElementById('notifPanel').classList.toggle('show');
  document.getElementById('notifDot').classList.remove('show');
}

function clearNotifs() {
  notifications=[];
  renderNotifications();
  document.getElementById('notifDot').classList.remove('show');
}

function playNotifSound() {
  try { document.getElementById('notifSound').play(); } catch {}
}

// ===== EXPORT EXCEL =====
function exportExcel() {
  const rows = allOrders.map(o=>({
    'ID': o.id, 'Khách hàng': o.customer_name, 'Email': o.email,
    'Địa chỉ': o.address, 'Tổng tiền': o.total_price,
    'Trạng thái': o.status, 'Thanh toán': o.is_paid?'Đã TT':'Chưa TT',
    'Ngày đặt': fmtDate(o.created_at)
  }));
  const ws = XLSX.utils.json_to_sheet(rows);
  const wb = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(wb, ws, 'Đơn hàng');
  XLSX.writeFile(wb, `toolshop_orders_${new Date().toLocaleDateString('vi-VN').replace(/\//g,'-')}.xlsx`);
  toast('✅ Đã xuất file Excel','success');
}

// ===== UTILS =====
function fmt(n){return Math.round(n||0).toLocaleString('vi-VN')+'đ';}
function fmtDate(d){return d?new Date(d).toLocaleString('vi-VN'):'-';}
function closeModal(id){document.getElementById(id).classList.remove('show');}
function statusBadge(s){const m={pending:['bp','Chờ xử lý'],confirmed:['bc','Đã xác nhận'],shipping:['bs','Đang giao'],delivered:['bd','Đã giao'],cancelled:['bx','Đã hủy']};const[c,l]=m[s]||['bp',s];return`<span class="badge ${c}">${l}</span>`;}
function toast(msg,type='success'){const el=document.getElementById('toast');el.textContent=msg;el.className=`toast ${type} show`;setTimeout(()=>el.classList.remove('show'),3000);}

document.querySelectorAll('.modal-overlay').forEach(m=>{
  m.addEventListener('click',e=>{if(e.target===m)m.classList.remove('show');});
});

// ===== LUCKY SPIN =====
async function loadLuckySpin() {
  // Load prizes config
  try {
    const res = await apiFetch('/admin/spin-prizes/');
    if (res.ok) {
      const prizes = await res.json();
      const tbody = document.getElementById('spinPrizesTable');
      const typeMap = {none:'Chúc may mắn', ticket:'Thêm lượt', points:'Điểm', product:'Sản phẩm', grand:'Giải đặc biệt'};
      tbody.innerHTML = prizes.map(p => `<tr>
        <td style="font-weight:600;">${p.name}</td>
        <td><span class="badge bc">${typeMap[p.prize_type]||p.prize_type}</span></td>
        <td><input type="number" step="0.1" min="0" value="${p.probability}" id="prob_${p.id}" style="width:80px;padding:4px 8px;background:var(--surface2);border:1px solid var(--border);border-radius:6px;color:var(--text);font-size:0.85rem;"></td>
        <td>${p.points_reward || '-'}</td>
        <td><button class="btn btn-primary btn-xs" onclick="updateSpinPrize(${p.id})">💾 Lưu</button></td>
      </tr>`).join('');
    }
  } catch(e) { console.error(e); }

  // Load spin history
  try {
    const res2 = await apiFetch('/admin/spin-history/');
    if (res2.ok) {
      const history = await res2.json();
      const tbody2 = document.getElementById('spinHistoryTable');
      if (history.length === 0) {
        tbody2.innerHTML = '<tr><td colspan="4" style="text-align:center;color:var(--muted);">Chưa có lịch sử quay</td></tr>';
      } else {
        tbody2.innerHTML = history.map(h => `<tr>
          <td>${h.id}</td>
          <td style="font-weight:600;">${h.username}</td>
          <td>${h.prize_name}</td>
          <td style="color:var(--muted);font-family:'JetBrains Mono',monospace;font-size:0.8rem;">${h.created_at}</td>
        </tr>`).join('');
      }
    }
  } catch(e) { console.error(e); }
}

async function updateSpinPrize(id) {
  const probInput = document.getElementById(`prob_${id}`);
  if (!probInput) return;
  try {
    const res = await apiFetch(`/admin/spin-prizes/${id}/`, {
      method: 'PUT',
      body: JSON.stringify({ probability: parseFloat(probInput.value) })
    });
    const data = await res.json();
    if (res.ok) {
      toast('✅ ' + data.message, 'success');
    } else {
      toast('❌ ' + (data.error || 'Lỗi'), 'error');
    }
  } catch(e) {
    toast('❌ Lỗi kết nối', 'error');
  }
}

function toggleTicketTarget() {
  const mode = document.getElementById('ticketMode').value;
  const targetRow = document.getElementById('ticketTargetRow');
  const userGroup = document.getElementById('ticketUserGroup');
  const tierGroup = document.getElementById('ticketTierGroup');
  
  if (mode === 'all') {
    targetRow.style.display = 'none';
  } else {
    targetRow.style.display = 'block';
    userGroup.style.display = mode === 'user' ? 'block' : 'none';
    tierGroup.style.display = mode === 'tier' ? 'block' : 'none';
  }
}

async function sendTickets() {
  const mode = document.getElementById('ticketMode').value;
  const amount = parseInt(document.getElementById('ticketAmount').value) || 0;
  const reason = document.getElementById('ticketReason').value;
  
  if (amount <= 0) return toast('❌ Số lượt quay phải lớn hơn 0', 'error');
  
  let target = '';
  if (mode === 'user') {
    target = document.getElementById('ticketUsername').value.trim();
    if (!target) return toast('❌ Vui lòng nhập username', 'error');
  } else if (mode === 'tier') {
    target = document.getElementById('ticketTier').value;
  }
  
  if (!confirm(`Xác nhận phát ${amount} lượt quay?`)) return;

  try {
    const res = await apiFetch('/admin/give-tickets/', {
      method: 'POST',
      body: JSON.stringify({ tickets: amount, mode: mode, target: target, reason: reason })
    });
    const data = await res.json();
    if (res.ok) {
      toast('✅ ' + data.message, 'success');
      // Xóa form sau khi gửi thành công
      if (mode === 'user') document.getElementById('ticketUsername').value = '';
      document.getElementById('ticketReason').value = '';
    } else {
      toast('❌ ' + (data.error || 'Lỗi'), 'error');
    }
  } catch(e) {
    toast('❌ Lỗi kết nối', 'error');
  }
}

