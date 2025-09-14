// Ecommerce Website JavaScript

// API Configuration
const API_BASE_URL = 'http://localhost:5000/api';

// Product data will be loaded from API
let products = [];

// Cart functionality
let cart = [];
let currentFilter = 'all';

// DOM elements
const productGrid = document.getElementById('productGrid');
const cartSidebar = document.getElementById('cartSidebar');
const cartItems = document.getElementById('cartItems');
const cartCount = document.getElementById('cartCount');
const cartTotal = document.getElementById('cartTotal');
const cartBtn = document.getElementById('cartBtn');
const closeCart = document.getElementById('closeCart');
const checkoutModal = document.getElementById('checkoutModal');
const closeCheckout = document.getElementById('closeCheckout');
const checkoutForm = document.getElementById('checkoutForm');
const searchInput = document.getElementById('searchInput');

// Initialize the app
document.addEventListener('DOMContentLoaded', function() {
    loadProducts();
    setupEventListeners();
    updateCartUI();
});

// Load products from API
async function loadProducts() {
    try {
        showLoading();
        const response = await fetch(`${API_BASE_URL}/products`);
        if (response.ok) {
            products = await response.json();
            displayProducts(products);
        } else {
            console.error('Failed to load products');
            displayProducts([]);
        }
    } catch (error) {
        console.error('Error loading products:', error);
        displayProducts([]);
    }
}

// Setup event listeners
function setupEventListeners() {
    // Cart sidebar
    cartBtn.addEventListener('click', toggleCart);
    closeCart.addEventListener('click', toggleCart);
    
    // Checkout modal
    closeCheckout.addEventListener('click', closeCheckoutModal);
    
    // Checkout form
    checkoutForm.addEventListener('submit', handleCheckout);
    
    // Search functionality
    searchInput.addEventListener('input', handleSearch);
    
    // Close modals when clicking outside
    window.addEventListener('click', function(event) {
        if (event.target === checkoutModal) {
            closeCheckoutModal();
        }
    });
}

// Display products
function displayProducts(productsToShow) {
    productGrid.innerHTML = '';
    
    if (productsToShow.length === 0) {
        productGrid.innerHTML = '<div class="no-products">No products found</div>';
        return;
    }
    
    productsToShow.forEach(product => {
        const productCard = createProductCard(product);
        productGrid.appendChild(productCard);
    });
}

// Create product card
function createProductCard(product) {
    const card = document.createElement('div');
    card.className = 'product-card';
    card.innerHTML = `
        <img src="${product.image}" alt="${product.title}" class="product-image">
        <div class="product-info">
            <h3 class="product-title">${product.title}</h3>
            <p class="product-description">${product.description}</p>
            <div class="product-price">$${product.price.toFixed(2)}</div>
            <button class="add-to-cart" onclick="addToCart(${product.id})">
                Add to Cart
            </button>
        </div>
    `;
    return card;
}

// Add to cart
function addToCart(productId) {
    const product = products.find(p => p.id === productId);
    if (!product) return;
    
    const existingItem = cart.find(item => item.id === productId);
    
    if (existingItem) {
        existingItem.quantity += 1;
    } else {
        cart.push({
            ...product,
            quantity: 1
        });
    }
    
    updateCartUI();
    showSuccessMessage(`${product.title} added to cart!`);
}

// Remove from cart
function removeFromCart(productId) {
    cart = cart.filter(item => item.id !== productId);
    updateCartUI();
}

// Update quantity
function updateQuantity(productId, change) {
    const item = cart.find(item => item.id === productId);
    if (!item) return;
    
    item.quantity += change;
    
    if (item.quantity <= 0) {
        removeFromCart(productId);
    } else {
        updateCartUI();
    }
}

// Update cart UI
function updateCartUI() {
    // Update cart count
    const totalItems = cart.reduce((sum, item) => sum + item.quantity, 0);
    cartCount.textContent = totalItems;
    
    // Update cart items
    cartItems.innerHTML = '';
    
    if (cart.length === 0) {
        cartItems.innerHTML = '<div class="empty-cart">Your cart is empty</div>';
        cartTotal.textContent = '0.00';
        return;
    }
    
    cart.forEach(item => {
        const cartItem = document.createElement('div');
        cartItem.className = 'cart-item';
        cartItem.innerHTML = `
            <img src="${item.image}" alt="${item.title}" class="cart-item-image">
            <div class="cart-item-info">
                <div class="cart-item-title">${item.title}</div>
                <div class="cart-item-price">$${item.price.toFixed(2)}</div>
                <div class="cart-item-quantity">
                    <button class="quantity-btn" onclick="updateQuantity(${item.id}, -1)">-</button>
                    <span>${item.quantity}</span>
                    <button class="quantity-btn" onclick="updateQuantity(${item.id}, 1)">+</button>
                    <button class="remove-item" onclick="removeFromCart(${item.id})">Remove</button>
                </div>
            </div>
        `;
        cartItems.appendChild(cartItem);
    });
    
    // Update total
    const total = cart.reduce((sum, item) => sum + (item.price * item.quantity), 0);
    cartTotal.textContent = total.toFixed(2);
}

