"""
Follow-Me Shopping Cart - Smart Item Detection UI
Auto-detects items dropped into cart and displays prices in real-time.
"""

import sys
import random
from datetime import datetime
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QTableWidget, QTableWidgetItem, QGroupBox,
    QFrame, QSizePolicy, QHeaderView, QMessageBox, QSpacerItem
)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QFont, QColor, QPalette, QIcon


# Sample product database (simulating barcode/RFID detection)
PRODUCT_DATABASE = {
    "P001": {"name": "Milk 1L", "price": 2.99, "category": "Dairy"},
    "P002": {"name": "Bread Loaf", "price": 1.49, "category": "Bakery"},
    "P003": {"name": "Apples (1kg)", "price": 3.29, "category": "Fruits"},
    "P004": {"name": "Chicken Breast", "price": 7.99, "category": "Meat"},
    "P005": {"name": "Orange Juice", "price": 4.49, "category": "Beverages"},
    "P006": {"name": "Cheese Block", "price": 5.99, "category": "Dairy"},
    "P007": {"name": "Pasta 500g", "price": 1.99, "category": "Grocery"},
    "P008": {"name": "Tomato Sauce", "price": 2.49, "category": "Grocery"},
    "P009": {"name": "Bananas (1kg)", "price": 1.79, "category": "Fruits"},
    "P010": {"name": "Yogurt Pack", "price": 3.99, "category": "Dairy"},
    "P011": {"name": "Eggs (12pc)", "price": 4.29, "category": "Dairy"},
    "P012": {"name": "Coffee Beans", "price": 9.99, "category": "Beverages"},
    "P013": {"name": "Chocolate Bar", "price": 2.29, "category": "Snacks"},
    "P014": {"name": "Potato Chips", "price": 3.49, "category": "Snacks"},
    "P015": {"name": "Ice Cream", "price": 5.49, "category": "Frozen"},
}


class StatusIndicator(QFrame):
    """LED-style status indicator widget."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(20, 20)
        self._active = False
        self._update_style()
    
    def set_active(self, active: bool):
        self._active = active
        self._update_style()
    
    def _update_style(self):
        color = "#00ff00" if self._active else "#444444"
        glow = "0 0 10px #00ff00" if self._active else "none"
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {color};
                border-radius: 10px;
                border: 2px solid #666666;
            }}
        """)


