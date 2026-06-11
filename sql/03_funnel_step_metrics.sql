WITH session_funnel AS (
    SELECT
        s.session_id,
        s.variant,

        MAX(CASE WHEN e.event_name = 'page_view' THEN 1 ELSE 0 END) AS page_view,
        MAX(CASE WHEN e.event_name = 'product_view' THEN 1 ELSE 0 END) AS product_view,
        MAX(CASE WHEN e.event_name = 'add_to_cart' THEN 1 ELSE 0 END) AS add_to_cart,
        MAX(CASE WHEN e.event_name = 'checkout_initiated' THEN 1 ELSE 0 END) AS checkout_initiated,
        MAX(CASE WHEN e.event_name = 'purchase_complete' THEN 1 ELSE 0 END) AS purchase_complete

    FROM user_sessions s
    LEFT JOIN funnel_events e
        ON s.session_id = e.session_id
    GROUP BY
        s.session_id,
        s.variant
),

step_counts AS (
    SELECT variant, '01_page_view' AS funnel_step, SUM(page_view) AS sessions_reached FROM session_funnel GROUP BY variant
    UNION ALL
    SELECT variant, '02_product_view' AS funnel_step, SUM(product_view) AS sessions_reached FROM session_funnel GROUP BY variant
    UNION ALL
    SELECT variant, '03_add_to_cart' AS funnel_step, SUM(add_to_cart) AS sessions_reached FROM session_funnel GROUP BY variant
    UNION ALL
    SELECT variant, '04_checkout_initiated' AS funnel_step, SUM(checkout_initiated) AS sessions_reached FROM session_funnel GROUP BY variant
    UNION ALL
    SELECT variant, '05_purchase_complete' AS funnel_step, SUM(purchase_complete) AS sessions_reached FROM session_funnel GROUP BY variant
),

step_metrics AS (
    SELECT
        variant,
        funnel_step,
        sessions_reached,
        FIRST_VALUE(sessions_reached) OVER (
            PARTITION BY variant
            ORDER BY funnel_step
        ) AS starting_sessions,
        LAG(sessions_reached) OVER (
            PARTITION BY variant
            ORDER BY funnel_step
        ) AS previous_step_sessions
    FROM step_counts
)

SELECT
    variant,
    funnel_step,
    sessions_reached,

    ROUND(sessions_reached * 100.0 / NULLIF(starting_sessions, 0), 2) AS conversion_from_start_rate,

    ROUND(
        sessions_reached * 100.0 / NULLIF(previous_step_sessions, 0),
        2
    ) AS conversion_from_previous_step_rate,

    ROUND(
        100.0 - (sessions_reached * 100.0 / NULLIF(previous_step_sessions, 0)),
        2
    ) AS dropoff_from_previous_step_rate

FROM step_metrics
ORDER BY variant, funnel_step;
