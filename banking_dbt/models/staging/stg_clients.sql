{{ config(materialized='view') }}

select
    id as client_id,
    full_name,
    created_at
from public.clients
