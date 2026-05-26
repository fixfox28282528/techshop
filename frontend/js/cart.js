// Управление корзиной (LocalStorage)
class Cart {
    constructor() {
        this.items = this.loadFromStorage();
    }

    loadFromStorage() {
        const stored = localStorage.getItem('cart');
        return stored ? JSON.parse(stored) : [];
    }

    saveToStorage() {
        localStorage.setItem('cart', JSON.stringify(this.items));
    }

    addItem(product, quantity = 1) {
        // Проверить, есть ли товар уже в корзине
        const existingItem = this.items.find(item => item.id === product.id);

        if (existingItem) {
            existingItem.quantity += quantity;
        } else {
            this.items.push({
                id: product.id,
                name: product.name,
                price: product.price,
                quantity: quantity,
                image: product.image_url || '📱'
            });
        }

        this.saveToStorage();
        this.notifyListeners();
    }

    removeItem(productId) {
        this.items = this.items.filter(item => item.id !== productId);
        this.saveToStorage();
        this.notifyListeners();
    }

    updateQuantity(productId, quantity) {
        const item = this.items.find(item => item.id === productId);
        if (item) {
            item.quantity = Math.max(1, quantity);
            if (item.quantity === 0) {
                this.removeItem(productId);
            } else {
                this.saveToStorage();
                this.notifyListeners();
            }
        }
    }

    clear() {
        this.items = [];
        this.saveToStorage();
        this.notifyListeners();
    }

    getCount() {
        return this.items.reduce((count, item) => count + item.quantity, 0);
    }

    getTotal() {
        return this.items.reduce((total, item) => total + (item.price * item.quantity), 0);
    }

    // Observer pattern для обновления UI
    listeners = [];

    addListener(callback) {
        this.listeners.push(callback);
    }

    notifyListeners() {
        this.listeners.forEach(listener => listener());
    }
}

const cart = new Cart();
