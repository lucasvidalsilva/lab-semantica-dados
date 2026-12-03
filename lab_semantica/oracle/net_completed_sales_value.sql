WITH cohort AS (
    SELECT order_id FROM orders
    WHERE status = 'completed' AND confirmed_at >= $start AND confirmed_at < $end
), item_total AS (
    SELECT COALESCE(SUM(i.quantity::HUGEINT * i.unit_price_cents), 0) AS cents
    FROM order_items i JOIN cohort c USING (order_id)
), refund_total AS (
    SELECT COALESCE(SUM(r.amount_cents), 0) AS cents
    FROM refunds r JOIN cohort c USING (order_id)
    WHERE r.refunded_at < $cutoff
)
SELECT i.cents - r.cents FROM item_total i CROSS JOIN refund_total r;
