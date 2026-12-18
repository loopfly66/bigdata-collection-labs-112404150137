import requests
from bs4 import BeautifulSoup
import pymysql

# 1.数据库连接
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

url = "http://www.bspider.top/doubanbook/"
resp = requests.get(url,headers=headers)
resp.encoding = "utf‑8"
soup = BeautifulSoup(resp.text,"html.parser")

book_list = soup.find_all("div",class_="book-item")

for item in book_list:
    book_name = item.find("h3").get_text(strip=True)
    info_text = item.find("p",class_="pub").get_text(strip=True)
    score_text = item.find("p",class_="score").get_text(strip=True)

    #拆分作者、出版社、出版时间、价格
    pub_arr = info_text.split("/")
    if len(pub_arr)>=4:
        price = pub_arr[-1].strip()
        pub_time = pub_arr[-2].strip()
        publisher = pub_arr[-3].strip()
        author = "/".join(pub_arr[:-3]).strip()
    else:
        author = ""
        publisher = ""
        pub_time = ""
        price = ""

    #处理评分
    try:
        score = float(score_text)
    except:
        score = 0.0

    insert_sql = """
    INSERT INTO info(book_name,author,publisher,pub_time,score,price)
    VALUES(%s,%s,%s,%s,%s,%s)
    """
    try:
        cursor.execute(insert_sql,(book_name,author,publisher,pub_time,score,price))
        db.commit()
        print(f"插入书籍：{book_name}")
    except Exception as e:
        db.rollback()
        print(f"插入失败{book_name}：",e)

#关闭资源
cursor.close()
db.close()
print("豆瓣图书爬取存储完成")