class ItemDetectionWidget(QGroupBox):
    """Widget showing last detected item with animation."""
    
    item_detected = pyqtSignal(str, str, float)  # product_id, name, price
    
    def __init__(self, parent=None):
        super().__init__("🛒 Item Detection", parent)
        self._setup_ui()
        
    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        
        # Detection status
        status_layout = QHBoxLayout()
        self.status_indicator = StatusIndicator()
        self.status_label = QLabel("Waiting for item...")
        self.status_label.setFont(QFont("Segoe UI", 12))
        status_layout.addWidget(self.status_indicator)
        status_layout.addWidget(self.status_label)
        status_layout.addStretch()
        layout.addLayout(status_layout)
        
        # Detected item display
        self.item_frame = QFrame()
        self.item_frame.setStyleSheet("""
            QFrame {
                background-color: #2a2a2a;
                border-radius: 10px;
                padding: 15px;
            }
        """)
        item_layout = QVBoxLayout(self.item_frame)
        
        self.item_name_label = QLabel("---")
        self.item_name_label.setFont(QFont("Segoe UI", 24, QFont.Bold))
        self.item_name_label.setAlignment(Qt.AlignCenter)
        self.item_name_label.setStyleSheet("color: #ffffff;")
        
        self.item_price_label = QLabel("$0.00")
        self.item_price_label.setFont(QFont("Segoe UI", 36, QFont.Bold))
        self.item_price_label.setAlignment(Qt.AlignCenter)
        self.item_price_label.setStyleSheet("color: #00ff88;")
        
        self.item_category_label = QLabel("")
        self.item_category_label.setFont(QFont("Segoe UI", 11))
        self.item_category_label.setAlignment(Qt.AlignCenter)
        self.item_category_label.setStyleSheet("color: #888888;")
        
        item_layout.addWidget(self.item_name_label)
        item_layout.addWidget(self.item_price_label)
        item_layout.addWidget(self.item_category_label)
        
        layout.addWidget(self.item_frame)
        
        # Simulate detection button (for testing)
        self.simulate_btn = QPushButton("📦 Simulate Item Drop")
        self.simulate_btn.setFont(QFont("Segoe UI", 12))
        self.simulate_btn.setMinimumHeight(50)
        self.simulate_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078d4;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background-color: #1084d8;
            }
            QPushButton:pressed {
                background-color: #006cbd;
            }
        """)
        self.simulate_btn.clicked.connect(self._simulate_detection)
        layout.addWidget(self.simulate_btn)
    
    def _simulate_detection(self):
        """Simulate an item being dropped into the cart."""
        product_id = random.choice(list(PRODUCT_DATABASE.keys()))
        product = PRODUCT_DATABASE[product_id]
        self.show_detected_item(product_id, product["name"], product["price"], product["category"])
    
    def show_detected_item(self, product_id: str, name: str, price: float, category: str):
        """Display detected item with visual feedback."""
        self.status_indicator.set_active(True)
        self.status_label.setText("✓ Item Detected!")
        self.status_label.setStyleSheet("color: #00ff88; font-weight: bold;")
        
        self.item_name_label.setText(name)
        self.item_price_label.setText(f"${price:.2f}")
        self.item_category_label.setText(f"Category: {category}")
        
        # Flash effect
        self.item_frame.setStyleSheet("""
            QFrame {
                background-color: #1a4a2a;
                border-radius: 10px;
                padding: 15px;
                border: 2px solid #00ff88;
            }
        """)
        
        # Emit signal
        self.item_detected.emit(product_id, name, price)
        
        # Reset after delay
        QTimer.singleShot(2000, self._reset_display)
    
    def _reset_display(self):
        """Reset display to waiting state."""
        self.status_indicator.set_active(False)
        self.status_label.setText("Waiting for item...")
        self.status_label.setStyleSheet("color: #ffffff;")
        self.item_frame.setStyleSheet("""
            QFrame {
                background-color: #2a2a2a;
                border-radius: 10px;
                padding: 15px;
            }
        """)


class CartSummaryWidget(QGroupBox):
    """Widget displaying cart contents and totals."""
    
    def __init__(self, parent=None):
        super().__init__("📋 Cart Summary", parent)
        self._items = []
        self._setup_ui()
    
    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(10)
        
        # Items table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["#", "Item", "Price", ""])
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeToContents)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #1e1e1e;
                color: #d4d4d4;
                border: 1px solid #3c3c3c;
                border-radius: 5px;
                gridline-color: #3c3c3c;
            }
            QTableWidget::item {
                padding: 8px;
            }
            QTableWidget::item:selected {
                background-color: #264f78;
            }
            QHeaderView::section {
                background-color: #2d2d2d;
                color: #ffffff;
                padding: 8px;
                border: none;
                font-weight: bold;
            }
        """)
        layout.addWidget(self.table)
        
        # Totals section
        totals_frame = QFrame()
        totals_frame.setStyleSheet("""
            QFrame {
                background-color: #2d2d2d;
                border-radius: 8px;
                padding: 10px;
            }
        """)
        totals_layout = QVBoxLayout(totals_frame)
        
        # Items count
        count_layout = QHBoxLayout()
        count_label = QLabel("Items:")
        count_label.setFont(QFont("Segoe UI", 14))
        self.count_value = QLabel("0")
        self.count_value.setFont(QFont("Segoe UI", 14, QFont.Bold))
        self.count_value.setStyleSheet("color: #00aaff;")
        count_layout.addWidget(count_label)
        count_layout.addStretch()
        count_layout.addWidget(self.count_value)
        totals_layout.addLayout(count_layout)
        
        # Subtotal
        subtotal_layout = QHBoxLayout()
        subtotal_label = QLabel("Subtotal:")
        subtotal_label.setFont(QFont("Segoe UI", 14))
        self.subtotal_value = QLabel("$0.00")
        self.subtotal_value.setFont(QFont("Segoe UI", 14, QFont.Bold))
        subtotal_layout.addWidget(subtotal_label)
        subtotal_layout.addStretch()
        subtotal_layout.addWidget(self.subtotal_value)
        totals_layout.addLayout(subtotal_layout)
        
        # Tax
        tax_layout = QHBoxLayout()
        tax_label = QLabel("Tax (8%):")
        tax_label.setFont(QFont("Segoe UI", 14))
        self.tax_value = QLabel("$0.00")
        self.tax_value.setFont(QFont("Segoe UI", 14))
        self.tax_value.setStyleSheet("color: #888888;")
        tax_layout.addWidget(tax_label)
        tax_layout.addStretch()
        tax_layout.addWidget(self.tax_value)
        totals_layout.addLayout(tax_layout)
        
        # Divider
        divider = QFrame()
        divider.setFrameShape(QFrame.HLine)
        divider.setStyleSheet("background-color: #444444;")
        totals_layout.addWidget(divider)
        
        # Total
        total_layout = QHBoxLayout()
        total_label = QLabel("TOTAL:")
        total_label.setFont(QFont("Segoe UI", 20, QFont.Bold))
        self.total_value = QLabel("$0.00")
        self.total_value.setFont(QFont("Segoe UI", 28, QFont.Bold))
        self.total_value.setStyleSheet("color: #00ff88;")
        total_layout.addWidget(total_label)
        total_layout.addStretch()
        total_layout.addWidget(self.total_value)
        totals_layout.addLayout(total_layout)
        
        layout.addWidget(totals_frame)
        
        # Action buttons
        btn_layout = QHBoxLayout()
        
        self.clear_btn = QPushButton("🗑️ Clear Cart")
        self.clear_btn.setFont(QFont("Segoe UI", 11))
        self.clear_btn.setMinimumHeight(40)
        self.clear_btn.setStyleSheet("""
            QPushButton {
                background-color: #d83b3b;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 16px;
            }
            QPushButton:hover {
                background-color: #e04545;
            }
        """)
        self.clear_btn.clicked.connect(self.clear_cart)
        
        self.checkout_btn = QPushButton("✓ Checkout")
        self.checkout_btn.setFont(QFont("Segoe UI", 11, QFont.Bold))
        self.checkout_btn.setMinimumHeight(40)
        self.checkout_btn.setStyleSheet("""
            QPushButton {
                background-color: #107c10;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 16px;
            }
            QPushButton:hover {
                background-color: #148814;
            }
        """)
        self.checkout_btn.clicked.connect(self._checkout)
        
        btn_layout.addWidget(self.clear_btn)
        btn_layout.addWidget(self.checkout_btn)
        layout.addLayout(btn_layout)
    
    def add_item(self, product_id: str, name: str, price: float):
        """Add item to cart."""
        self._items.append({"id": product_id, "name": name, "price": price})
        self._update_display()
    
    def remove_item(self, index: int):
        """Remove item from cart by index."""
        if 0 <= index < len(self._items):
            self._items.pop(index)
            self._update_display()
    
    def clear_cart(self):
        """Clear all items from cart."""
        self._items.clear()
        self._update_display()
    
    def _update_display(self):
        """Update table and totals."""
        self.table.setRowCount(len(self._items))
        
        subtotal = 0.0
        for i, item in enumerate(self._items):
            # Number
            num_item = QTableWidgetItem(str(i + 1))
            num_item.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(i, 0, num_item)
            
            # Name
            self.table.setItem(i, 1, QTableWidgetItem(item["name"]))
            
            # Price
            price_item = QTableWidgetItem(f"${item['price']:.2f}")
            price_item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            self.table.setItem(i, 2, price_item)
            
            # Remove button
            remove_btn = QPushButton("✕")
            remove_btn.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                    color: #ff6666;
                    border: none;
                    font-size: 14px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    color: #ff3333;
                }
            """)
            remove_btn.clicked.connect(lambda checked, idx=i: self.remove_item(idx))
            self.table.setCellWidget(i, 3, remove_btn)
            
            subtotal += item["price"]
        
        tax = subtotal * 0.08
        total = subtotal + tax
        
        self.count_value.setText(str(len(self._items)))
        self.subtotal_value.setText(f"${subtotal:.2f}")
        self.tax_value.setText(f"${tax:.2f}")
        self.total_value.setText(f"${total:.2f}")
    
    def _checkout(self):
        """Handle checkout action."""
        if not self._items:
            QMessageBox.information(self, "Checkout", "Cart is empty!")
            return
        
        total = sum(item["price"] for item in self._items) * 1.08
        msg = QMessageBox(self)
        msg.setWindowTitle("Checkout Complete")
        msg.setText(f"🎉 Thank you for shopping!\n\nTotal: ${total:.2f}\n\nItems: {len(self._items)}")
        msg.setIcon(QMessageBox.Information)
        msg.exec_()
        self.clear_cart()


class FollowStatusWidget(QGroupBox):
    """Widget showing robot follow status."""
    
    def __init__(self, parent=None):
        super().__init__("🤖 Robot Status", parent)
        self._setup_ui()
        self._start_simulation()
    
    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(10)
        
        # Follow mode indicator
        mode_layout = QHBoxLayout()
        self.mode_indicator = StatusIndicator()
        self.mode_indicator.set_active(True)
        self.mode_label = QLabel("Following User")
        self.mode_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        self.mode_label.setStyleSheet("color: #00ff88;")
        mode_layout.addWidget(self.mode_indicator)
        mode_layout.addWidget(self.mode_label)
        mode_layout.addStretch()
        layout.addLayout(mode_layout)
        
        # Distance indicator
        dist_layout = QHBoxLayout()
        dist_icon = QLabel("📏")
        dist_icon.setFont(QFont("Segoe UI", 16))
        self.distance_label = QLabel("Distance: 1.2m")
        self.distance_label.setFont(QFont("Segoe UI", 11))
        dist_layout.addWidget(dist_icon)
        dist_layout.addWidget(self.distance_label)
        dist_layout.addStretch()
        layout.addLayout(dist_layout)
        
        # Battery indicator
        batt_layout = QHBoxLayout()
        batt_icon = QLabel("🔋")
        batt_icon.setFont(QFont("Segoe UI", 16))
        self.battery_label = QLabel("Battery: 85%")
        self.battery_label.setFont(QFont("Segoe UI", 11))
        self.battery_label.setStyleSheet("color: #00ff88;")
        batt_layout.addWidget(batt_icon)
        batt_layout.addWidget(self.battery_label)
        batt_layout.addStretch()
        layout.addLayout(batt_layout)
        
        # Speed indicator
        speed_layout = QHBoxLayout()
        speed_icon = QLabel("⚡")
        speed_icon.setFont(QFont("Segoe UI", 16))
        self.speed_label = QLabel("Speed: 0.5 m/s")
        self.speed_label.setFont(QFont("Segoe UI", 11))
        speed_layout.addWidget(speed_icon)
        speed_layout.addWidget(self.speed_label)
        speed_layout.addStretch()
        layout.addLayout(speed_layout)
        
        layout.addStretch()
    
    def _start_simulation(self):
        """Start simulating robot status updates."""
        self.timer = QTimer()
        self.timer.timeout.connect(self._update_status)
        self.timer.start(1000)
    
    def _update_status(self):
        """Update robot status with simulated values."""
        distance = round(random.uniform(0.8, 2.0), 1)
        speed = round(random.uniform(0.3, 0.8), 1)
        
        self.distance_label.setText(f"Distance: {distance}m")
        self.speed_label.setText(f"Speed: {speed} m/s")


class MainWindow(QMainWindow):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🛒 Smart Follow-Me Shopping Cart")
        self.setMinimumSize(1000, 700)
        self._setup_ui()
        self._apply_dark_theme()
    
    def _setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        
        main_layout = QHBoxLayout(central)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Left panel - Detection & Robot Status
        left_panel = QVBoxLayout()
        left_panel.setSpacing(15)
        
        # Header
        header = QLabel("🛒 Smart Shopping Cart")
        header.setFont(QFont("Segoe UI", 24, QFont.Bold))
        header.setAlignment(Qt.AlignCenter)
        left_panel.addWidget(header)
        
        # Time display
        self.time_label = QLabel()
        self.time_label.setFont(QFont("Segoe UI", 11))
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setStyleSheet("color: #888888;")
        left_panel.addWidget(self.time_label)
        self._update_time()
        
        # Start time update timer
        self.time_timer = QTimer()
        self.time_timer.timeout.connect(self._update_time)
        self.time_timer.start(1000)
        
        # Item detection widget
        self.detection_widget = ItemDetectionWidget()
        left_panel.addWidget(self.detection_widget)
        
        # Robot status widget
        self.robot_status = FollowStatusWidget()
        left_panel.addWidget(self.robot_status)
        
        left_panel.addStretch()
        
        # Right panel - Cart Summary
        self.cart_widget = CartSummaryWidget()
        self.cart_widget.setMinimumWidth(400)
        
        # Connect detection to cart
        self.detection_widget.item_detected.connect(self.cart_widget.add_item)
        
        # Add panels to main layout
        left_container = QWidget()
        left_container.setLayout(left_panel)
        left_container.setMinimumWidth(450)
        
        main_layout.addWidget(left_container)
        main_layout.addWidget(self.cart_widget)
        
        # Status bar
        self.statusBar().showMessage("Ready - Waiting for items...")
        self.statusBar().setStyleSheet("""
            QStatusBar {
                background-color: #2d2d2d;
                color: #d4d4d4;
                border-top: 1px solid #3c3c3c;
            }
        """)
    
    def _update_time(self):
        """Update time display."""
        now = datetime.now()
        self.time_label.setText(now.strftime("%A, %B %d, %Y  •  %I:%M:%S %p"))
    
    def _apply_dark_theme(self):
        """Apply dark theme to application."""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1a1a1a;
            }
            QWidget {
                color: #d4d4d4;
            }
            QGroupBox {
                font-size: 14px;
                font-weight: bold;
                border: 1px solid #3c3c3c;
                border-radius: 8px;
                margin-top: 12px;
                padding-top: 10px;
                background-color: #252525;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 15px;
                padding: 0 5px;
            }
            QLabel {
                color: #d4d4d4;
            }
        """)
    
    def closeEvent(self, event):
        """Clean up on close."""
        self.time_timer.stop()
        self.robot_status.timer.stop()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    # Set dark palette
    palette = QPalette()
    palette.setColor(QPalette.Window, QColor(26, 26, 26))
    palette.setColor(QPalette.WindowText, QColor(212, 212, 212))
    palette.setColor(QPalette.Base, QColor(30, 30, 30))
    palette.setColor(QPalette.AlternateBase, QColor(45, 45, 45))
    palette.setColor(QPalette.ToolTipBase, QColor(212, 212, 212))
    palette.setColor(QPalette.ToolTipText, QColor(212, 212, 212))
    palette.setColor(QPalette.Text, QColor(212, 212, 212))
    palette.setColor(QPalette.Button, QColor(45, 45, 45))
    palette.setColor(QPalette.ButtonText, QColor(212, 212, 212))
    palette.setColor(QPalette.BrightText, QColor(255, 255, 255))
    palette.setColor(QPalette.Highlight, QColor(42, 130, 218))
    palette.setColor(QPalette.HighlightedText, QColor(255, 255, 255))
    app.setPalette(palette)
    
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
