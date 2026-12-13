{{ config(materialized='view') }}

select
    id as account_id,
    client_id,
    account_number,
    currency,
    balance,
    opened_at
from public.accounts
