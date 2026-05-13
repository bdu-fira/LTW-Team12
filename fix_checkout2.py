import re

file_path = r"c:\Users\Hieu\Downloads\WEB b2\templates\checkout.html"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Remove checkout-steps
content = re.sub(r'<!-- Steps -->.*?<div class="checkout-steps">.*?</div>', '', content, flags=re.DOTALL)

# 2. Remove all button-groups for Prev/Next
# The button groups contain btn-next and btn-prev
content = re.sub(r'<div class="button-group">\s*<button class="btn-next" id="nextToStep2">Tiếp theo →</button>\s*</div>', '', content)
content = re.sub(r'<div class="button-group">\s*<button class="btn-prev"[^>]*>← Quay lại</button>\s*<button class="btn-next"[^>]*>Tiếp theo →</button>\s*</div>', '', content)
content = re.sub(r'<div class="button-group">\s*<button class="btn-prev"[^>]*>← Quay lại</button>\s*<button class="btn-submit" id="submitOrder">Đặt hàng ngay</button>\s*</div>', '<div class="button-group">\n            <button class="btn-submit" id="submitOrder" style="width: 100%;">Đặt hàng ngay</button>\n        </div>', content)

# 3. Change all checkout-section to active
content = re.sub(r'class="checkout-section"', 'class="checkout-section active"', content)

# 4. Remove nextStep logic from JS
content = re.sub(r'function nextStep\(step\) \{.*?    \}\s*    function prevStep\(step\) \{.*?    \}\s*', '', content, flags=re.DOTALL)

# Remove click events for next/prev
content = re.sub(r'document\.getElementById\(\'nextToStep[2-4]\'\)\.onclick =.*?;', '', content)

# Remove nextStep(2) from saveAddress()
content = re.sub(r'nextStep\(2\);', '', content)
content = re.sub(r'nextStep\(1\);', '', content)

# 5. loadSavedAddresses to get default_address from profile
js_profile_address_fetch = """    async function loadSavedAddresses() {
        const addresses = JSON.parse(localStorage.getItem('savedAddresses') || '[]');
        
        // Fetch default address from profile if logged in
        const token = localStorage.getItem('token');
        if (token) {
            try {
                const res = await fetch(`${API_BASE_URL}/my-profile/`, {
                    headers: { 'Authorization': `Token ${token}`, 'ngrok-skip-browser-warning': 'true' }
                });
                const data = await res.json();
                if (data.default_address) {
                    const addressParts = data.default_address.split(',');
                    const street = addressParts[0] ? addressParts[0].trim() : '';
                    const city = addressParts.slice(1).join(',').trim();
                    const exists = addresses.find(a => a.street === street && a.city === city);
                    if (!exists) {
                        addresses.unshift({
                            fullName: data.username,
                            phone: '',
                            email: data.email,
                            street: street,
                            city: city,
                            id: Date.now()
                        });
                        if (addresses.length > 5) addresses.length = 5;
                        localStorage.setItem('savedAddresses', JSON.stringify(addresses));
                    }
                }
            } catch(e) {}
        }
        
        renderAddressList(addresses);
    }"""

content = re.sub(r'    function loadSavedAddresses\(\) \{.*?    \}', js_profile_address_fetch, content, flags=re.DOTALL)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Done checkout update 2")
