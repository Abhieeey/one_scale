import streamlit as st
import pandas as pd
import sqlite3
import uuid
from datetime import datetime, date, timedelta
from pathlib import Path

# ============================================================
# ONE SCALE PRO - GROCERY STORE MANAGEMENT SYSTEM
# Single-file Streamlit + SQLite application
# ============================================================

st.set_page_config(
    page_title="One Scale Pro | Grocery Management",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

DB = Path(__file__).with_name("one_scale.db")
CURRENCY = "₹"

# --------------------------- DATABASE ---------------------------

def connect():
    conn = sqlite3.connect(DB, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def read_df(query, params=()):
    with connect() as conn:
        return pd.read_sql_query(query, conn, params=params)


def money(value):
    try:
        return f"{CURRENCY}{float(value or 0):,.2f}"
    except (TypeError, ValueError):
        return f"{CURRENCY}0.00"


def make_reference(prefix):
    return f"{prefix}-{datetime.now():%Y%m%d%H%M%S}-{uuid.uuid4().hex[:4].upper()}"


# --------------------------- PRODUCT SEED DATA ---------------------------

# Original 30 products + 34 additional products = 64 products.
DEMO_PRODUCTS = [
    ("SKU001","890001","Banana","Fruits & Vegetables","kg",28,40,35),
    ("SKU002","890002","Apple","Fruits & Vegetables","kg",90,120,24),
    ("SKU003","890003","Orange","Fruits & Vegetables","kg",55,75,25),
    ("SKU004","890004","Mango","Fruits & Vegetables","kg",50,70,30),
    ("SKU005","890005","Potato","Fruits & Vegetables","kg",22,32,50),
    ("SKU006","890006","Tomato","Fruits & Vegetables","kg",25,38,28),
    ("SKU007","890007","Onion","Fruits & Vegetables","kg",25,35,50),
    ("SKU008","890008","Carrot","Fruits & Vegetables","kg",30,45,20),
    ("SKU009","890009","Milk","Dairy & Eggs","packet",24,30,40),
    ("SKU010","890010","Butter","Dairy & Eggs","packet",45,60,20),
    ("SKU011","890011","Cheese","Dairy & Eggs","packet",70,90,15),
    ("SKU012","890012","Curd","Dairy & Eggs","packet",25,35,25),
    ("SKU013","890013","Eggs","Dairy & Eggs","box",62,78,15),
    ("SKU014","890014","Bread","Bakery","packet",32,45,18),
    ("SKU015","890015","Rice","Staples","kg",48,62,45),
    ("SKU016","890016","Wheat Flour","Staples","kg",35,45,40),
    ("SKU017","890017","Maida","Staples","kg",30,40,35),
    ("SKU018","890018","Sugar","Staples","kg",35,44,30),
    ("SKU019","890019","Salt","Staples","packet",15,20,50),
    ("SKU020","890020","Cooking Oil","Staples","litre",125,145,22),
    ("SKU021","890021","Tea Powder","Beverages","packet",100,125,20),
    ("SKU022","890022","Coffee","Beverages","packet",120,150,15),
    ("SKU023","890023","Orange Juice","Beverages","bottle",48,65,20),
    ("SKU024","890024","Chips","Snacks","packet",12,20,60),
    ("SKU025","890025","Biscuits","Snacks","packet",15,20,45),
    ("SKU026","890026","Noodles","Snacks","packet",10,15,60),
    ("SKU027","890027","Chocolate","Snacks","piece",20,30,30),
    ("SKU028","890028","Bath Soap","Personal Care","piece",25,35,30),
    ("SKU029","890029","Shampoo","Personal Care","bottle",80,100,20),
    ("SKU030","890030","Detergent","Household","packet",60,80,25),

    ("SKU031","890031","Green Chilli","Fruits & Vegetables","kg",35,50,25),
    ("SKU032","890032","Cucumber","Fruits & Vegetables","kg",25,40,30),
    ("SKU033","890033","Cabbage","Fruits & Vegetables","kg",25,40,20),
    ("SKU034","890034","Cauliflower","Fruits & Vegetables","kg",35,55,20),
    ("SKU035","890035","Beans","Fruits & Vegetables","kg",40,60,25),
    ("SKU036","890036","Grapes","Fruits & Vegetables","kg",70,100,20),
    ("SKU037","890037","Pineapple","Fruits & Vegetables","piece",35,55,15),
    ("SKU038","890038","Watermelon","Fruits & Vegetables","kg",20,35,20),
    ("SKU039","890039","Ghee","Dairy & Eggs","packet",120,150,20),
    ("SKU040","890040","Paneer","Dairy & Eggs","packet",80,110,15),
    ("SKU041","890041","Fresh Cream","Dairy & Eggs","packet",45,60,20),
    ("SKU042","890042","Yogurt","Dairy & Eggs","cup",20,30,25),
    ("SKU043","890043","Burger Bun","Bakery","packet",25,35,20),
    ("SKU044","890044","Cake","Bakery","piece",80,110,10),
    ("SKU045","890045","Rusk","Bakery","packet",30,45,25),
    ("SKU046","890046","Basmati Rice","Staples","kg",75,95,40),
    ("SKU047","890047","Toor Dal","Staples","kg",110,140,30),
    ("SKU048","890048","Moong Dal","Staples","kg",95,120,25),
    ("SKU049","890049","Chana Dal","Staples","kg",80,105,25),
    ("SKU050","890050","Black Pepper","Staples","packet",40,55,20),
    ("SKU051","890051","Soft Drink","Beverages","bottle",30,40,30),
    ("SKU052","890052","Mineral Water","Beverages","bottle",12,20,50),
    ("SKU053","890053","Green Tea","Beverages","packet",90,120,15),
    ("SKU054","890054","Popcorn","Snacks","packet",20,30,25),
    ("SKU055","890055","Peanuts","Snacks","packet",35,50,30),
    ("SKU056","890056","Mixture","Snacks","packet",40,55,20),
    ("SKU057","890057","Candy","Snacks","piece",1,2,100),
    ("SKU058","890058","Toothpaste","Personal Care","piece",45,60,25),
    ("SKU059","890059","Hair Oil","Personal Care","bottle",65,85,20),
    ("SKU060","890060","Hand Wash","Personal Care","bottle",55,75,20),
    ("SKU061","890061","Dishwash Liquid","Household","bottle",50,70,20),
    ("SKU062","890062","Floor Cleaner","Household","bottle",90,120,15),
    ("SKU063","890063","Tissue Paper","Household","packet",25,35,30),
    ("SKU064","890064","Garbage Bags","Household","packet",30,45,20),
]

# These are example/demo supplier records. Replace the contact details
# with real supplier information before using the app for business.
DEMO_SUPPLIERS = [
    ("Kerala Fresh Traders","9876543210","fresh@example.com","Kannur, Kerala"),
    ("Malabar Wholesale Mart","9876543211","malabar@example.com","Taliparamba, Kerala"),
    ("Green Valley Foods","9876543212","green@example.com","Kozhikode, Kerala"),
    ("Daily Dairy Suppliers","9876543213","dairy@example.com","Kannur, Kerala"),
    ("Golden Grain Distributors","9876543214","grain@example.com","Kochi, Kerala"),
    ("Fresh Basket Distributors","9876543215","basket@example.com","Payyannur, Kerala"),
    ("Malabar Bakery Supply","9876543216","bakery@example.com","Kannur, Kerala"),
    ("Prime Beverage Agency","9876543217","prime@example.com","Kozhikode, Kerala"),
    ("Smart Household Products","9876543218","smart@example.com","Kannur, Kerala"),
    ("Daily Needs Wholesale","9876543219","daily@example.com","Taliparamba, Kerala"),
]


def initialize_database():
    with connect() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS products(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sku TEXT UNIQUE NOT NULL,
            barcode TEXT UNIQUE,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            unit TEXT NOT NULL,
            cost_price REAL NOT NULL DEFAULT 0,
            selling_price REAL NOT NULL DEFAULT 0,
            stock INTEGER NOT NULL DEFAULT 0,
            reorder_level INTEGER NOT NULL DEFAULT 10,
            active INTEGER NOT NULL DEFAULT 1,
            created_at TEXT
        );

        CREATE TABLE IF NOT EXISTS suppliers(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            address TEXT,
            created_at TEXT
        );

        CREATE TABLE IF NOT EXISTS sales(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            invoice_no TEXT UNIQUE,
            customer_name TEXT,
            customer_phone TEXT,
            subtotal REAL,
            discount REAL,
            tax_rate REAL,
            tax_amount REAL,
            grand_total REAL,
            payment_method TEXT,
            created_at TEXT
        );

        CREATE TABLE IF NOT EXISTS sale_items(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sale_id INTEGER,
            product_id INTEGER,
            product_name TEXT,
            sku TEXT,
            quantity INTEGER,
            unit_price REAL,
            cost_price REAL NOT NULL DEFAULT 0,
            line_total REAL,
            FOREIGN KEY(sale_id) REFERENCES sales(id),
            FOREIGN KEY(product_id) REFERENCES products(id)
        );

        CREATE TABLE IF NOT EXISTS purchases(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            purchase_no TEXT UNIQUE,
            supplier_id INTEGER,
            total_amount REAL,
            payment_status TEXT,
            created_at TEXT,
            FOREIGN KEY(supplier_id) REFERENCES suppliers(id)
        );

        CREATE TABLE IF NOT EXISTS purchase_items(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            purchase_id INTEGER,
            product_id INTEGER,
            product_name TEXT,
            quantity INTEGER,
            cost_price REAL,
            line_total REAL,
            FOREIGN KEY(purchase_id) REFERENCES purchases(id),
            FOREIGN KEY(product_id) REFERENCES products(id)
        );

        CREATE TABLE IF NOT EXISTS expenses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            expense_date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            amount REAL NOT NULL CHECK(amount >= 0),
            payment_method TEXT,
            created_at TEXT
        );

        CREATE INDEX IF NOT EXISTS idx_sales_date ON sales(created_at);
        CREATE INDEX IF NOT EXISTS idx_purchase_date ON purchases(created_at);
        CREATE INDEX IF NOT EXISTS idx_expense_date ON expenses(expense_date);
        """)

        # Migration for databases created using an older version.
        columns = {
            row["name"]
            for row in conn.execute("PRAGMA table_info(sale_items)")
        }
        if "cost_price" not in columns:
            conn.execute(
                "ALTER TABLE sale_items ADD COLUMN cost_price REAL NOT NULL DEFAULT 0"
            )

        # Insert demo products only when their SKU does not already exist.
        for item in DEMO_PRODUCTS:
            conn.execute("""
                INSERT OR IGNORE INTO products
                (sku,barcode,name,category,unit,cost_price,selling_price,
                 stock,reorder_level,created_at)
                VALUES(?,?,?,?,?,?,?,?,10,?)
            """, (*item, datetime.now().isoformat()))

        # Add sample suppliers once; do not duplicate them on every app run.
        for supplier in DEMO_SUPPLIERS:
            conn.execute("""
                INSERT INTO suppliers(name,phone,email,address,created_at)
                SELECT ?,?,?,?,?
                WHERE NOT EXISTS (
                    SELECT 1 FROM suppliers WHERE name=?
                )
            """, (*supplier, datetime.now().isoformat(), supplier[0]))


initialize_database()

# --------------------------- GENERAL HELPERS ---------------------------

def get_products(active_only=True):
    sql = "SELECT * FROM products"
    if active_only:
        sql += " WHERE active=1"
    return read_df(sql + " ORDER BY name")


def get_suppliers():
    return read_df("SELECT * FROM suppliers ORDER BY name")


def get_sales():
    return read_df("SELECT * FROM sales ORDER BY id DESC")


def get_purchases():
    return read_df("""
        SELECT p.*, s.name AS supplier_name
        FROM purchases p
        LEFT JOIN suppliers s ON p.supplier_id=s.id
        ORDER BY p.id DESC
    """)


def add_supplier(name, phone, email, address):
    with connect() as conn:
        conn.execute("""
            INSERT INTO suppliers(name,phone,email,address,created_at)
            VALUES(?,?,?,?,?)
        """, (name, phone, email, address, datetime.now().isoformat()))


def add_product(data):
    with connect() as conn:
        conn.execute("""
            INSERT INTO products
            (sku,barcode,name,category,unit,cost_price,selling_price,
             stock,reorder_level,created_at)
            VALUES(?,?,?,?,?,?,?,?,?,?)
        """, (*data, datetime.now().isoformat()))


# --------------------------- PURCHASE PROCESS ---------------------------

def complete_purchase(supplier_id, items, payment_status):
    if not items:
        raise ValueError("Add at least one item to the purchase.")

    purchase_no = make_reference("PUR")

    with connect() as conn:
        checked = []
        total = 0.0

        for item in items:
            product = conn.execute(
                "SELECT * FROM products WHERE id=? AND active=1",
                (item["id"],)
            ).fetchone()

            if product is None:
                raise ValueError("A selected product is unavailable.")

            qty = int(item["quantity"])
            cost = float(item["cost"])

            if qty < 1 or cost < 0:
                raise ValueError("Purchase quantity or cost is invalid.")

            line_total = qty * cost
            total += line_total
            checked.append((product, qty, cost, line_total))

        cursor = conn.execute("""
            INSERT INTO purchases
            (purchase_no,supplier_id,total_amount,payment_status,created_at)
            VALUES(?,?,?,?,?)
        """, (
            purchase_no, supplier_id, total, payment_status,
            datetime.now().isoformat()
        ))
        purchase_id = cursor.lastrowid

        for product, qty, cost, line_total in checked:
            conn.execute("""
                INSERT INTO purchase_items
                (purchase_id,product_id,product_name,quantity,cost_price,line_total)
                VALUES(?,?,?,?,?,?)
            """, (
                purchase_id, product["id"], product["name"],
                qty, cost, line_total
            ))
            conn.execute("""
                UPDATE products
                SET stock=stock+?, cost_price=?
                WHERE id=?
            """, (qty, cost, product["id"]))

    return purchase_no, total


# --------------------------- SALES PROCESS ---------------------------

def complete_sale(cart, customer, phone, discount, tax_rate, payment):
    if not cart:
        raise ValueError("The shopping cart is empty.")

    invoice = make_reference("INV")

    with connect() as conn:
        checked = {}
        subtotal = 0.0

        for product_id, quantity in cart.items():
            product = conn.execute(
                "SELECT * FROM products WHERE id=? AND active=1",
                (product_id,)
            ).fetchone()

            if product is None:
                raise ValueError("A selected product is unavailable.")

            quantity = int(quantity)
            if quantity < 1 or quantity > product["stock"]:
                raise ValueError(f"Insufficient stock for {product['name']}.")

            checked[product_id] = product
            subtotal += float(product["selling_price"]) * quantity

        discount = float(discount)
        tax_rate = float(tax_rate)

        if discount < 0 or discount > subtotal:
            raise ValueError("Discount must be between zero and the subtotal.")
        if not 0 <= tax_rate <= 28:
            raise ValueError("GST rate must be between 0% and 28%.")

        taxable = subtotal - discount
        tax_amount = taxable * tax_rate / 100
        grand_total = taxable + tax_amount

        cursor = conn.execute("""
            INSERT INTO sales
            (invoice_no,customer_name,customer_phone,subtotal,discount,
             tax_rate,tax_amount,grand_total,payment_method,created_at)
            VALUES(?,?,?,?,?,?,?,?,?,?)
        """, (
            invoice, customer.strip() or "Walk-in Customer", phone.strip(),
            subtotal, discount, tax_rate, tax_amount, grand_total,
            payment, datetime.now().isoformat()
        ))
        sale_id = cursor.lastrowid

        for product_id, quantity in cart.items():
            product = checked[product_id]
            price = float(product["selling_price"])
            cost = float(product["cost_price"])

            conn.execute("""
                INSERT INTO sale_items
                (sale_id,product_id,product_name,sku,quantity,unit_price,
                 cost_price,line_total)
                VALUES(?,?,?,?,?,?,?,?)
            """, (
                sale_id, product_id, product["name"], product["sku"],
                quantity, price, cost, price * quantity
            ))

            conn.execute(
                "UPDATE products SET stock=stock-? WHERE id=?",
                (quantity, product_id)
            )

    return invoice, grand_total


# --------------------------- EXPENSE PROCESS ---------------------------

def add_expense(expense_date, category, description, amount, payment_method):
    with connect() as conn:
        conn.execute("""
            INSERT INTO expenses
            (expense_date,category,description,amount,payment_method,created_at)
            VALUES(?,?,?,?,?,?)
        """, (
            expense_date.isoformat(), category, description,
            float(amount), payment_method, datetime.now().isoformat()
        ))


# --------------------------- UI HELPERS ---------------------------

def page_header(title, subtitle):
    st.markdown(
        f'<div class="page-title">{title}</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div class="page-subtitle">{subtitle}</div>',
        unsafe_allow_html=True
    )


def metric_card(col, label, value, note=""):
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """, unsafe_allow_html=True)


