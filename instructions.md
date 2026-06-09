# 我的第一個網頁爬蟲指南 (My First Scraper Guide)

本指南將帶領你使用 **Python**、**Requests** 和 **BeautifulSoup** 建立一個基礎的網頁爬蟲。這是一個安全、簡單且適合新手的起步專案。

---

## 📋 準備工作

在開始撰寫程式碼之前，請確保你的系統上已安裝 Python。接著，按照以下步驟設定你的開發環境：

### 1. 建立並啟用虛擬環境 (Virtual Environment)
使用虛擬環境可以確保專案套件的獨立性，避免與系統全域套件衝突。

* **Windows (PowerShell):**
  ```powershell
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  ```
* **macOS / Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 2. 安裝必要的第三方套件
我們需要 `requests` 來發送 HTTP 請求，以及 `beautifulsoup4` 來解析 HTML 內容：
```bash
pip install requests beautifulsoup4
```

---

## 🛠️ 撰寫你的第一個爬蟲

建立一個名為 `scraper.py` 的檔案，並填入以下基礎程式碼：

```python
import requests
from bs4 import BeautifulSoup

def fetch_website_titles(url):
    # 1. 定義 User-Agent 模擬真實瀏覽器，避免被網站阻擋
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    try:
        # 2. 發送 GET 請求
        print(f"正在請求網址: {url} ...")
        response = requests.get(url, headers=headers, timeout=10)
        
        # 3. 檢查 HTTP 狀態碼是否為 200 (成功)
        response.raise_for_status()
        
        # 4. 解析 HTML 內容
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 5. 提取網頁中的所有 <h2> 標籤標題（此處以 <h2> 為範例，可根據目標網頁調整）
        print("\n--- 提取到的網頁標題 ---")
        titles = soup.find_all('h2')
        
        if not titles:
            print("未找到任何 <h2> 標題。")
        else:
            for index, title in enumerate(titles, start=1):
                clean_text = title.get_text().strip()
                print(f"{index}. {clean_text}")
                
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP 錯誤: {http_err}")
    except Exception as err:
        print(f"發生其他錯誤: {err}")

if __name__ == "__main__":
    # 使用一個公開且允許爬取的範例網站
    target_url = "https://example.com" 
    fetch_website_titles(target_url)
```

---

## 🚀 執行爬蟲

在啟用虛擬環境的終端機中，執行以下指令：
```bash
python scraper.py
```

---

## ⚠️ 網路爬蟲倫理與守則

進行網頁爬行時，請務必遵守以下「網路禮儀」，做一個友善的開發者：

1. **遵守 `robots.txt`**：在爬取前，先訪問 `https://example.com/robots.txt` 查看網站的爬蟲規則。
2. **控制請求頻率 (Rate Limiting)**：避免在短時間內發送大量請求。可以使用 `time.sleep(1)` 在每次請求之間加入延遲，以防對目標伺服器造成負擔。
3. **設定適當的 User-Agent**：提供清晰的 User-Agent 識別資訊，必要時留下聯絡資訊（如 Email），方便網站管理員在必要時聯絡你。
4. **尊重智慧財產權**：未經許可，請勿將爬取到的敏感、受版權保護的資料用於商業用途。
