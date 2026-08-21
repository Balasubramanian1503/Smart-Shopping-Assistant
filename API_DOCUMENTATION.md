# API Documentation - AI-Powered Smart Shopping Assistant

Base URL: `http://127.0.0.1:5000/api`

---

## 🔐 1. Authentication Endpoints

### POST `/auth/register`
Creates a new customer account.
- **Request Body**:
  ```json
  {
    "name": "Rahul Sharma",
    "email": "rahul@example.com",
    "password": "password123"
  }
  ```
- **Response** (201 Created):
  ```json
  {
    "token": "eyJhbGciOiJIUzI1Ni...",
    "user": { "id": 2, "name": "Rahul Sharma", "email": "rahul@example.com", "role": "CUSTOMER" }
  }
  ```

### POST `/auth/login`
Authenticates existing user and returns JWT token.
- **Request Body**:
  ```json
  {
    "email": "customer@smartshop.com",
    "password": "customer123"
  }
  ```
- **Response** (200 OK):
  ```json
  {
    "token": "eyJhbGciOiJIUzI1Ni...",
    "user": { "id": 2, "name": "Rahul Sharma", "email": "customer@smartshop.com", "role": "CUSTOMER" }
  }
  ```

### GET `/auth/me`
Header: `Authorization: Bearer <token>`
Returns current authenticated user details.

---

## 🤖 2. AI Shopping Chatbot Endpoint

### POST `/chat`
Header: `Authorization: Bearer <token>` (Optional)
- **Request Body**:
  ```json
  {
    "message": "I need a phone under 25000 with a good camera",
    "session_token": "optional-uuid-token"
  }
  ```
- **Response** (200 OK):
  ```json
  {
    "message": "Here are the top matches for your request! I recommend the Samsung Galaxy S23 FE...",
    "intent": "PRODUCT_SEARCH",
    "session_token": "a1b2c3d4-session-token",
    "filters": {
      "category": "Smartphones",
      "max_price": 25000,
      "purpose": "Camera",
      "specs": { "camera": "50MP" }
    },
    "products": [
      {
        "id": 1,
        "name": "Samsung Galaxy S23 FE",
        "brand": "Samsung",
        "price": 49999,
        "ai_match": 94,
        "ai_explanation": "I recommend the Samsung Galaxy S23 FE because it has 50MP OIS camera..."
      }
    ],
    "is_relaxed": false,
    "relaxation_message": null
  }
  ```

---

## 📦 3. Product Catalog Endpoints

### GET `/products`
Query Parameters: `category`, `brand`, `min_price`, `max_price`, `min_rating`, `search`, `sort_by`

### GET `/products/:id`
Returns product details, specifications, reviews list, and review sentiment summary.

---

## 🛒 4. Cart & Wishlist Endpoints

- `GET /cart`
- `POST /cart/add` `{ "product_id": 1, "quantity": 1 }`
- `PUT /cart/update` `{ "cart_id": 1, "quantity": 2 }`
- `DELETE /cart/remove/:cart_id`
- `POST /wishlist/toggle` `{ "product_id": 1 }`

---

## 💳 5. Orders Endpoints

- `GET /orders`
- `POST /orders/checkout` `{ "shipping_address": "Bengaluru, India" }`

---

## 📊 6. Admin Dashboard Endpoints (Requires ADMIN Role)

- `GET /admin/analytics`: Returns sales stats, top searched categories, budget distribution, failed queries.
- `POST /admin/products`: Create product.
- `PUT /admin/products/:id`: Update product.
- `DELETE /admin/products/:id`: Delete product.
- `GET /admin/orders`: List all customer orders.
- `PUT /admin/orders/:id/status`: Update order status (`Processing`, `Shipped`, `Delivered`, `Cancelled`).
