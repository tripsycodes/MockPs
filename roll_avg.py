import pathway as pw
import warnings

warnings.filterwarnings("ignore", category=UserWarning, module="fs")

# Schema
class PriceSchema(pw.Schema):
    timestamp: int
    symbol: str
    price: float

data = [
    (1, "AAPL", 150.0),
    (2, "AAPL", 152.0),
    (3, "AAPL", 151.5),
    (4, "AAPL", 153.0),
    (5, "AAPL", 154.5),
]

t = pw.debug.table_from_rows(rows=data, schema=PriceSchema)

# Sliding window
window = pw.temporal.sliding(duration=3, hop=1)

# **Bring price into the windowed table by selecting it via .select()**
windowed = t.windowby(time_expr=t.timestamp, window=window).select(pw.this.symbol, pw.this.price)

# Rolling average
rolling = (
    windowed
    .groupby(windowed.symbol)
    .reduce(avg_price=pw.reducers.avg(windowed.price))
)


def callback(key, row, time, is_addition):
    print(f"time={time}, symbol={key}, avg_price={row['avg_price']:.2f}")

# Subscribe and print
#pw.io.subscribe(rolling, on_change=callback)

import pandas as pd

df = pw.debug.table_to_pandas(rolling)  # materializes table as pandas DataFrame
df = df.reset_index(drop=True) 
print(df)

#pw.run()
