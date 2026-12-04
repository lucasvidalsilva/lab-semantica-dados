SELECT COALESCE(SUM(i.quantity::HUGEINT * i.unit_price_cents), 0)
FROM orders o JOIN order_items i USING (order_id)
WHERE o.status = 'completed'
  AND o.ordered_at >= $start AND o.ordered_at < $end
  AND o.confirmed_at < $cutoff;
