# 🛒 Smart Follow-Me Shopping Cart

A PyQt5 desktop application simulating a smart shopping cart that follows users and auto-detects items dropped into the cart with real-time price display.

![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)
![PyQt5](https://img.shields.io/badge/PyQt5-5.15+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- **🤖 Follow-Me Robot Status** - Real-time display of robot following status, distance, battery, and speed
- **📦 Auto Item Detection** - Simulated item detection when products are dropped into cart
- **💰 Real-Time Pricing** - Instant price display with animated feedback
- **📋 Cart Summary** - Live updating cart with item list, quantities, and totals
- **🧾 Tax Calculation** - Automatic tax calculation (8%)
- **🎨 Dark Theme UI** - Modern dark theme optimized for kiosk/embedded displays
- **🛒 Checkout Flow** - Complete checkout simulation

## 📸 Screenshots

The UI features:
- Left panel: Item detection display with large price readout
- Right panel: Scrollable cart summary with running totals
- Robot status indicators showing follow mode, distance, battery

## 🔧 Requirements

- Python 3.6+
- PyQt5 >= 5.15.0

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/follow-me-shopping-cart.git
cd follow-me-shopping-cart
```

2. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## 🚀 Usage

Run the application:
```bash
python shopping_cart.py
```

### Controls:
- **Simulate Item Drop** - Click to simulate an item being placed in the cart
- **✕ Remove** - Click next to any item to remove it
- **Clear Cart** - Remove all items
- **Checkout** - Complete the transaction

## 🏗️ Project Structure

```
follow-me-shopping-cart/
├── shopping_cart.py    # Main application
├── requirements.txt    # Python dependencies
├── README.md          # Documentation
└── .gitignore         # Git ignore rules
```

## 🔌 Future Hardware Integration

This UI is designed to integrate with:
- **RFID/Barcode Scanner** - Replace `_simulate_detection()` with real scanner input
- **Weight Sensors** - Detect items placed in cart
- **Camera + ML** - Visual item recognition
- **Motor Controller** - Robot follow-me locomotion
- **Ultrasonic/LiDAR** - Distance sensing for following

## 🛠️ Customization

### Adding Products

Edit the `PRODUCT_DATABASE` dictionary in `shopping_cart.py`:

```python
PRODUCT_DATABASE = {
    "P001": {"name": "Milk 1L", "price": 2.99, "category": "Dairy"},
    # Add more products...
}
```

### Changing Tax Rate

Modify the tax calculation in `CartSummaryWidget._update_display()`:

```python
tax = subtotal * 0.08  # Change 0.08 to desired rate
```

## 📄 License

MIT License - Feel free to use and modify for your projects.

## 👤 Author

Created for smart shopping cart robotics projects.
