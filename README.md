# 加密貨幣錢包地址驗證器 (Python)

這是一個使用 Python 實現的簡單工具，用於驗證不同加密貨幣的錢包地址是否有效。它利用 `coinaddrvalidator` 庫來執行驗證。

## 功能

- 支援多種加密貨幣地址的驗證，例如 Bitcoin (BTC), Ethereum (ETH), Litecoin (LTC) 等。
- 提供簡單的命令列介面供用戶輸入地址進行驗證。

## 安裝與運行

1.  **克隆倉庫**：
    ```bash
    git clone https://github.com/168shawn/crypto_wallet_validator.git
    cd crypto_wallet_validator
    ```

2.  **創建並激活虛擬環境**：
    ```bash
    python3.11 -m venv venv
    source venv/bin/activate
    ```

3.  **安裝依賴**：
    ```bash
    pip install -r requirements.txt
    ```

4.  **運行程式**：
    ```bash
    python main.py
    ```

## 使用方法

運行程式後，您將被提示輸入加密貨幣類型（例如 `btc`, `eth`）和錢包地址。程式將會判斷該地址是否有效。

### 範例

```
加密貨幣錢包地址驗證器
--------------------------
請輸入加密貨幣類型 (例如: btc, eth, ltc) 或輸入 'exit' 退出: btc
請輸入 BTC 錢包地址: 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa
'1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa' 是一個有效的 BTC 地址。

請輸入加密貨幣類型 (例如: btc, eth, ltc) 或輸入 'exit' 退出: eth
請輸入 ETH 錢包地址: 0x742d35Cc6634C0532925a3b844Bc454e4438f444
'0x742d35Cc6634C0532925a3b844Bc454e4438f444' 是一個有效的 ETH 地址。

請輸入加密貨幣類型 (例如: btc, eth, ltc) 或輸入 'exit' 退出: btc
請輸入 BTC 錢包地址: invalidbitcoinaddress
'invalidbitcoinaddress' 是一個無效的 BTC 地址。

請輸入加密貨幣類型 (例如: btc, eth, ltc) 或輸入 'exit' 退出: exit
```

## 庫來源

本工具使用 [coinaddrvalidator](https://pypi.org/project/coinaddrvalidator/) 庫進行錢包地址驗證。
