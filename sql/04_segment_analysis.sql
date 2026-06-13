WITH session_level AS (
    SELECT
        s.session_id,
        s.user_id,
        s.variant,
        s.device,
        s.customer_state,
        s.product_category,
        s.revenue,
        s.is_purchase_session,
        COALESCE(u.acquisition_channel, 'unknown') AS acquisition_channel,
        COALESCE(u.customer_type, 'unknown') AS customer_type,

        MAX(CASE WHEN e.event_name = 'page_view' THEN 1 ELSE 0 END) AS reached_page_view,
        MAX(CASE WHEN e.event_name = 'product_view' THEN 1 ELSE 0 END) AS reached_product_view,
        MAX(CASE WHEN e.event_name = 'add_to_cart' THEN 1 ELSE 0 END) AS reached_add_to_cart,
        MAX(CASE WHEN e.event_name = 'checkout_initiated' THEN 1 ELSE 0 END) AS reached_checkout_initiated,
        MAX(CASE WHEN e.event_name = 'purchase_complete' THEN 1 ELSE 0 END) AS reached_purchase_complete

    FROM user_sessions s
    LEFT JOIN funnel_events e
        ON s.session_id = e.session_id
    LEFT JOIN user_demographics u
        ON s.user_id = u.user_id
    GROUP BY
        s.session_id,
        s.user_id,
        s.variant,
        s.device,
        s.customer_state,
        s.product_category,
        s.revenue,
        s.is_purchase_session,
        u.acquisition_channel,
        u.customer_type
),

segment_base AS (
    SELECT
        'device' AS segment_type,
        device AS segment_value,
        variant,
        COUNT(DISTINCT session_id) AS sessions,
        SUM(reached_purchase_complete) AS purchases,
        SUM(revenue) AS revenue,
        AVG(revenue) AS revenue_per_session
    FROM session_level
    GROUP BY device, variant

    UNION ALL

    SELECT
        'acquisition_channel' AS segment_type,
        acquisition_channel AS segment_value,
        variant,
        COUNT(DISTINCT session_id) AS sessions,
        SUM(reached_purchase_complete) AS purchases,
        SUM(revenue) AS revenue,
        AVG(revenue) AS revenue_per_session
    FROM session_level
    GROUP BY acquisition_channel, variant

    UNION ALL

    SELECT
        'customer_type' AS segment_type,
        customer_type AS segment_value,
        variant,
        COUNT(DISTINCT session_id) AS sessions,
        SUM(reached_purchase_complete) AS purchases,
        SUM(revenue) AS revenue,
        AVG(revenue) AS revenue_per_session
    FROM session_level
    GROUP BY customer_type, variant

    UNION ALL

    SELECT
        'customer_state' AS segment_type,
        customer_state AS segment_value,
        variant,
        COUNT(DISTINCT session_id) AS sessions,
        SUM(reached_purchase_complete) AS purchases,
        SUM(revenue) AS revenue,
        AVG(revenue) AS revenue_per_session
    FROM session_level
    GROUP BY customer_state, variant

    UNION ALL

    SELECT
        'product_category' AS segment_type,
        product_category AS segment_value,
        variant,
        COUNT(DISTINCT session_id) AS sessions,
        SUM(reached_purchase_complete) AS purchases,
        SUM(revenue) AS revenue,
        AVG(revenue) AS revenue_per_session
    FROM session_level
    GROUP BY product_category, variant
),

pivoted AS (
    SELECT
        segment_type,
        segment_value,

        SUM(CASE WHEN variant = 'Control' THEN sessions ELSE 0 END) AS control_sessions,
        SUM(CASE WHEN variant = 'Control' THEN purchases ELSE 0 END) AS control_purchases,
        SUM(CASE WHEN variant = 'Control' THEN revenue ELSE 0 END) AS control_revenue,
        AVG(CASE WHEN variant = 'Control' THEN revenue_per_session END) AS control_revenue_per_session,

        SUM(CASE WHEN variant = 'Treatment' THEN sessions ELSE 0 END) AS treatment_sessions,
        SUM(CASE WHEN variant = 'Treatment' THEN purchases ELSE 0 END) AS treatment_purchases,
        SUM(CASE WHEN variant = 'Treatment' THEN revenue ELSE 0 END) AS treatment_revenue,
        AVG(CASE WHEN variant = 'Treatment' THEN revenue_per_session END) AS treatment_revenue_per_session

    FROM segment_base
    GROUP BY segment_type, segment_value
),

final AS (
    SELECT
        segment_type,
        segment_value,

        control_sessions,
        control_purchases,
        ROUND(control_purchases * 100.0 / NULLIF(control_sessions, 0), 2) AS control_conversion_rate,

        treatment_sessions,
        treatment_purchases,
        ROUND(treatment_purchases * 100.0 / NULLIF(treatment_sessions, 0), 2) AS treatment_conversion_rate,

        ROUND(
            (treatment_purchases * 100.0 / NULLIF(treatment_sessions, 0))
            -
            (control_purchases * 100.0 / NULLIF(control_sessions, 0)),
            2
        ) AS absolute_lift_percentage_points,

        ROUND(
            (
                (
                    (treatment_purchases * 1.0 / NULLIF(treatment_sessions, 0))
                    -
                    (control_purchases * 1.0 / NULLIF(control_sessions, 0))
                )
                / NULLIF((control_purchases * 1.0 / NULLIF(control_sessions, 0)), 0)
            ) * 100.0,
            2
        ) AS relative_lift_percent,

        ROUND(control_revenue, 2) AS control_revenue,
        ROUND(treatment_revenue, 2) AS treatment_revenue,

        ROUND(control_revenue_per_session, 2) AS control_revenue_per_session,
        ROUND(treatment_revenue_per_session, 2) AS treatment_revenue_per_session,

        ROUND(
            treatment_revenue_per_session - control_revenue_per_session,
            2
        ) AS revenue_per_session_lift

    FROM pivoted
)

SELECT *
FROM final
WHERE control_sessions >= 100
  AND treatment_sessions >= 100
ORDER BY segment_type, relative_lift_percent DESC;
