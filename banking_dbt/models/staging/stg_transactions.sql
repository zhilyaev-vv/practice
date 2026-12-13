{{ config(materialized='view') }}

select
    id as transaction_id,
    account_id,
    amount,
    tx_type,
    description,
    created_at
from public.transactions
