import requests
import schedule
from datetime import datetime
from sqlalchemy import create_engine,text
from datetime import datetime
import time

engine=create_engine("postgresql+psycopg2://postgres:a89s65b61@localhost:5432/digikala")
def get_digikala_api():
    data_list = []
    
   
    url = "https://api.digikala.com/discovery/api/v2/search?columns_per_page=3&page=2&previous_page_slots_count=20&q=%DA%AF%D9%88%D8%B4%DB%8C%20%D8%B3%D8%A7%D9%85%D8%B3%D9%88%D9%86%DA%AF"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "application/json, text/plain, */*"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()

        widgets = data.get("data", {}).get("widgets", [])

        for widget in widgets:
            if widget.get("type") == "vertical_product_listing":
                inner_data = widget.get("data", {})
                products = inner_data.get("widgets", [])
                
                for p in products:
                    product_data = p.get("data", {})
                    name = product_data.get("title_fa")
                    
                    
                    sku = None
                    if "id" in product_data:
                        sku = f"dkp-{product_data['id']}"
                    elif "url" in product_data and "dkp-" in product_data["url"]:
                        sku = product_data["url"].split("/")[2]
                    
                    default_variant = product_data.get("default_variant", {})
                    price_dict = default_variant.get("price", {})
                    selling = price_dict.get("selling_price")
                    
                    if name and selling and sku:
                        data_list.append((name, selling, sku))
                
                break
                
    except Exception as e:
        print(f" error {e}")
        
    print(f"✅ {len(data_list)} product has extracted")
    return data_list

def save(data_list):
    if not data_list:
        print(" no data exit to save")
        return                    
   
    
    try:
       
        with engine.begin() as conn:
            for name, price, sku in data_list:
           
                conn.execute(text('''
                INSERT INTO products(name, sku) 
                VALUES(%s, %s)
                ON CONFLICT (sku) DO UPDATE 
                SET name = EXCLUDED.name 
                RETURNING id
            ''', (name, sku)))
            
                product_id = conn.fetchone()[0]
            
            
                conn.execute(text('''
                INSERT INTO price_history (product_id, price, scraped_at)
                VALUES(%s, %s, NOW())
            ''', (product_id, price)))
        
        
        print(f"✅ {len(data_list)} product has saved in database")
        
    except Exception as e:
        print(f"error while saving to the database: {e}")
      

def update():
    print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] start updating")
    product = get_digikala_api()
    save(product)

if __name__=="__main__":
    update()
    schedule.every(2).hours.do(update)
    print("\n system is running ...")
    while True:
        schedule.run_pending()
        time.sleep(60)