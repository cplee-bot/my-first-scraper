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
