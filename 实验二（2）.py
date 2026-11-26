import requests
from bs4 import BeautifulSoup
import csv
import re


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
    for li in soup.select("div.hotnews li"):
        a_html = li.select("a")
        if not a_html:
            continue
        title = re.sub(r"\s+", " ", a_html[0].text).strip()
        href = a_html[0].get("href")
        if title and href:
            out_list.append(["热点要闻", title, href])

    for li in soup.select("ul.focuslistnews li"):
        a_html = li.select("a")
        if not a_html:
            continue
        title = re.sub(r"\s+", " ", a_html[0].text).strip()
        href = a_html[0].get("href")
        if title and href:
            out_list.append(["焦点新闻", title, href])
    return out_list


def save_csv(item, path, header):
    with open(path, "w+", newline="", encoding="utf-8") as f:
        csv_write = csv.writer(f)
        csv_write.writerow(header)
        csv_write.writerows(item)


if __name__ == "__main__":
    url = "http://www.bspider.top/baidunews/"
    html = get_html(url)
    out_list = parser(html)
    save_csv(out_list, "news.csv", ["分类", "新闻标题", "详情页链接"])
    print("网页长度：", len(html))
    print("共解析到新闻条数：", len(out_list))
    for i in out_list:
        print(i[0], "|", i[1], "|", i[2])
