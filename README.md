# ShopEasy - Modern Ecommerce Website

A complete ecommerce solution built with Flask backend and modern frontend technologies. This application provides a full-featured online shopping experience with product management, shopping cart, order processing, and admin panel.

## Features

### Customer Features
- 🛍️ **Product Catalog**: Browse products by category with search functionality
- 🛒 **Shopping Cart**: Add/remove items, update quantities, view cart total
- 💳 **Checkout Process**: Complete order placement with customer information
- 📱 **Responsive Design**: Mobile-first design that works on all devices
- 🔍 **Search & Filter**: Find products quickly with category filters and search
- ⚡ **Real-time Updates**: Dynamic cart updates and product filtering

### Admin Features
- 📊 **Dashboard**: Overview of products, orders, and revenue statistics
- 📦 **Product Management**: Add, edit, delete, and manage product inventory
- 📋 **Order Management**: View and update order status
- 👥 **Customer Management**: Track customer orders and spending
- 📈 **Analytics**: Revenue tracking and business insights

### Technical Features
- 🚀 **RESTful API**: Clean API endpoints for all operations
- 🗄️ **Database Integration**: SQLite database with SQLAlchemy ORM
- 🔒 **Data Validation**: Input validation and error handling
- 📧 **Email Integration**: Order confirmation emails (configurable)
- 🎨 **Modern UI**: Beautiful, responsive interface with smooth animations

## Technology Stack

### Backend
- **Flask**: Python web framework
- **SQLAlchemy**: Database ORM
- **SQLite**: Database (easily configurable for production)
- **Flask-Mail**: Email functionality

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with Flexbox and Grid
- **JavaScript (ES6+)**: Interactive functionality
- **Font Awesome**: Icons
- **Google Fonts**: Typography

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd ecommerce-website
```

### Step 2: Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python ecommerce_app.py
```

The application will start on `http://localhost:5000`

### Step 5: Access the Application
- **Main Website**: `http://localhost:5000`
- **Admin Panel**: `http://localhost:5000/admin`
- **API Documentation**: `http://localhost:5000/api/products`

## Project Structure

```
ecommerce-website/
├── ecommerce_app.py          # Main Flask application
├── index.html                # Main website frontend
├── script.js                 # Frontend JavaScript
├── styles.css                # CSS styles
├── templates/
│   └── admin.html            # Admin panel template
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── ecommerce.db             # SQLite database (created automatically)
```

## API Endpoints

### Products
- `GET /api/products` - Get all products
- `GET /api/products?category=electronics` - Filter by category
- `GET /api/products?search=keyword` - Search products
- `GET /api/products/{id}` - Get specific product
- `POST /api/products` - Create new product (Admin)
- `PUT /api/products/{id}` - Update product (Admin)
- `DELETE /api/products/{id}` - Delete product (Admin)

### Orders
- `GET /api/orders` - Get all orders (Admin)
- `GET /api/orders/{id}` - Get specific order
- `POST /api/orders` - Create new order
- `PUT /api/orders/{id}/status` - Update order status (Admin)

### Statistics
- `GET /api/stats` - Get dashboard statistics (Admin)

## Configuration

### Database Configuration
The application uses SQLite by default. To use a different database, update the `SQLALCHEMY_DATABASE_URI` in `ecommerce_app.py`:

```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://user:password@localhost/ecommerce'
```

### Email Configuration
To enable email notifications, set environment variables:

```bash
export MAIL_USERNAME=your-email@gmail.com
export MAIL_PASSWORD=your-app-password
```

Or update the configuration in `ecommerce_app.py`.

## Usage Guide

### For Customers
1. **Browse Products**: Visit the homepage to see featured products
2. **Search & Filter**: Use the search bar or category filters to find products
3. **Add to Cart**: Click "Add to Cart" on any product
4. **View Cart**: Click the cart icon to see your items
5. **Checkout**: Click "Proceed to Checkout" and fill in your details
6. **Place Order**: Complete the order form to place your order

### For Administrators
1. **Access Admin Panel**: Visit `/admin` to access the admin dashboard
2. **Manage Products**: Add, edit, or delete products from the Products section
3. **View Orders**: Monitor customer orders in the Orders section
4. **Update Status**: Change order status as orders are processed
5. **View Analytics**: Check revenue and statistics on the dashboard

## Sample Data

The application comes with sample products in various categories:
- Electronics (Headphones, Smartphone Case)
- Clothing (T-Shirt, Jeans)
- Home & Garden (Coffee Maker, Garden Tools)
- Sports (Yoga Mat, Dumbbell Set)

## Customization

### Adding New Categories
1. Update the category options in `admin.html`
2. Add category filtering in `script.js`
3. Update the category cards in `index.html`

### Styling
- Modify `styles.css` to change the appearance
- Update color scheme by changing CSS variables
- Add new animations or effects

### Functionality
- Extend the API in `ecommerce_app.py`
- Add new features in `script.js`
- Modify the database schema as needed

## Production Deployment

### Environment Variables
Set these environment variables for production:

```bash
export FLASK_ENV=production
export SECRET_KEY=your-secret-key
export DATABASE_URL=your-production-database-url
export MAIL_USERNAME=your-email
export MAIL_PASSWORD=your-password
```

### Database Migration
For production, consider using a proper database like PostgreSQL:

```bash
pip install psycopg2-binary
```

### Security Considerations
- Change the default secret key
- Use environment variables for sensitive data
- Enable HTTPS in production
- Implement proper authentication for admin functions
- Add rate limiting for API endpoints

## Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Kill process using port 5000
   lsof -ti:5000 | xargs kill -9
   ```

2. **Database Issues**
   ```bash
   # Delete database file to reset
   rm ecommerce.db
   ```

3. **Module Not Found**
   ```bash
   # Ensure virtual environment is activated
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For support or questions, please open an issue in the repository or contact the development team.

---

**Happy Shopping! 🛍️**