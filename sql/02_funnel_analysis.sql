WITH session_funnel AS (
    SELECT
        s.session_id,
        s.user_id,
        s.variant,
        s.device,
        s.customer_state,
        s.product_category,
        s.revenue,
        s.is_purchase_session,

        MAX(CASE WHEN e.event_name = 'page_view' THEN 1 ELSE 0 END) AS reached_page_view,
        MAX(CASE WHEN e.event_name = 'product_view' THEN 1 ELSE 0 END) AS reached_product_view,
        MAX(CASE WHEN e.event_name = 'add_to_cart' THEN 1 ELSE 0 END) AS reached_add_to_cart,
        MAX(CASE WHEN e.event_name = 'checkout_initiated' THEN 1 ELSE 0 END) AS reached_checkout_initiated,
        MAX(CASE WHEN e.event_name = 'purchase_complete' THEN 1 ELSE 0 END) AS reached_purchase_complete

    FROM user_sessions s
    LEFT JOIN funnel_events e
        ON s.session_id = e.session_id
    GROUP BY
        s.session_id,
        s.user_id,
        s.variant,
        s.device,
        s.customer_state,
        s.product_category,
        s.revenue,
        s.is_purchase_session
),

funnel_counts AS (
    SELECT
        variant,

        COUNT(DISTINCT session_id) AS total_sessions,

        SUM(reached_page_view) AS page_view_sessions,
        SUM(reached_product_view) AS product_view_sessions,
        SUM(reached_add_to_cart) AS add_to_cart_sessions,
        SUM(reached_checkout_initiated) AS checkout_initiated_sessions,
        SUM(reached_purchase_complete) AS purchase_complete_sessions,

        SUM(revenue) AS total_revenue,
        AVG(revenue) AS revenue_per_session,
        SUM(revenue) / NULLIF(SUM(reached_purchase_complete), 0) AS average_order_value

    FROM session_funnel
    GROUP BY variant
)

SELECT
    variant,
    total_sessions,

    page_view_sessions,
    product_view_sessions,
    add_to_cart_sessions,
    checkout_initiated_sessions,
    purchase_complete_sessions,

    ROUND(product_view_sessions * 100.0 / NULLIF(page_view_sessions, 0), 2) AS page_to_product_rate,
    ROUND(add_to_cart_sessions * 100.0 / NULLIF(product_view_sessions, 0), 2) AS product_to_cart_rate,
    ROUND(checkout_initiated_sessions * 100.0 / NULLIF(add_to_cart_sessions, 0), 2) AS cart_to_checkout_rate,
    ROUND(purchase_complete_sessions * 100.0 / NULLIF(checkout_initiated_sessions, 0), 2) AS checkout_to_purchase_rate,

    ROUND(purchase_complete_sessions * 100.0 / NULLIF(page_view_sessions, 0), 2) AS overall_conversion_rate,

    ROUND(100.0 - (product_view_sessions * 100.0 / NULLIF(page_view_sessions, 0)), 2) AS page_to_product_dropoff,
    ROUND(100.0 - (add_to_cart_sessions * 100.0 / NULLIF(product_view_sessions, 0)), 2) AS product_to_cart_dropoff,
    ROUND(100.0 - (checkout_initiated_sessions * 100.0 / NULLIF(add_to_cart_sessions, 0)), 2) AS cart_to_checkout_dropoff,
    ROUND(100.0 - (purchase_complete_sessions * 100.0 / NULLIF(checkout_initiated_sessions, 0)), 2) AS checkout_to_purchase_dropoff,

    ROUND(total_revenue, 2) AS total_revenue,
    ROUND(revenue_per_session, 2) AS revenue_per_session,
    ROUND(average_order_value, 2) AS average_order_value

FROM funnel_counts
ORDER BY variant;
