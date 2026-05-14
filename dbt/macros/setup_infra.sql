{% macro setup_infra() %}

{% set sql %}

-- schemas
create schema if not exists cap_db.silver;
create schema if not exists cap_db.gold;

--grants
grant all on database cap_db to role analyticsengineer;

grant all on schema cap_db.raw to role analyticsengineer;
grant all on schema cap_db.silver to role analyticsengineer;
grant all on schema cap_db.gold to role analyticsengineer;

-- raw tables
create table if not exists cap_db.raw.customers (
    c_custkey number,
    c_name string,
    c_address string,
    c_nationkey number,
    c_phone string,
    c_acctbal number,
    c_mktsegment string,
    c_comment string
);

create table if not exists cap_db.raw.orders (
    o_orderkey number,
    o_custkey number,
    o_orderstatus string,
    o_totalprice number,
    o_orderdate date,
    o_orderpriority string,
    o_clerk string,
    o_shippriority number,
    o_comment string
);

-- grants
grant all on all tables in schema cap_db.raw to role analyticsengineer;
grant all on all tables in schema cap_db.silver to role analyticsengineer;
grant all on all tables in schema cap_db.gold to role analyticsengineer;

{% endset %}

{% do run_query(sql) %}

{% endmacro %}