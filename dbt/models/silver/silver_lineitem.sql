select
    l_orderkey as order_id,
    l_extendedprice as price,
    l_discount as discount,
    l_shipdate as ship_date
from {{ source('raw', 'lineitems') }}