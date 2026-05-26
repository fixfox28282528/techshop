// Основное приложение
let currentUser = null;
let selectedCategory = null;

// DOM элементы
const cartBtn = document.getElementById('cart-btn');
const cartModal = document.getElementById('cart-modal');
const productModal = document.getElementById('product-modal');
const checkoutModal = document.getElementById('checkout-modal');
const successModal = document.getElementById('success-modal');

const cartCount = document.getElementById('cart-count');
const cartItems = document.getElementById('cart-items');
const cartTotal = document.getElementById('total-price');

const closeCart = document.getElementById('close-cart');
const closeProduct = document.getElementById('close-product');
const closeCheckout = document.getElementById('close-checkout');
const closeSuccess = document.getElementById('close-success-btn');

const categoriesList = document.getElementById('categories-list');
const productsList = document.getElementById('products-list');
const backBtn = document.getElementById('back-btn');
const sectionTitle = document.getElementById('section-title');

const checkoutForm = document.getElementById('checkout-form');
const clearCartBtn = document.getElementById('clear-cart-btn');
const checkoutBtn = document.getElementById('checkout-btn');
const checkoutCancelBtn = document.getElementById('checkout-cancel-btn');

// Инициализация приложения
async function initApp() {
    try {
        // Получить пользователя из Telegram
        const tg = window.Telegram.WebApp;
        const telegramUser = tg.initDataUnsafe?.user;

        if (telegramUser) {
            // Создать или получить пользователя
            currentUser = await api.getOrCreateUser(
                String(telegramUser.id),
                telegramUser.first_name,
                telegramUser.last_name,
                telegramUser.username
            );
            console.log('✅ Пользователь инициализирован:', currentUser);
        }

        // Загрузить категории
        await loadCategories();

        // Загрузить товары по умолчанию
        await loadProducts();

        // Инициализировать слушатели корзины
        cart.addListener(updateCartUI);
        updateCartUI();

        console.log('✅ Приложение инициализировано');
    } catch (error) {
        console.error('❌ Ошибка инициализации:', error);
        showError('Ошибка инициализации приложения');
    }
}

// Загрузить категории
async function loadCategories() {
    try {
        const categories = await api.getCategories();
        renderCategories(categories);
    } catch (error) {
        console.error('❌ Ошибка загрузки категорий:', error);
    }
}

// Загрузить товары
async function loadProducts(categoryId = null) {
    try {
        const products = await api.getProducts(categoryId);
        renderProducts(products);
        selectedCategory = categoryId;

        // Обновить UI кнопки "Назад"
        if (categoryId) {
            backBtn.style.display = 'block';
            sectionTitle.textContent = 'Товары в категории';
        } else {
            backBtn.style.display = 'none';
            sectionTitle.textContent = 'Каталог товаров';
        }
    } catch (error) {
        console.error('❌ Ошибка загрузки товаров:', error);
        showError('Ошибка загрузки товаров');
    }
}

// Рендер категорий
function renderCategories(categories) {
    categoriesList.innerHTML = '';

    categories.forEach(category => {
        const card = document.createElement('button');
        card.className = 'category-card';
        card.innerHTML = `
            <div class="category-icon">📂</div>
            <div class="category-name">${category.name}</div>
        `;
        card.addEventListener('click', () => loadProducts(category.id));
        categoriesList.appendChild(card);
    });
}

// Рендер товаров
function renderProducts(products) {
    productsList.innerHTML = '';

    if (products.length === 0) {
        productsList.innerHTML = '<div class="empty-state"><div class="empty-state-icon">😕</div><p>Товары не найдены</p></div>';
        return;
    }

    products.forEach(product => {
        const card = document.createElement('div');
        card.className = 'product-card';
        card.innerHTML = `
            <div class="product-image">${product.image_url || '📱'}</div>
            <div class="product-name">${product.name}</div>
            <div class="product-price">${product.price.toLocaleString()} ₽</div>
            <div class="product-stock">${product.stock > 0 ? '✅ В наличии' : '❌ Нет в наличии'}</div>
            <button class="add-btn" ${product.stock === 0 ? 'disabled' : ''}>
                ${product.stock > 0 ? '🛒 Добавить' : 'Нет в наличии'}
            </button>
        `;

        const addBtn = card.querySelector('.add-btn');
        addBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            if (product.stock > 0) {
                showProductDetail(product);
            }
        });

        card.addEventListener('click', () => showProductDetail(product));
        productsList.appendChild(card);
    });
}

// Показать детали товара
async function showProductDetail(product) {
    console.log('📖 Показываю детали товара:', product);
    
    const productTitle = document.getElementById('product-title');
    const productDetail = document.getElementById('product-detail');

    productTitle.textContent = product.name;
    productDetail.innerHTML = `
        <div class="product-detail-image">${product.image_url || '📱'}</div>
        <div class="product-detail-info">
            <h2>${product.name}</h2>
            <div class="product-detail-price">${product.price.toLocaleString()} ₽</div>
            
            ${product.brand ? `<div class="product-detail-specs"><strong>Бренд:</strong> ${product.brand}</div>` : ''}
            
            ${product.warranty_months ? `
                <div class="product-detail-specs">
                    <div class="spec-item">
                        <span>Гарантия:</span>
                        <span>${product.warranty_months} месяцев</span>
                    </div>
                </div>
            ` : ''}
            
            ${product.description ? `<p class="product-detail-description">${product.description}</p>` : ''}
            
            <button class="add-to-cart-btn" onclick="addToCartAndClose(${product.id})">
                🛒 Добавить в корзину
            </button>
        </div>
    `;

    productModal.classList.add('show');
}

