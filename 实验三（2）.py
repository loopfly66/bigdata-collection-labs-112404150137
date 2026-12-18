import requests
from bs4 import BeautifulSoup
import pymysql

#数据库连接
db = pymysql.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="123456",
    database="spider",
    charset="utf8mb4"
)
cursor = db.cursor()

headers = {
    "User‑Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

url = "http://www.bspider.top/anjuke/"
resp = requests.get(url,headers=headers)
resp.encoding="utf‑8"
soup = BeautifulSoup(resp.text,"html.parser")

house_items = soup.find_all("div",class_="house‑item")

for item in house_items:
    title = item.find("h3").get_text(strip=True)
    area = item.find("p",class_="area").get_text(strip=True)
    price = item.find("p",class_="total‑price").get_text(strip=True)
    unit_price = item.find("p",class_="unit‑price").get_text(strip=True)
    community = item.find("p",class_="community").get_text(strip=True)

    insert_sql = """
    INSERT INTO house(title,area,price,unit_price,community)
    VALUES(%s,%s,%s,%s,%s)
    """
    try:
        cursor.execute(insert_sql,(title,area,price,unit_price,community))
        db.commit()
        print(f"插入房源：{title}")
    except Exception as e:
        db.rollback()
        print("插入房源出错：",e)

cursor.close()
db.close()
print("安居客二手房爬取存储完成")
