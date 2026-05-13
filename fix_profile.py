import re
import os

file_path = r"c:\Users\Hieu\Downloads\WEB b2\templates\profile.html"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update Avatar
avatar_replacement = """                        <div class="profile-header">
                            <div class="profile-avatar" style="position: relative; cursor: pointer;" onclick="document.getElementById('avatarInput').click()">
                                <img id="userAvatarUrl" src="${profileData.avatar || 'https://placehold.co/100x100?text=👤'}" style="width:100%; height:100%; border-radius:50%; object-fit:cover;" onerror="this.style.display='none'; this.nextElementSibling.style.display='block';">
                                <div id="avatarFallback" style="display:${profileData.avatar ? 'none' : 'block'};">👤</div>
                                <div style="position:absolute; bottom:0; right:0; background:#fff; border-radius:50%; padding:5px; box-shadow:0 2px 5px rgba(0,0,0,0.2); display:flex;">📷</div>
                                <input type="file" id="avatarInput" style="display:none;" accept="image/*" onchange="uploadAvatar(event)">
                            </div>
                            <h2 id="displayName">${profileData.username}</h2>
                            <p>Tài khoản khách hàng</p>
                        </div>"""

content = re.sub(r'<div class="profile-header">.*?<div class="profile-avatar">👤</div>.*?<h2 id="displayName">\${profileData\.username}</h2>.*?<p>Tài khoản khách hàng</p>.*?</div>', avatar_replacement, content, flags=re.DOTALL)


# 2. Update Info to include Default Address
info_replacement = """                            <div class="info-group">
                                <label>Trạng thái</label>
                                <p style="color: #22c55e; font-weight: 600;">Đang hoạt động</p>
                            </div>
                            <div class="info-group" id="addressGroup">
                                <label>Địa chỉ giao hàng mặc định 
                                    <span class="edit-icon" onclick="editAddress()">✏️</span>
                                </label>
                                <p id="addressValue">${profileData.default_address || 'Chưa thiết lập'}</p>
                                <div id="addressEditForm" class="edit-form">
                                    <input type="text" id="newAddress" placeholder="Nhập địa chỉ mới" value="${profileData.default_address || ''}">
                                    <button onclick="saveAddress()">Lưu</button>
                                    <button class="cancel" onclick="cancelEditAddress()">Hủy</button>
                                </div>
                            </div>"""

content = re.sub(r'<div class="info-group">\s*<label>Trạng thái</label>\s*<p style="color: #22c55e; font-weight: 600;">Đang hoạt động</p>\s*</div>', info_replacement, content)


# 3. Add JS functions for Avatar and Address
js_functions = """    function editEmail() {

    async function uploadAvatar(event) {
        const file = event.target.files[0];
        if (!file) return;
        const token = localStorage.getItem('token');
        if (!token) return;
        
        const formData = new FormData();
        formData.append('avatar', file);
        
        try {
            showToast('Đang tải ảnh lên...');
            const res = await fetch(`${API_BASE_URL}/update-profile/`, {
                method: 'PUT',
                headers: { 'Authorization': `Token ${token}` },
                body: formData
            });
            const data = await res.json();
            if (res.ok) {
                document.getElementById('userAvatarUrl').src = data.avatar;
                document.getElementById('userAvatarUrl').style.display = 'block';
                document.getElementById('avatarFallback').style.display = 'none';
                showToast('Cập nhật Avatar thành công!');
            } else {
                showToast('Lỗi: ' + (data.error || 'Không thể tải ảnh'), true);
            }
        } catch(e) {
            showToast('Lỗi mạng', true);
        }
    }

    function editAddress() {
        document.getElementById('addressEditForm').style.display = 'block';
        document.getElementById('addressValue').style.display = 'none';
    }

    function cancelEditAddress() {
        document.getElementById('addressEditForm').style.display = 'none';
        document.getElementById('addressValue').style.display = 'block';
    }

    async function saveAddress() {
        const newAddress = document.getElementById('newAddress').value;
        const token = localStorage.getItem('token');
        if (!token) return;
        
        try {
            const formData = new FormData();
            formData.append('default_address', newAddress);
            const res = await fetch(`${API_BASE_URL}/update-profile/`, {
                method: 'PUT',
                headers: { 'Authorization': `Token ${token}` },
                body: formData
            });
            if (res.ok) {
                document.getElementById('addressValue').innerHTML = newAddress || 'Chưa thiết lập';
                cancelEditAddress();
                showToast('Cập nhật địa chỉ thành công!');
            } else {
                showToast('Lỗi khi cập nhật', true);
            }
        } catch(e) {
            showToast('Lỗi mạng', true);
        }
    }
"""

content = content.replace("    function editEmail() {", js_functions)

# 4. Copy button for coupon
coupon_code_replacement = """                        <div style="font-size:18px; font-weight:800; color:${isUsed ? '#94a3b8' : '#6366f1'}; font-family:monospace; letter-spacing:2px; display:flex; align-items:center;">
                            ${c.code}
                            ${!isUsed ? `<button onclick="navigator.clipboard.writeText('${c.code}'); showToast('Đã sao chép mã!');" style="margin-left:10px; background:transparent; border:none; cursor:pointer; font-size:16px;" title="Sao chép">📋</button>` : ''}
                        </div>"""

content = re.sub(r'<div style="font-size:18px; font-weight:800; color:\$\{isUsed \? \'#94a3b8\' : \'#6366f1\'\}; font-family:monospace; letter-spacing:2px;">\$\{c\.code\}</div>', coupon_code_replacement, content)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Done")
