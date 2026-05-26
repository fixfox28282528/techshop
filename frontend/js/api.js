// API клиент для фронтенда (URL из config.js)
const API_URL = (window.APP_CONFIG?.API_URL || "http://localhost:8000").replace(/\/$/, "");

class FrontendAPI {
    async request(method, endpoint, body = null) {
        try {
            const options = {
                method,
                headers: {
                    'Content-Type': 'application/json',
                }
            };

            if (body) {
                options.body = JSON.stringify(body);
            }

            const response = await fetch(`${API_URL}${endpoint}`, options);

            if (!response.ok) {
                throw new Error(`HTTP Error: ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error('API Error:', error);
            throw error;
        }
    }

    // Products
    async getCategories() {
        return this.request('GET', '/api/v1/products/categories');
    }

    async getProducts(categoryId = null, skip = 0, limit = 20) {
        let url = `/api/v1/products/?skip=${skip}&limit=${limit}`;
        if (categoryId) url += `&category_id=${categoryId}`;
        return this.request('GET', url);
    }

    async getProduct(productId) {
        return this.request('GET', `/api/v1/products/${productId}`);
    }

    async searchProducts(query) {
        return this.request('GET', `/api/v1/products/search/${query}`);
    }

    // Users
    async getOrCreateUser(telegramId, firstName = null, lastName = null, username = null) {
        return this.request('POST', '/api/v1/users/', {
            telegram_id: telegramId,
            first_name: firstName,
            last_name: lastName,
            username: username
        });
    }

    async getUser(telegramId) {
        return this.request('GET', `/api/v1/users/${telegramId}`);
    }

    async updateUser(telegramId, phone = null, address = null) {
        return this.request('PUT', `/api/v1/users/${telegramId}`, {
            phone,
            address
        });
    }

    // Orders
    async createOrder(userId, items, deliveryAddress = null) {
        return this.request('POST', '/api/v1/orders/', {
            user_id: userId,
            items,
            delivery_address: deliveryAddress
        });
    }

    async getUserOrders(userId) {
        return this.request('GET', `/api/v1/orders/user/${userId}`);
    }

    async getOrder(orderId) {
        return this.request('GET', `/api/v1/orders/${orderId}`);
    }

    // Payments
    async createPayment(orderId, amount, paymentMethod = null, receiptUrl = null) {
        return this.request('POST', `/api/v1/payments/${orderId}`, {
            amount,
            payment_method: paymentMethod,
            receipt_url: receiptUrl
        });
    }

    async getPayment(orderId) {
        return this.request('GET', `/api/v1/payments/${orderId}`);
    }
}

const api = new FrontendAPI();
