import sys
sys.path.insert(0, '/tmp/futu_env/lib/python3.12/site-packages')

from futu import OpenQuoteContext, RET_OK

HOST = '127.0.0.1'
PORT = 11111
STOCK_CODE = 'HK.00700'

def query_stock_price():
    ctx = OpenQuoteContext(host=HOST, port=PORT)
    try:
        ret, data = ctx.get_market_snapshot([STOCK_CODE])
        if ret == RET_OK:
            row = data.iloc[0]
            print(f"股票代碼：{row['code']}")
            print(f"股票名稱：{row['name']}")
            print(f"即時股價：{row['last_price']} HKD")
            print(f"今日開盤：{row['open_price']}")
            print(f"今日最高：{row['high_price']}")
            print(f"今日最低：{row['low_price']}")
            print(f"昨日收盤：{row['prev_close_price']}")
            print(f"成交量：  {row['volume']}")
            print(f"成交額：  {row['turnover']}")
            print(f"市值：    {row['market_val']}")
            print(f"市盈率：  {row['pe_ratio']}")
            print(f"52周最高：{row['w_52high']}")
            print(f"52周最低：{row['w_52low']}")
        else:
            print(f"查詢失敗：{data}")
    finally:
        ctx.close()

if __name__ == '__main__':
    query_stock_price()
