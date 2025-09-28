from coinaddrvalidator import validate

def validate_address(address, currency):
    try:
        result = validate(currency, address)
        return result.valid
    except Exception as e:
        print(f"驗證 {currency} 地址時發生錯誤: {e}")
        return False

def main():
    print("加密貨幣錢包地址驗證器")
    print("--------------------------")

    while True:
        currency_type = input("請輸入加密貨幣類型 (例如: btc, eth, ltc) 或輸入 'exit' 退出: ").lower()
        if currency_type == 'exit':
            break

        wallet_address = input(f"請輸入 {currency_type.upper()} 錢包地址: ")

        if validate_address(wallet_address, currency_type):
            print(f"'{wallet_address}' 是一個有效的 {currency_type.upper()} 地址。\n")
        else:
            print(f"'{wallet_address}' 是一個無效的 {currency_type.upper()} 地址。\n")

if __name__ == "__main__":
    main()

