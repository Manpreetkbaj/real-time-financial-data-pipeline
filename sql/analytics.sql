-- Snowflake-compatible analytical model
select
    symbol,
    side,
    count(*) as trade_count,
    sum(quantity) as total_quantity,
    sum(quantity * price) as total_notional
from raw_trades
group by symbol, side
order by total_notional desc;