// Добавить в корзину и закрыть модальное окно
function addToCartAndClose(productId) {
    // Получить товар из текущего списка
    fetch(`${API_URL}/api/v1/products/${productId}`)
        .then(resp => resp.json())
        .then(product => {
            cart.addItem(product, 1);
            productModal.classList.remove('show');
            alert('✅ Товар добавлен в корзину!');
        })
        .catch(err => {
            console.error('Ошибка:', err);
            alert('❌ Ошибка добавления товара');
        });
}

// Обновить UI корзины
function updateCartUI() {
    const count = cart.getCount();
    const total = cart.getTotal();

    cartCount.textContent = count;
    cartTotal.textContent = `${total.toLocaleString()} ₽`;

    // Рендер товаров в корзине
    cartItems.innerHTML = '';
    if (cart.items.length === 0) {
        cartItems.innerHTML = '<div class="empty-state"><div class="empty-state-icon">🛒</div><p>Корзина пуста</p></div>';
        clearCartBtn.disabled = true;
        checkoutBtn.disabled = true;
    } else {
        cart.items.forEach(item => {
            const itemEl = document.createElement('div');
            itemEl.className = 'cart-item';
            itemEl.innerHTML = `
                <div class="cart-item-info">
                    <h3>${item.name}</h3>
                    <div class="cart-item-price">${item.price.toLocaleString()} ₽</div>
                </div>
                <div class="cart-item-quantity">
                    <button onclick="updateQuantity(${item.id}, ${item.quantity - 1})">−</button>
                    <span>${item.quantity}</span>
                    <button onclick="updateQuantity(${item.id}, ${item.quantity + 1})">+</button>
                </div>
                <button class="cart-item-remove" onclick="removeFromCart(${item.id})">×</button>
            `;
            cartItems.appendChild(itemEl);
        });
        clearCartBtn.disabled = false;
        checkoutBtn.disabled = false;
    }
}

// Удалить товар из корзины
function removeFromCart(productId) {
    cart.removeItem(productId);
}

// Обновить количество
function updateQuantity(productId, quantity) {
    if (quantity > 0) {
        cart.updateQuantity(productId, quantity);
    }
}

// Оформить заказ
async function handleCheckout(e) {
    e.preventDefault();

    if (cart.items.length === 0) {
        showError('Корзина пуста!');
        return;
    }

    try {
        const name = document.getElementById('name').value;
        const phone = document.getElementById('phone').value;
        const address = document.getElementById('address').value;
        const delivery = document.getElementById('delivery').value;

        if (!name || !phone || !address) {
            showError('Заполните все поля!');
            return;
        }

        // Обновить данные пользователя
        if (currentUser) {
            await api.updateUser(String(currentUser.telegram_id), phone, address);
        }

        // Создать заказ
        const items = cart.items.map(item => ({
            product_id: item.id,
            quantity: item.quantity
        }));

        const order = await api.createOrder(currentUser.id, items, address);
        console.log('✅ Заказ создан:', order);

        // Показать успешное сообщение
        document.getElementById('order-number').textContent = `Номер заказа: ${order.order_number}`;
        document.getElementById('total-amount').textContent = `Сумма: ${order.total_amount.toLocaleString()} ₽`;

        checkoutModal.classList.remove('show');
        successModal.classList.add('show');

        // Очистить корзину
        cart.clear();
        checkoutForm.reset();

    } catch (error) {
        console.error('❌ Ошибка при оформлении заказа:', error);
        showError('Ошибка при оформлении заказа');
    }
}

// Показать ошибку
function showError(message) {
    alert(`❌ ${message}`);
}

// Event Listeners
cartBtn.addEventListener('click', () => {
    cartModal.classList.add('show');
});

closeCart.addEventListener('click', () => {
    cartModal.classList.remove('show');
});

closeProduct.addEventListener('click', () => {
    productModal.classList.remove('show');
});

closeCheckout.addEventListener('click', () => {
    checkoutModal.classList.remove('show');
});

checkoutCancelBtn.addEventListener('click', () => {
    checkoutModal.classList.remove('show');
});

closeSuccess.addEventListener('click', () => {
    successModal.classList.remove('show');
    if (window.Telegram?.WebApp) {
        window.Telegram.WebApp.close();
    }
});

clearCartBtn.addEventListener('click', () => {
    if (confirm('Вы уверены?')) {
        cart.clear();
    }
});

checkoutBtn.addEventListener('click', () => {
    if (cart.items.length === 0) {
        showError('Корзина пуста!');
        return;
    }
    cartModal.classList.remove('show');
    checkoutModal.classList.add('show');
    
    // Обновить сумму в форме
    const total = cart.getTotal();
    const delivery = document.getElementById('delivery').value === 'courier' ? 0 : 0;
    document.getElementById('summary-items').textContent = `${total.toLocaleString()} ₽`;
    document.getElementById('summary-delivery').textContent = `${delivery.toLocaleString()} ₽`;
    document.getElementById('summary-total').textContent = `${(total + delivery).toLocaleString()} ₽`;
});

backBtn.addEventListener('click', () => {
    loadProducts();
});

checkoutForm.addEventListener('submit', handleCheckout);

// Закрывать модальное окно при клике на фон
document.querySelectorAll('.modal').forEach(modal => {
    modal.addEventListener('click', (e) => {
        if (e.target === modal) {
            modal.classList.remove('show');
        }
    });
});

// Инициализировать при загрузке
document.addEventListener('DOMContentLoaded', initApp);
