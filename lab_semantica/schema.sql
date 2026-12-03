CREATE TABLE customers (
    customer_id VARCHAR PRIMARY KEY,
    created_at TIMESTAMPTZ NOT NULL,
    enabled BOOLEAN
);
CREATE TABLE products (
    product_id VARCHAR PRIMARY KEY,
    category VARCHAR NOT NULL
);
CREATE TABLE orders (
    order_id VARCHAR PRIMARY KEY,
    customer_id VARCHAR NOT NULL REFERENCES customers(customer_id),
    ordered_at TIMESTAMPTZ NOT NULL,
    confirmed_at TIMESTAMPTZ,
    status VARCHAR CHECK (status IN ('completed', 'cancelled', 'pending')),
    CHECK (status IS DISTINCT FROM 'completed' OR confirmed_at IS NOT NULL),
    CHECK (confirmed_at IS NULL OR confirmed_at >= ordered_at)
);
CREATE TABLE order_items (
    item_id VARCHAR PRIMARY KEY,
    order_id VARCHAR NOT NULL REFERENCES orders(order_id),
    product_id VARCHAR NOT NULL REFERENCES products(product_id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price_cents BIGINT NOT NULL CHECK (unit_price_cents >= 0)
);
CREATE TABLE payments (
    payment_id VARCHAR PRIMARY KEY,
    order_id VARCHAR NOT NULL REFERENCES orders(order_id),
    paid_at TIMESTAMPTZ NOT NULL,
    amount_cents BIGINT NOT NULL CHECK (amount_cents >= 0)
);
CREATE TABLE refunds (
    refund_id VARCHAR PRIMARY KEY,
    order_id VARCHAR NOT NULL REFERENCES orders(order_id),
    refunded_at TIMESTAMPTZ NOT NULL,
    amount_cents BIGINT NOT NULL CHECK (amount_cents >= 0)
);
