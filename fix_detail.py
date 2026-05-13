#!/usr/bin/env python3
import re

path = r'templates/detail.html'
content = open(path, 'r', encoding='utf-8').read()

# Find the broken section
# The broken code is: getCart() missing closing braces, then immediately loadProductDetail()
broken = "        } catch (error) {\r\n            return [];\r\n    async function loadProductDetail() {"
broken_lf = "        } catch (error) {\n            return [];\n    async function loadProductDetail() {"

new_funcs = '''        } catch (error) {
            return [];
        }
    }

    async function updateCartCount() {
        const cart = await getCart();
        const total = Array.isArray(cart) ? cart.reduce((sum, item) => sum + (item.quantity || 1), 0) : 0;
        const el = document.getElementById("cart-count");
        if (el) el.innerHTML = total;
    }

    async function loadReviews() {
        const container = document.getElementById('reviewsList');
        if (!container) return;
        try {
            const response = await fetch(`${API_BASE_URL}/reviews/product/${currentProduct.id}/`, {
                headers: { 'ngrok-skip-browser-warning': 'true' }
            });
            const reviews = await response.json();
            if (!reviews || reviews.length === 0) {
                container.innerHTML = '<p style="color:#64748b; text-align:center; padding:1rem;">Chưa có đánh giá nào. Hãy là người đầu tiên đánh giá!</p>';
                return;
            }
            container.innerHTML = reviews.map(review => {
                const userName = review.username || 'Khách';
                const avatar = userName.charAt(0).toUpperCase();
                const date = new Date(review.created_at).toLocaleDateString('vi-VN');
                return `<div class="review-card">
                    <div class="review-header">
                        <div class="review-avatar">${avatar}</div>
                        <div>
                            <strong>${userName}</strong>
                            <div class="review-rating">${'\\u2605'.repeat(review.rating)}${'\\u2606'.repeat(5 - review.rating)}</div>
                        </div>
                        <span class="review-date">${date}</span>
                    </div>
                    <p>${review.comment}</p>
                </div>`;
            }).join('');
        } catch (error) {
            container.innerHTML = '<p style="color:red; text-align:center;">Lỗi khi tải đánh giá</p>';
        }
    }

    async function submitReview() {
        const token = localStorage.getItem('token');
        const reviewText = document.getElementById('reviewText') ? document.getElementById('reviewText').value.trim() : '';
        if (!token) {
            showToast('Vui lòng đăng nhập để đánh giá', true);
            setTimeout(function() { window.location.href = 'login.html?redirect=detail.html?id=' + currentProduct.id; }, 1500);
            return;
        }
        if (selectedRating === 0) { showToast('Vui lòng chọn số sao', true); return; }
        if (!reviewText) { showToast('Vui lòng nhập nội dung đánh giá', true); return; }
        try {
            const response = await fetch(`${API_BASE_URL}/reviews/create/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': 'Token ' + token
                },
                body: JSON.stringify({ product_id: currentProduct.id, rating: selectedRating, comment: reviewText })
            });
            if (response.ok) {
                showToast('Cảm ơn bạn đã đánh giá!');
                document.getElementById('reviewText').value = '';
                selectedRating = 0;
                document.querySelectorAll('.star-rating i').forEach(function(s) {
                    s.classList.remove('fas', 'active');
                    s.classList.add('far');
                });
                loadReviews();
            } else {
                const data = await response.json();
                showToast(data.error || 'Có lỗi xảy ra', true);
            }
        } catch (error) { showToast('Lỗi mạng', true); }
    }

    async function loadProductDetail() {'''

if broken in content:
    content = content.replace(broken, new_funcs, 1)
    open(path, 'w', encoding='utf-8').write(content)
    print('SUCCESS (CRLF)')
elif broken_lf in content:
    content = content.replace(broken_lf, new_funcs, 1)
    open(path, 'w', encoding='utf-8').write(content)
    print('SUCCESS (LF)')
else:
    # Print context to help debug
    idx = content.find('return [];')
    if idx >= 0:
        print('Found "return [];" at index', idx)
        print('Context:')
        print(repr(content[idx-10:idx+120]))
    else:
        print('Could not find "return [];"')
