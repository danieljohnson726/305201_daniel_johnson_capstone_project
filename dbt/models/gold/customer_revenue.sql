select
    c.customer_id,
    c.customer_name,
    sum(o.total_amount) as total_revenue,
	{{ convert_to_inr("sum(o.total_amount)") }} as total_revenue_inr
from {{ ref('silver_customers') }} c
join {{ ref('silver_orders') }} o
on c.customer_id = o.customer_id
group by 1,2