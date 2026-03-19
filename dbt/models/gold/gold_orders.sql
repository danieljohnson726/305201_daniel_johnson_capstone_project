{{ config(
    materialized='incremental',
    unique_key='order_id'
) }}

select
	order_id,
	customer_id,
	total_amount,
	order_date,
	{{ convert_to_inr("total_amount") }} as total_amount_inr
from {{ ref('silver_orders') }}

{% if is_incremental() %}
where order_date > (select max(order_date) from {{ this }})
{% endif %}