SELECT COUNT(DISTINCT customer_id) FROM orders
WHERE status = 'completed' AND confirmed_at >= $start AND confirmed_at < $end;
