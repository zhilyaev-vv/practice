{{ config(materialized='table') }}

select
    c.client_id,
    c.full_name,
    count(a.account_id)         as accounts_cnt,
    coalesce(sum(a.balance), 0) as total_balance
from {{ ref('stg_clients') }} c
left join {{ ref('stg_accounts') }} a using (client_id)
group by c.client_id, c.full_name
