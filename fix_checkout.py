import re

file_path = r"c:\Users\Hieu\Downloads\WEB b2\templates\checkout.html"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Remove checkout-steps
content = re.sub(r'<div class="checkout-steps">.*?</div>\s*<!-- Step 1: Địa chỉ -->', '<!-- Step 1: Địa chỉ -->', content, flags=re.DOTALL)

# 2. Remove all button-groups for Prev/Next
content = re.sub(r'<div class="button-group">\s*<button class="btn-next" id="nextToStep2">Tiếp theo →</button>\s*</div>', '', content)
content = re.sub(r'<div class="button-group">\s*<button class="btn-prev"[^>]*>← Quay lại</button>\s*<button class="btn-next"[^>]*>Tiếp theo →</button>\s*</div>', '', content)
content = re.sub(r'<button class="btn-prev" onclick="prevStep\(3\)">← Quay lại</button>\s*', '', content)

# 3. Also in checkout-section css, maybe remove display: none if there was one, though we didn't find it. But we did see:
content = re.sub(r'id="step[1-4]Content" class="checkout-section( active)?"', 'class="checkout-section active"', content)

# 4. In JS, remove nextStep references
content = re.sub(r'nextStep\(2\);', '', content)
content = re.sub(r'nextStep\(1\);', '', content)

# 5. Add default_address logic
# In placeOrder(), instead of requiring selectedAddress, if they didn't add an address but they have a profile, we should use their profile default_address.
# Or, let's just fetch their profile on page load and populate `selectedAddress` with it if they have it, and render it.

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
                    const exists = addresses.find(a => a.street === data.default_address.split(',')[0].trim());
                    if (!exists) {
                        addresses.unshift({
                            fullName: data.username,
                            phone: '',
                            email: data.email,
                            street: data.default_address,
                            city: '',
                            id: Date.now()
                        });
                        localStorage.setItem('savedAddresses', JSON.stringify(addresses));
                    }
                }
            } catch(e) {}
        }
        
        renderAddressList(addresses);
    }"""

content = re.sub(r'    function loadSavedAddresses\(\) \{.*?    \}', js_profile_address_fetch, content, flags=re.DOTALL)

# 6. Remove event listeners for nextToStep2, 3, 4
content = re.sub(r'    document\.getElementById\(\'nextToStep2\'\)\.onclick = \(\) => \{.*?\};\s*', '', content, flags=re.DOTALL)
content = re.sub(r'    document\.getElementById\(\'nextToStep3\'\)\.onclick = \(\) => nextStep\(3\);\s*', '', content)
content = re.sub(r'    document\.getElementById\(\'nextToStep4\'\)\.onclick = \(\) => nextStep\(4\);\s*', '', content)

# 7. Remove nextStep / prevStep functions
content = re.sub(r'    function nextStep\(step\) \{.*?    \}\s*    function prevStep\(step\) \{.*?    \}\s*', '', content, flags=re.DOTALL)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Done checkout update")
