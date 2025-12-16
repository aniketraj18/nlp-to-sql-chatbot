CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    price REAL
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    product_id INTEGER,
    quantity INTEGER,
    status TEXT,
    created_at DATETIME
);

CREATE TABLE shipments (
    shipment_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    status TEXT,
    truck_available INTEGER
);

CREATE TABLE inventory (
    product_id INTEGER,
    available_quantity INTEGER
);