// Toggle cart sidebar
function toggleCart() {
    cartSidebar.classList.toggle('open');
}

// Close checkout modal
function closeCheckoutModal() {
    checkoutModal.classList.remove('open');
}

// Handle checkout
async function handleCheckout(event) {
    event.preventDefault();
    
    const orderData = {
        full_name: document.getElementById('fullName').value,
        email: document.getElementById('email').value,
        address: document.getElementById('address').value,
        payment_method: document.getElementById('payment').value,
        items: cart.map(item => ({
            id: item.id,
            quantity: item.quantity,
            price: item.price
        })),
        total_amount: cart.reduce((sum, item) => sum + (item.price * item.quantity), 0)
    };
    
    try {
        const response = await fetch(`${API_BASE_URL}/orders`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(orderData)
        });
        
        if (response.ok) {
            const result = await response.json();
            showSuccessMessage(`Order placed successfully! Order ID: ${result.order_id}`);
            
            // Clear cart
            cart = [];
            updateCartUI();
            closeCheckoutModal();
            checkoutForm.reset();
        } else {
            showSuccessMessage('Error placing order. Please try again.');
        }
    } catch (error) {
        console.error('Error placing order:', error);
        showSuccessMessage('Error placing order. Please try again.');
    }
}

// Filter products
async function filterProducts(category) {
    currentFilter = category;
    
    // Update filter buttons
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');
    
    try {
        showLoading();
        const url = category === 'all' 
            ? `${API_BASE_URL}/products` 
            : `${API_BASE_URL}/products?category=${category}`;
        
        const response = await fetch(url);
        if (response.ok) {
            const filteredProducts = await response.json();
            displayProducts(filteredProducts);
        } else {
            console.error('Failed to filter products');
            displayProducts([]);
        }
    } catch (error) {
        console.error('Error filtering products:', error);
        displayProducts([]);
    }
}

// Search functionality
async function handleSearch() {
    const searchTerm = searchInput.value;
    
    try {
        showLoading();
        let url = `${API_BASE_URL}/products`;
        const params = new URLSearchParams();
        
        if (currentFilter !== 'all') {
            params.append('category', currentFilter);
        }
        if (searchTerm) {
            params.append('search', searchTerm);
        }
        
        if (params.toString()) {
            url += '?' + params.toString();
        }
        
        const response = await fetch(url);
        if (response.ok) {
            const filteredProducts = await response.json();
            displayProducts(filteredProducts);
        } else {
            console.error('Failed to search products');
            displayProducts([]);
        }
    } catch (error) {
        console.error('Error searching products:', error);
        displayProducts([]);
    }
}

// Scroll to products section
function scrollToProducts() {
    document.getElementById('products').scrollIntoView({
        behavior: 'smooth'
    });
}

// Show success message
function showSuccessMessage(message) {
    // Create success message element
    const successMsg = document.createElement('div');
    successMsg.className = 'success-message show';
    successMsg.textContent = message;
    
    // Insert at the top of the page
    document.body.insertBefore(successMsg, document.body.firstChild);
    
    // Remove after 3 seconds
    setTimeout(() => {
        successMsg.remove();
    }, 3000);
}

// Smooth scrolling for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Add to cart button click handler
window.addToCart = addToCart;

// Update quantity handlers
window.updateQuantity = updateQuantity;
window.removeFromCart = removeFromCart;

// Filter products handler
window.filterProducts = filterProducts;

// Scroll to products handler
window.scrollToProducts = scrollToProducts;

// Checkout button handler
document.getElementById('checkoutBtn').addEventListener('click', function() {
    if (cart.length === 0) {
        showSuccessMessage('Your cart is empty!');
        return;
    }
    checkoutModal.classList.add('open');
});

// Mobile menu toggle (if needed)
function toggleMobileMenu() {
    const navMenu = document.querySelector('.nav-menu');
    navMenu.classList.toggle('active');
}

// Add loading state for better UX
function showLoading() {
    productGrid.innerHTML = '<div class="loading"><div class="spinner"></div></div>';
}

// Initialize with a slight delay to show loading
window.addEventListener('load', function() {
    setTimeout(() => {
        loadProducts();
    }, 500);
});

// Add keyboard navigation support
document.addEventListener('keydown', function(event) {
    // Close cart with Escape key
    if (event.key === 'Escape') {
        cartSidebar.classList.remove('open');
        checkoutModal.classList.remove('open');
    }
});

// Add cart animation
function animateCart() {
    cartBtn.style.transform = 'scale(1.2)';
    setTimeout(() => {
        cartBtn.style.transform = 'scale(1)';
    }, 200);
}

// Enhanced add to cart with animation
const originalAddToCart = addToCart;
addToCart = function(productId) {
    originalAddToCart(productId);
    animateCart();
};

// Add product hover effects
document.addEventListener('DOMContentLoaded', function() {
    // Add hover effects to product cards
    const style = document.createElement('style');
    style.textContent = `
        .product-card {
            transition: all 0.3s ease;
        }
        .product-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 30px rgba(0,0,0,0.2);
        }
        .add-to-cart {
            transition: all 0.3s ease;
        }
        .add-to-cart:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,123,255,0.3);
        }
    `;
    document.head.appendChild(style);
});
