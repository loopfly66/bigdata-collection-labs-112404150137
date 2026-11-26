import requests
from bs4 import BeautifulSoup
import csv


def get_html(url, time=10):
    try:
        r = requests.get(url, timeout=time)
        r.encoding = r.apparent_encoding
        r.raise_for_status()
        return r.text
    except Exception as error:
        print("网页请求失败：", error)
        return ""


def parser(html):
    soup = BeautifulSoup(html, "lxml")
    out_list = []
    for row in soup.select("table>tbody>tr"):
        td_html = row.select("td")
        if len(td_html) < 6:
            continue
        if td_html[0].text.strip() == "名次":
            continue
        row_data = [
            td_html[1].text.strip(),
            td_html[2].text.strip(),
            td_html[3].text.strip(),
            td_html[4].text.strip(),
            td_html[5].text.strip()
        ]
        out_list.append(row_data)
    return out_list


def save_csv(item, path, header):
    with open(path, "w+", newline="", encoding="utf-8") as f:
        csv_write = csv.writer(f)
        csv_write.writerow(header)
        csv_write.writerows(item)


if __name__ == "__main__":
    url = "http://www.bspider.top/gaosan/"
    html = get_html(url)
    out_list = parser(html)
    save_csv(out_list, "school.csv", ["学校名称", "总分", "全国排名", "星级排名", "办学层次"])
    print("网页长度：", len(html))
    print("共解析到记录数：", len(out_list))
    print("前 5 条：")
    for i in out_list[:5]:
        print(i)