# --------------------------- DESIGN ---------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] {font-family:Inter,sans-serif;}
.stApp {background:#f4f7fb;}
[data-testid="stSidebar"] {background:#101b2d;}
[data-testid="stSidebar"] * {color:#edf4ff;}
.brand {font-size:28px;font-weight:800;letter-spacing:-1px;padding-top:8px;}
.page-title {font-size:31px;font-weight:800;color:#142238;letter-spacing:-1px;}
.page-subtitle {color:#8491a3;margin:4px 0 24px 0;}
.metric-card {background:white;padding:20px;border-radius:15px;border:1px solid #e5ebf3;
box-shadow:0 4px 15px rgba(0,0,0,.035);min-height:122px;}
.metric-label {color:#8491a3;font-size:11px;font-weight:700;letter-spacing:.5px;}
.metric-value {font-size:25px;font-weight:800;color:#142238;margin-top:10px;}
.metric-note {color:#9aa5b3;font-size:11px;margin-top:4px;}
.product-card {background:white;padding:15px;border:1px solid #e5ebf3;
border-radius:13px;margin-bottom:8px;min-height:128px;}
.product-name {font-size:15px;font-weight:700;color:#142238;}
.product-price {color:#1765e8;font-weight:800;font-size:18px;margin-top:8px;}
div.stButton>button {border-radius:9px;font-weight:650;min-height:38px;}
div.stButton>button[kind="primary"] {background:#1765e8;border-color:#1765e8;}
[data-testid="stMetric"] {background:white;padding:14px;border-radius:12px;border:1px solid #e5ebf3;}
</style>
""", unsafe_allow_html=True)


# --------------------------- SESSION STATE ---------------------------

defaults = {
    "page": "Dashboard",
    "cart": {},
    "purchase_cart": {},
    "last_invoice": None,
    "last_purchase": None,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------- SIDEBAR ---------------------------

pages = [
    ("🏠", "Dashboard"),
    ("🧾", "Billing & POS"),
    ("🛒", "Purchase Management"),
    ("🏭", "Suppliers"),
    ("📦", "Inventory"),
    ("➕", "Add Product"),
    ("📈", "Sales Reports"),
    ("💹", "Profit & Loss"),
]

with st.sidebar:
    st.markdown('<div class="brand">🔵 One Scale</div>', unsafe_allow_html=True)
    st.caption("GROCERY STORE MANAGEMENT • PRO")
    st.divider()

    for icon, name in pages:
        if st.button(
            f"{icon}  {name}",
            key=f"nav_{name}",
            use_container_width=True,
            type="primary" if st.session_state.page == name else "secondary",
        ):
            st.session_state.page = name
            st.rerun()

    st.divider()
    st.success("Database connected")
    st.caption(f"Today: {date.today():%d %b %Y}")

page = st.session_state.page


# ============================================================
# DASHBOARD
# ============================================================

if page == "Dashboard":
    page_header("Dashboard", "A live overview of your grocery store performance.")

    products = get_products()
    sales = get_sales()
    purchases = get_purchases()

    today_text = date.today().isoformat()
    today_sales = (
        sales[sales["created_at"].str[:10] == today_text]
        if not sales.empty else sales
    )

    revenue = float(today_sales["grand_total"].sum()) if not today_sales.empty else 0
    stock_units = int(products["stock"].sum()) if not products.empty else 0
    low_count = int((products["stock"] <= products["reorder_level"]).sum()) if not products.empty else 0

    c1, c2, c3, c4 = st.columns(4)
    metric_card(c1, "TODAY'S REVENUE", money(revenue), f"{len(today_sales)} invoices today")
    metric_card(c2, "ACTIVE PRODUCTS", f"{len(products):,}", "Products available for sale")
    metric_card(c3, "STOCK UNITS", f"{stock_units:,}", "Total units in inventory")
    metric_card(c4, "LOW STOCK ITEMS", f"{low_count:,}", "At or below reorder level")

    st.write("")
    left, right = st.columns([1.55, 1])

    with left:
        st.subheader("Revenue trend")
        if not sales.empty:
            chart = sales.copy()
            chart["date"] = pd.to_datetime(chart["created_at"]).dt.date
            daily = chart.groupby("date")["grand_total"].sum().tail(14)
            st.area_chart(daily, use_container_width=True)
        else:
            st.info("Your sales trend will appear after the first checkout.")

    with right:
        st.subheader("Inventory alerts")
        low = products[products["stock"] <= products["reorder_level"]]
        if low.empty:
            st.success("All products have sufficient stock.")
        else:
            for _, item in low.head(12).iterrows():
                st.warning(f"{item['name']} — {item['stock']} {item['unit']} remaining")
            if len(low) > 12:
                st.caption(f"And {len(low)-12} more low-stock products.")

    st.subheader("Recent transactions")
    if not sales.empty:
        st.dataframe(
            sales[["invoice_no", "customer_name", "grand_total",
                   "payment_method", "created_at"]].head(8),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No sales transactions have been recorded yet.")


# ============================================================
# BILLING & POS
# ============================================================

elif page == "Billing & POS":
    page_header("Billing & POS", "Search the catalogue, build a cart and create an invoice.")

    products = get_products()
    left, right = st.columns([1.45, 1])

    with left:
        st.subheader("Product catalogue")
        search = st.text_input("Search by product, SKU or barcode", key="pos_search")
        categories = ["All"] + sorted(products["category"].dropna().unique().tolist())
        category = st.selectbox("Filter category", categories, key="pos_category")

        filtered = products.copy()
        if search:
            mask = (
                filtered["name"].str.contains(search, case=False, na=False)
                | filtered["sku"].str.contains(search, case=False, na=False)
                | filtered["barcode"].fillna("").str.contains(search, case=False, na=False)
            )
            filtered = filtered[mask]

        if category != "All":
            filtered = filtered[filtered["category"] == category]

        if filtered.empty:
            st.info("No products match your search.")
        else:
            cols = st.columns(3)
            for index, (_, item) in enumerate(filtered.iterrows()):
                with cols[index % 3]:
                    st.markdown(f"""
                    <div class="product-card">
                        <div class="product-name">🛍️ {item['name']}</div>
                        <div style="color:#8491a3;font-size:11px">{item['category']} • {item['sku']}</div>
                        <div style="color:#8491a3;font-size:11px">Stock: {item['stock']} {item['unit']}</div>
                        <div class="product-price">{money(item['selling_price'])}</div>
                    </div>
                    """, unsafe_allow_html=True)

                    if st.button(
                        "＋ Add to cart",
                        key=f"pos_add_{item['id']}",
                        disabled=int(item["stock"]) <= 0,
                        use_container_width=True
                    ):
                        pid = int(item["id"])
                        current = st.session_state.cart.get(pid, 0)
                        if current < int(item["stock"]):
                            st.session_state.cart[pid] = current + 1
                        st.rerun()

    with right:
        st.subheader("🧾 Current sale")
        customer = st.text_input("Customer name", key="pos_customer")
        phone = st.text_input("Customer phone", key="pos_phone")

        subtotal = 0.0
        cart_products = {
            int(row["id"]): row for _, row in products.iterrows()
        }

        for pid, qty in list(st.session_state.cart.items()):
            item = cart_products.get(int(pid))
            if item is None:
                continue

            line = float(item["selling_price"]) * qty
            subtotal += line

            with st.container(border=True):
                st.write(f"**{item['name']}**")
                st.caption(f"{money(item['selling_price'])} × {qty} = {money(line)}")
                a, b, c = st.columns(3)

                if a.button("−", key=f"cart_minus_{pid}"):
                    if qty <= 1:
                        st.session_state.cart.pop(pid, None)
                    else:
                        st.session_state.cart[pid] -= 1
                    st.rerun()

                b.write(f"Qty: {qty}")

                if c.button("+", key=f"cart_plus_{pid}"):
                    if qty < int(item["stock"]):
                        st.session_state.cart[pid] += 1
                    else:
                        st.warning("Available stock limit reached.")
                    st.rerun()

                if st.button("Remove item", key=f"cart_remove_{pid}"):
                    st.session_state.cart.pop(pid, None)
                    st.rerun()

        if st.session_state.cart:
            st.divider()
            discount = st.number_input(
                "Discount (₹)", min_value=0.0, max_value=float(subtotal),
                value=0.0, step=1.0, key="pos_discount"
            )
            tax_rate = st.number_input(
                "GST (%)", min_value=0.0, max_value=28.0,
                value=0.0, step=0.5, key="pos_gst"
            )

            tax = (subtotal - discount) * tax_rate / 100
            total = subtotal - discount + tax
            payment = st.selectbox("Payment method", ["Cash", "UPI", "Card", "Other"])

            st.write(f"Subtotal: {money(subtotal)}")
            st.write(f"Discount: {money(discount)}")
            st.write(f"GST: {money(tax)}")
            st.markdown(f"### Total: {money(total)}")

            if st.button("Clear cart", use_container_width=True):
                st.session_state.cart = {}
                st.rerun()

            if st.button("✓ Complete checkout", type="primary", use_container_width=True):
                try:
                    invoice, final_total = complete_sale(
                        st.session_state.cart, customer, phone,
                        discount, tax_rate, payment
                    )
                    st.session_state.last_invoice = invoice
                    st.session_state.cart = {}
                    st.success(f"Invoice created: {invoice} • {money(final_total)}")
                    st.rerun()
                except (ValueError, sqlite3.Error) as error:
                    st.error(str(error))
        else:
            st.info("Your cart is empty. Add products to begin.")

    if st.session_state.last_invoice:
        with st.expander("Latest invoice / receipt", expanded=True):
            with connect() as conn:
                sale = conn.execute(
                    "SELECT * FROM sales WHERE invoice_no=?",
                    (st.session_state.last_invoice,)
                ).fetchone()

                if sale:
                    items = pd.read_sql_query("""
                        SELECT product_name,sku,quantity,unit_price,line_total
                        FROM sale_items WHERE sale_id=?
                    """, conn, params=(sale["id"],))

                    st.write("**ONE SCALE GROCERY STORE**")
                    st.write(f"Invoice: {sale['invoice_no']} | Date: {sale['created_at']}")
                    st.write(f"Customer: {sale['customer_name']}")
                    st.dataframe(items, use_container_width=True, hide_index=True)

                    receipt = (
                        "ONE SCALE GROCERY STORE\n"
                        f"Invoice: {sale['invoice_no']}\n"
                        f"Date: {sale['created_at']}\n"
                        f"Customer: {sale['customer_name']}\n"
                        + "\n".join(
                            f"{r['product_name']} ({r['sku']}) x {r['quantity']} = {money(r['line_total'])}"
                            for _, r in items.iterrows()
                        )
                        + f"\nSubtotal: {money(sale['subtotal'])}"
                        + f"\nDiscount: {money(sale['discount'])}"
                        + f"\nGST: {money(sale['tax_amount'])}"
                        + f"\nTOTAL: {money(sale['grand_total'])}"
                        + f"\nPayment: {sale['payment_method']}"
                    )

                    st.download_button(
                        "Download receipt (.txt)",
                        receipt,
                        file_name=f"{sale['invoice_no']}.txt"
                    )


# ============================================================
# PURCHASE MANAGEMENT
# ============================================================

elif page == "Purchase Management":
    page_header("Purchase Management", "Record supplier purchases and automatically increase stock.")

    suppliers = get_suppliers()
    products = get_products()

    if suppliers.empty:
        st.warning("Register a supplier before recording purchases.")
    elif products.empty:
        st.warning("Add products before recording purchases.")
    else:
        supplier_map = {
            f"{r['name']} — {r['phone'] or 'No phone'}": int(r["id"])
            for _, r in suppliers.iterrows()
        }

        selected_supplier = st.selectbox("Supplier", list(supplier_map.keys()))

        product_map = {
            f"{r['name']} ({r['sku']})": int(r["id"])
            for _, r in products.iterrows()
        }
        selected_product = st.selectbox(
            "Product", list(product_map.keys()), key="purchase_product"
        )

        pid = product_map[selected_product]
        item = products[products["id"] == pid].iloc[0]

        st.info(f"Current stock: {item['stock']} {item['unit']}")

        qty = st.number_input("Quantity received", min_value=1, value=1, step=1)
        cost = st.number_input(
            "Unit purchase cost (₹)", min_value=0.0,
            value=float(item["cost_price"]), step=1.0
        )

        if st.button("＋ Add item to purchase"):
            current = st.session_state.purchase_cart.get(
                pid, {"quantity": 0, "cost": cost}
            )
            current["quantity"] += int(qty)
            current["cost"] = float(cost)
            st.session_state.purchase_cart[pid] = current
            st.rerun()

        st.divider()
        st.subheader("Purchase cart")

        purchase_total = 0.0
        for product_id, row in list(st.session_state.purchase_cart.items()):
            p = products[products["id"] == product_id]
            if p.empty:
                continue
            p = p.iloc[0]
            line = row["quantity"] * row["cost"]
            purchase_total += line

            a, b, c = st.columns([3, 2, 1])
            a.write(f"**{p['name']}**")
            b.write(f"{row['quantity']} × {money(row['cost'])}")

            if c.button("Remove", key=f"purchase_remove_{product_id}"):
                st.session_state.purchase_cart.pop(product_id, None)
                st.rerun()

        st.markdown(f"### Purchase total: {money(purchase_total)}")
        status = st.selectbox(
            "Payment status", ["Paid", "Pending", "Partially Paid"]
        )

        a, b = st.columns(2)

        if a.button("Clear purchase cart", use_container_width=True):
            st.session_state.purchase_cart = {}
            st.rerun()

        if b.button("Complete purchase", type="primary", use_container_width=True):
            try:
                purchase_items = [
                    {
                        "id": product_id,
                        "quantity": row["quantity"],
                        "cost": row["cost"],
                    }
                    for product_id, row in st.session_state.purchase_cart.items()
                ]

                ref, amount = complete_purchase(
                    supplier_map[selected_supplier], purchase_items, status
                )

                st.session_state.purchase_cart = {}
                st.session_state.last_purchase = ref
                st.success(f"Purchase saved: {ref} • {money(amount)}")
                st.rerun()

            except (ValueError, sqlite3.Error) as error:
                st.error(str(error))

        if st.session_state.last_purchase:
            st.caption(f"Latest purchase: {st.session_state.last_purchase}")

    st.divider()
    st.subheader("Purchase history")
    purchases = get_purchases()

    if purchases.empty:
        st.info("No purchases recorded yet.")
    else:
        st.dataframe(purchases, use_container_width=True, hide_index=True)
        st.download_button(
            "Export purchases CSV",
            purchases.to_csv(index=False).encode("utf-8"),
            "purchases.csv",
            "text/csv"
        )


# ============================================================
# SUPPLIER MANAGEMENT
# ============================================================

elif page == "Suppliers":
    page_header("Supplier Management", "Maintain supplier contact information.")

    with st.form("supplier_form", clear_on_submit=True):
        name = st.text_input("Supplier name")
        phone = st.text_input("Phone number")
        email = st.text_input("Email address")
        address = st.text_area("Address")

        submitted = st.form_submit_button("Save supplier", type="primary")

        if submitted:
            if not name.strip():
                st.error("Supplier name is required.")
            else:
                try:
                    add_supplier(
                        name.strip(), phone.strip(),
                        email.strip(), address.strip()
                    )
                    st.success("Supplier added.")
                    st.rerun()
                except sqlite3.Error as error:
                    st.error(str(error))

    st.subheader("Supplier directory")
    suppliers = get_suppliers()

    if suppliers.empty:
        st.info("No suppliers registered.")
    else:
        st.dataframe(
            suppliers.drop(columns=["created_at"], errors="ignore"),
            use_container_width=True,
            hide_index=True
        )
        st.download_button(
            "Export suppliers CSV",
            suppliers.to_csv(index=False).encode("utf-8"),
            "suppliers.csv",
            "text/csv"
        )


# ============================================================
# INVENTORY MANAGEMENT
# ============================================================

elif page == "Inventory":
    page_header("Inventory Management", "Search, review and maintain product stock.")

    products = get_products(active_only=False)
    search = st.text_input("Search by product, SKU or barcode")

    if search:
        products = products[
            products["name"].str.contains(search, case=False, na=False)
            | products["sku"].str.contains(search, case=False, na=False)
            | products["barcode"].fillna("").str.contains(search, case=False, na=False)
        ]

    st.dataframe(products, use_container_width=True, hide_index=True)

    st.download_button(
        "Export inventory CSV",
        products.to_csv(index=False).encode("utf-8"),
        "inventory.csv",
        "text/csv"
    )

    st.divider()
    st.subheader("Edit product")

    all_products = get_products(active_only=False)

    if not all_products.empty:
        options = {
            f"{r['name']} ({r['sku']})": int(r["id"])
            for _, r in all_products.iterrows()
        }

        selected = st.selectbox("Choose product to edit", list(options.keys()))
        pid = options[selected]
        p = all_products[all_products["id"] == pid].iloc[0]

        unit_options = [
            "piece", "kg", "gram", "litre", "packet",
            "bottle", "box", "cup"
        ]
        unit_index = unit_options.index(p["unit"]) if p["unit"] in unit_options else 0

        with st.form("edit_product_form"):
            name = st.text_input("Product name", p["name"])
            category = st.text_input("Category", p["category"])
            unit = st.selectbox("Unit", unit_options, index=unit_index)
            selling = st.number_input(
                "Selling price", min_value=0.0, value=float(p["selling_price"])
            )
            cost = st.number_input(
                "Cost price", min_value=0.0, value=float(p["cost_price"])
            )
            stock = st.number_input(
                "Stock quantity", min_value=0, value=int(p["stock"])
            )
            reorder = st.number_input(
                "Reorder level", min_value=0, value=int(p["reorder_level"])
            )
            active = st.checkbox(
                "Active / available for billing", value=bool(p["active"])
            )

            save = st.form_submit_button("Save changes", type="primary")

            if save:
                if not name.strip() or not category.strip():
                    st.error("Product name and category are required.")
                else:
                    with connect() as conn:
                        conn.execute("""
                            UPDATE products
                            SET name=?,category=?,unit=?,selling_price=?,
                                cost_price=?,stock=?,reorder_level=?,active=?
                            WHERE id=?
                        """, (
                            name.strip(), category.strip(), unit,
                            selling, cost, int(stock), int(reorder),
                            int(active), pid
                        ))

                    st.success("Product updated.")
                    st.rerun()


# ============================================================
# ADD PRODUCT
# ============================================================

elif page == "Add Product":
    page_header("Add New Product", "Add a product to your store catalogue.")

    with st.form("add_product_form", clear_on_submit=True):
        c1, c2 = st.columns(2)

        with c1:
            name = st.text_input("Product name")
            sku = st.text_input("SKU / product code")
            barcode = st.text_input("Barcode (optional)")
            category = st.selectbox("Category", [
                "Fruits & Vegetables", "Dairy & Eggs", "Bakery",
                "Staples", "Beverages", "Snacks", "Household",
                "Personal Care", "Other"
            ])

        with c2:
            unit = st.selectbox(
                "Unit",
                ["piece", "kg", "gram", "litre", "packet", "bottle", "box", "cup"]
            )
            cost = st.number_input("Cost price (₹)", min_value=0.0, value=0.0)
            selling = st.number_input("Selling price (₹)", min_value=0.0, value=1.0)
            stock = st.number_input("Opening stock", min_value=0, value=0)
            reorder = st.number_input("Reorder level", min_value=0, value=10)

        submit = st.form_submit_button("Save product", type="primary")

        if submit:
            if not name.strip() or not sku.strip():
                st.error("Product name and SKU are required.")
            elif selling < cost:
                st.error("Selling price is below cost price. Check the pricing before saving.")
            else:
                try:
                    add_product((
                        sku.strip().upper(),
                        barcode.strip() or None,
                        name.strip(),
                        category,
                        unit,
                        float(cost),
                        float(selling),
                        int(stock),
                        int(reorder),
                    ))
                    st.success("Product added successfully.")
                    st.rerun()
                except sqlite3.IntegrityError:
                    st.error("That SKU or barcode already exists.")


# ============================================================
# SALES REPORTS
# ============================================================

elif page == "Sales Reports":
    page_header("Sales Reports", "Analyse revenue and review invoices for a selected period.")

    sales = get_sales()

    if sales.empty:
        st.info("No sales records yet.")
    else:
        c1, c2 = st.columns(2)
        start = c1.date_input(
            "From date", date.today() - timedelta(days=30), key="sales_start"
        )
        end = c2.date_input("To date", date.today(), key="sales_end")

        if start > end:
            st.error("Start date must be on or before end date.")
        else:
            sales["sale_date"] = sales["created_at"].str[:10]
            filtered = sales[
                (sales["sale_date"] >= start.isoformat())
                & (sales["sale_date"] <= end.isoformat())
            ].copy()

            revenue = float(filtered["grand_total"].sum()) if not filtered.empty else 0
            count = len(filtered)
            average = revenue / count if count else 0

            a, b, c = st.columns(3)
            a.metric("Revenue", money(revenue))
            b.metric("Invoices", f"{count:,}")
            c.metric("Average invoice", money(average))

            st.subheader("Revenue by day")

            if not filtered.empty:
                filtered["day"] = pd.to_datetime(filtered["created_at"]).dt.date
                st.line_chart(filtered.groupby("day")["grand_total"].sum())
            else:
                st.info("No invoices in this date range.")

            st.subheader("Invoice history")
            report = filtered.drop(columns=["sale_date"], errors="ignore")
            st.dataframe(report, use_container_width=True, hide_index=True)

            st.download_button(
                "Download sales report CSV",
                report.to_csv(index=False).encode("utf-8"),
                "sales_report.csv",
                "text/csv"
            )


# ============================================================
# PROFIT & LOSS
# ============================================================

elif page == "Profit & Loss":
    page_header("Profit & Loss", "Review sales, cost of goods sold and recorded operating expenses.")

    c1, c2 = st.columns(2)
    start = c1.date_input(
        "Report from", date.today().replace(day=1), key="pl_start"
    )
    end = c2.date_input("Report to", date.today(), key="pl_end")

    if start > end:
        st.error("The start date must be on or before the end date.")
    else:
        start_text = start.isoformat()
        end_text = end.isoformat()

        sales_period = read_df("""
            SELECT id,invoice_no,grand_total,discount,tax_amount,created_at
            FROM sales
            WHERE substr(created_at,1,10) BETWEEN ? AND ?
        """, (start_text, end_text))

        item_period = read_df("""
            SELECT si.quantity,si.unit_price,si.cost_price,si.line_total,s.created_at
            FROM sale_items si
            JOIN sales s ON s.id=si.sale_id
            WHERE substr(s.created_at,1,10) BETWEEN ? AND ?
        """, (start_text, end_text))

        purchases_period = read_df("""
            SELECT total_amount FROM purchases
            WHERE substr(created_at,1,10) BETWEEN ? AND ?
        """, (start_text, end_text))

        expenses = read_df("""
            SELECT * FROM expenses
            WHERE expense_date BETWEEN ? AND ?
            ORDER BY expense_date DESC,id DESC
        """, (start_text, end_text))

        revenue = (
            float(sales_period["grand_total"].sum())
            if not sales_period.empty else 0.0
        )
        cogs = (
            float((item_period["cost_price"] * item_period["quantity"]).sum())
            if not item_period.empty else 0.0
        )
        gross_profit = revenue - cogs
        operating_expenses = (
            float(expenses["amount"].sum()) if not expenses.empty else 0.0
        )
        net_profit = gross_profit - operating_expenses
        purchase_spend = (
            float(purchases_period["total_amount"].sum())
            if not purchases_period.empty else 0.0
        )

        st.caption(
            "COGS uses the cost price saved when each sale was made. "
            "Purchases are shown separately and are not subtracted again "
            "from profit, to avoid double-counting inventory costs."
        )

        a, b, c, d = st.columns(4)
        a.metric("Sales revenue", money(revenue))
        b.metric("Cost of goods sold", money(cogs))
        c.metric("Gross profit", money(gross_profit))
        d.metric("Net profit", money(net_profit))

        st.divider()
        e, f = st.columns(2)
        e.metric("Operating expenses", money(operating_expenses))
        f.metric("Purchases recorded", money(purchase_spend))

        st.subheader("Record operating expense")

        with st.form("expense_form", clear_on_submit=True):
            x1, x2 = st.columns(2)

            with x1:
                expense_date = st.date_input("Expense date", date.today())
                expense_category = st.selectbox("Category", [
                    "Rent", "Electricity", "Staff salary", "Transport",
                    "Packaging", "Maintenance", "Internet / Phone", "Other"
                ])
                expense_amount = st.number_input(
                    "Amount (₹)", min_value=0.0, value=0.0, step=50.0
                )

            with x2:
                expense_description = st.text_input("Description")
                expense_payment = st.selectbox(
                    "Payment method",
                    ["Cash", "UPI", "Card", "Bank transfer", "Other"]
                )

            add = st.form_submit_button("Save expense", type="primary")

            if add:
                if expense_amount <= 0:
                    st.error("Enter an expense amount greater than zero.")
                else:
                    add_expense(
                        expense_date, expense_category, expense_description,
                        expense_amount, expense_payment
                    )
                    st.success("Expense recorded.")
                    st.rerun()

        st.subheader("Expense history")

        if expenses.empty:
            st.info("No expenses recorded for this period.")
        else:
            expense_view = expenses.drop(columns=["created_at"], errors="ignore")
            st.dataframe(expense_view, use_container_width=True, hide_index=True)

            st.download_button(
                "Download expenses CSV",
                expense_view.to_csv(index=False).encode("utf-8"),
                "expenses.csv",
                "text/csv"
            )

        pl_table = pd.DataFrame([
            {"Particulars": "Sales revenue", "Amount": revenue},
            {"Particulars": "Less: Cost of goods sold", "Amount": -cogs},
            {"Particulars": "Gross profit", "Amount": gross_profit},
            {"Particulars": "Less: Operating expenses", "Amount": -operating_expenses},
            {"Particulars": "Net profit", "Amount": net_profit},
        ])

        st.subheader("Profit & loss statement")
        pl_display = pl_table.copy()
        pl_display["Amount"] = pl_display["Amount"].map(money)
        st.dataframe(pl_display, use_container_width=True, hide_index=True)

        st.download_button(
            "Download P&L statement CSV",
            pl_table.to_csv(index=False).encode("utf-8"),
            "profit_loss_statement.csv",
            "text/csv"
        )


# --------------------------- FOOTER ---------------------------

st.divider()
st.markdown(
    "<div style='text-align:center;color:#8b96a5;font-size:12px'>"
    "ONE SCALE PRO • Grocery Store Management System"
    "<br>Built with Python, Streamlit, Pandas and SQLite"
    "</div>",
    unsafe_allow_html=True,
)
