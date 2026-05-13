with open('templates/admin.html', 'r', encoding='utf-8') as f:
    content = f.read()

old_settings = '''    <!-- SETTINGS -->
    <div class="section" id="sec-settings">
      <div class="settings-section">
        <div class="settings-title">\U0001f3ea Th\u00f4ng tin Shop</div>
        <div class="settings-grid">
          <div class="form-group"><label>T\u00ean shop</label><input type="text" id="shopName" placeholder="ToolShop"></div>
          <div class="form-group"><label>Hotline</label><input type="text" id="shopHotline" placeholder="0399881064"></div>
          <div class="form-group"><label>Email shop</label><input type="text" id="shopEmail" placeholder="contact@toolshop.com"></div>
          <div class="form-group"><label>\u0110\u1ecba ch\u1ec9</label><input type="text" id="shopAddress" placeholder="123 Nguy\u1ec5n Hu\u1ec7, Q1, TP.HCM"></div>
          <div class="form-group"><label>Slogan</label><input type="text" id="shopSlogan" placeholder="D\u1ee5ng c\u1ee5 h\u1ecdc t\u1eadp ch\u1ea5t l\u01b0\u1ee3ng"></div>
          <div class="form-group"><label>Website</label><input type="text" id="shopWebsite" placeholder="https://toolshop.vn"></div>
        </div>
        <button class="btn btn-primary btn-sm" onclick="saveShopSettings()">\U0001f4be L\u01b0u th\u00f4ng tin</button>
      </div>
      <div class="settings-section">
        <div class="settings-title">\U0001f4e7 C\u1ea5u h\u00ecnh Email</div>
        <div class="settings-grid">
          <div class="form-group"><label>Email g\u1eedi</label><input type="text" id="emailFrom" placeholder="noreply@toolshop.com"></div>
          <div class="form-group"><label>T\u00ean hi\u1ec3n th\u1ecb</label><input type="text" id="emailName" placeholder="ToolShop"></div>
          <div class="form-group"><label>Ti\u00eau \u0111\u1ec1 x\u00e1c nh\u1eadn \u0111\u01a1n</label><input type="text" id="emailSubject" placeholder="X\u00e1c nh\u1eadn \u0111\u01a1n h\u00e0ng - ToolShop"></div>
          <div class="form-group"><label>N\u1ed9i dung m\u1eabu</label><textarea id="emailTemplate" placeholder="Ch\u00e0o {name}, \u0111\u01a1n h\u00e0ng #{id} c\u1ee7a b\u1ea1n \u0111\u00e3 \u0111\u01b0\u1ee3c x\u00e1c nh\u1eadn..."></textarea></div>
        </div>
        <button class="btn btn-primary btn-sm" onclick="saveEmailSettings()">\U0001f4be L\u01b0u c\u1ea5u h\u00ecnh</button>
      </div>
    </div>'''

new_settings = '''    <!-- SETTINGS -->
    <div class="section" id="sec-settings">
      <div class="settings-section">
        <div class="settings-title">\U0001f3ea Th\u00f4ng tin Shop</div>
        <div class="settings-grid">
          <div class="form-group"><label>T\u00ean shop</label><input type="text" id="shopName" placeholder="ToolShop"></div>
          <div class="form-group"><label>Hotline</label><input type="text" id="shopHotline" placeholder="0399881064"></div>
          <div class="form-group"><label>Email li\u00ean h\u1ec7</label><input type="text" id="shopEmail" placeholder="contact@toolshop.com"></div>
          <div class="form-group"><label>\u0110\u1ecba ch\u1ec9</label><input type="text" id="shopAddress" placeholder="123 Nguy\u1ec5n Hu\u1ec7, Q1, TP.HCM"></div>
          <div class="form-group"><label>Slogan</label><input type="text" id="shopSlogan" placeholder="D\u1ee5ng c\u1ee5 h\u1ecdc t\u1eadp ch\u1ea5t l\u01b0\u1ee3ng"></div>
          <div class="form-group"><label>Website</label><input type="text" id="shopWebsite" placeholder="https://toolshop.vn"></div>
          <div class="form-group"><label>Facebook</label><input type="text" id="shopFacebook" placeholder="https://facebook.com/toolshop"></div>
          <div class="form-group"><label>Zalo</label><input type="text" id="shopZalo" placeholder="0399881064"></div>
        </div>
        <button class="btn btn-primary btn-sm" onclick="saveShopSettings()">\U0001f4be L\u01b0u th\u00f4ng tin Shop</button>
      </div>
      <div class="settings-section">
        <div class="settings-title">\U0001f4e7 C\u1ea5u h\u00ecnh Email</div>
        <div class="settings-grid">
          <div class="form-group"><label>Email g\u1eedi</label><input type="text" id="emailFrom" placeholder="noreply@toolshop.com"></div>
          <div class="form-group"><label>T\u00ean hi\u1ec3n th\u1ecb</label><input type="text" id="emailName" placeholder="ToolShop"></div>
          <div class="form-group"><label>Ti\u00eau \u0111\u1ec1 x\u00e1c nh\u1eadn \u0111\u01a1n</label><input type="text" id="emailSubject" placeholder="X\u00e1c nh\u1eadn \u0111\u01a1n h\u00e0ng - ToolShop"></div>
          <div class="form-group" style="grid-column:1/-1;"><label>N\u1ed9i dung m\u1eabu email</label><textarea id="emailTemplate" rows="4" placeholder="Ch\u00e0o {name}, \u0111\u01a1n h\u00e0ng #{id} c\u1ee7a b\u1ea1n \u0111\u00e3 \u0111\u01b0\u1ee3c x\u00e1c nh\u1eadn..."></textarea></div>
        </div>
        <button class="btn btn-primary btn-sm" onclick="saveEmailSettings()">\U0001f4be L\u01b0u c\u1ea5u h\u00ecnh Email</button>
      </div>
    </div>'''

if old_settings in content:
    content = content.replace(old_settings, new_settings)
    with open('templates/admin.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('OK: settings updated')
else:
    print('NOT FOUND')
