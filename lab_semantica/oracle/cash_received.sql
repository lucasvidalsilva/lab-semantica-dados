SELECT COALESCE(SUM(amount_cents), 0) FROM payments
WHERE paid_at >= $start AND paid_at < $end;
