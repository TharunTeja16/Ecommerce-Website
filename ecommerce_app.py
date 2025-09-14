from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ecommerce.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Models
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    price = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(500), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    stock_quantity = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    address = db.Column(db.Text, nullable=False)
    payment_method = db.Column(db.String(50), nullable=False)
    total_amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class OrderItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('order.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/products', methods=['GET'])
def get_products():
    """Get all products with optional filtering"""
    category = request.args.get('category', 'all')
    search = request.args.get('search', '')
    
    query = Product.query
    
    if category != 'all':
        query = query.filter(Product.category == category)
    
    if search:
        query = query.filter(
            (Product.title.contains(search)) | 
            (Product.description.contains(search))
        )
    
    products = query.all()
    
    return jsonify([{
        'id': product.id,
        'title': product.title,
        'description': product.description,
        'price': product.price,
        'image': product.image_url,
        'category': product.category,
        'stock_quantity': product.stock_quantity
    } for product in products])

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get a specific product by ID"""
    product = Product.query.get_or_404(product_id)
    return jsonify({
        'id': product.id,
        'title': product.title,
        'description': product.description,
        'price': product.price,
        'image': product.image_url,
        'category': product.category,
        'stock_quantity': product.stock_quantity
    })

@app.route('/api/products', methods=['POST'])
def create_product():
    """Create a new product (Admin only)"""
    data = request.get_json()
    
    product = Product(
        title=data['title'],
        description=data['description'],
        price=data['price'],
        image_url=data['image_url'],
        category=data['category'],
        stock_quantity=data.get('stock_quantity', 0)
    )
    
    db.session.add(product)
    db.session.commit()
    
    return jsonify({'message': 'Product created successfully', 'id': product.id}), 201

@app.route('/api/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    """Update a product (Admin only)"""
    product = Product.query.get_or_404(product_id)
    data = request.get_json()
    
    product.title = data.get('title', product.title)
    product.description = data.get('description', product.description)
    product.price = data.get('price', product.price)
    product.image_url = data.get('image_url', product.image_url)
    product.category = data.get('category', product.category)
    product.stock_quantity = data.get('stock_quantity', product.stock_quantity)
    product.updated_at = datetime.utcnow()
    
    db.session.commit()
    
    return jsonify({'message': 'Product updated successfully'})

@app.route('/api/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    """Delete a product (Admin only)"""
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    
    return jsonify({'message': 'Product deleted successfully'})

@app.route('/api/orders', methods=['POST'])
def create_order():
    """Create a new order"""
    data = request.get_json()
    
    # Create order
    order = Order(
        full_name=data['full_name'],
        email=data['email'],
        address=data['address'],
        payment_method=data['payment_method'],
        total_amount=data['total_amount']
    )
    
    db.session.add(order)
    db.session.flush()  # Get the order ID
    
    # Create order items
    for item in data['items']:
        order_item = OrderItem(
            order_id=order.id,
            product_id=item['id'],
            quantity=item['quantity'],
            price=item['price']
        )
        db.session.add(order_item)
        
        # Update stock quantity
        product = Product.query.get(item['id'])
        if product:
            product.stock_quantity -= item['quantity']
    
    db.session.commit()
    
    return jsonify({'message': 'Order created successfully', 'order_id': order.id}), 201

@app.route('/api/orders/<int:order_id>', methods=['GET'])
def get_order(order_id):
    """Get order details"""
    order = Order.query.get_or_404(order_id)
    order_items = OrderItem.query.filter_by(order_id=order_id).all()
    
    items = []
    for item in order_items:
        product = Product.query.get(item.product_id)
        items.append({
            'product_title': product.title,
            'quantity': item.quantity,
            'price': item.price
        })
    
    return jsonify({
        'id': order.id,
        'full_name': order.full_name,
        'email': order.email,
        'address': order.address,
        'payment_method': order.payment_method,
        'total_amount': order.total_amount,
        'status': order.status,
        'created_at': order.created_at.isoformat(),
        'items': items
    })

@app.route('/api/orders', methods=['GET'])
def get_orders():
    """Get all orders (Admin only)"""
    orders = Order.query.order_by(Order.created_at.desc()).all()
    
    return jsonify([{
        'id': order.id,
        'full_name': order.full_name,
        'email': order.email,
        'total_amount': order.total_amount,
        'status': order.status,
        'created_at': order.created_at.isoformat()
    } for order in orders])

@app.route('/api/orders/<int:order_id>/status', methods=['PUT'])
def update_order_status(order_id):
    """Update order status (Admin only)"""
    order = Order.query.get_or_404(order_id)
    data = request.get_json()
    
    order.status = data['status']
    db.session.commit()
    
    return jsonify({'message': 'Order status updated successfully'})

@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get all product categories"""
    categories = db.session.query(Product.category).distinct().all()
    return jsonify([cat[0] for cat in categories])

@app.route('/admin')
def admin_panel():
    """Admin panel for managing products and orders"""
    return render_template('admin.html')

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get dashboard statistics (Admin only)"""
    total_products = Product.query.count()
    total_orders = Order.query.count()
    total_revenue = db.session.query(db.func.sum(Order.total_amount)).scalar() or 0
    
    return jsonify({
        'total_products': total_products,
        'total_orders': total_orders,
        'total_revenue': total_revenue
    })

# Initialize database
@app.before_first_request
def create_tables():
    db.create_all()
    
    # Add sample products if database is empty
    if Product.query.count() == 0:
        sample_products = [
            {
                'title': 'Wireless Bluetooth Headphones',
                'description': 'High-quality wireless headphones with noise cancellation',
                'price': 99.99,
                'image_url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
                'category': 'electronics',
                'stock_quantity': 50
            },
            {
                'title': 'Smartphone Case',
                'description': 'Protective case for your smartphone with wireless charging',
                'price': 29.99,
                'image_url': 'https://images.unsplash.com/photo-1556656793-08538906a9f8?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
                'category': 'electronics',
                'stock_quantity': 100
            },
            {
                'title': 'Cotton T-Shirt',
                'description': 'Comfortable cotton t-shirt in various colors',
                'price': 19.99,
                'image_url': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
                'category': 'clothing',
                'stock_quantity': 75
            },
            {
                'title': 'Denim Jeans',
                'description': 'Classic blue denim jeans with perfect fit',
                'price': 59.99,
                'image_url': 'https://images.unsplash.com/photo-1542272604-787c3835535d?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
                'category': 'clothing',
                'stock_quantity': 60
            },
            {
                'title': 'Coffee Maker',
                'description': 'Automatic coffee maker for perfect morning brew',
                'price': 79.99,
                'image_url': 'https://images.unsplash.com/photo-1559056199-641a0ac8b55e?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
                'category': 'home',
                'stock_quantity': 30
            },
            {
                'title': 'Garden Tools Set',
                'description': 'Complete set of gardening tools for your backyard',
                'price': 49.99,
                'image_url': 'https://images.unsplash.com/photo-1416879595882-3373a0480b5b?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
                'category': 'home',
                'stock_quantity': 40
            },
            {
                'title': 'Yoga Mat',
                'description': 'Non-slip yoga mat for comfortable workouts',
                'price': 34.99,
                'image_url': 'https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
                'category': 'sports',
                'stock_quantity': 80
            },
            {
                'title': 'Dumbbell Set',
                'description': 'Adjustable dumbbell set for home gym',
                'price': 149.99,
                'image_url': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80',
                'category': 'sports',
                'stock_quantity': 25
            }
        ]
        
        for product_data in sample_products:
            product = Product(**product_data)
            db.session.add(product)
        
        db.session.commit()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
