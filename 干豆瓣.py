import requests
import bs4
import re

headers={
    # 'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
    # 'Accept-Encoding': 'gzip, deflate, br',
    # 'Accept-Language': 'zh-CN,zh;q=0.9',
    # 'Cache-Control': 'max-age=0',
    # 'Connection': 'keep-alive',
    # 'Cookie': 'll="118094"; bid=sSfKHBxZMOg; __utmz=30149280.1632551965.1.1.utmcsr=baidu|utmccn=(organic)|utmcmd=organic; __yadk_uid=gOmwnuOF1r9tsh8jEGKq4HkPDCDt1GyZ; douban-fav-remind=1; _pk_ses.100001.8cb4=*; ap_v=0,6.0; __utma=30149280.1548679563.1632551965.1636439518.1636504838.4; __utmc=30149280; push_noty_num=0; push_doumail_num=0; dbcl2="143430878:radrQTOHGpk"; ck=Pc4h; __utmv=30149280.14343; __gads=ID=8c6859c29bec01f3-226049979dce00f9:T=1636439538:RT=1636505916:S=ALNI_MbXxLDI39aXHUcSYIVEi7DZJX_YWA; _pk_id.100001.8cb4=d3f30278fd3dc4ef.1636439500.2.1636510165.1636439924.; __utmt=1; __utmb=30149280.133.6.1636510169377',
    # 'Host': 'www.douban.com',
    # 'Referer': 'https://www.douban.com/group/python/discussion?start=50',
    # 'sec-ch-ua': '"Google Chrome";v="95", "Chromium";v="95", ";Not A Brand";v="99"',
    # 'sec-ch-ua-mobile': '?0',
    # 'sec-ch-ua-platform': "Windows",
    # 'Sec-Fetch-Dest': 'document',
    # 'Sec-Fetch-Mode': 'navigate',
    # 'Sec-Fetch-Site': 'same-origin',
    # 'Sec-Fetch-User': '?1',
    # 'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/95.0.4638.69 Safari/537.36',
}
def download_page(url):
    page_obj = requests.get('https://www.douban.com/group/topic/79870081/',headers=headers)
    bs4_obj=bs4.BeautifulSoup(page_obj.text,'lxml')
    paginator=bs4_obj.find('div',attrs={'class':'paginator'})
    url_set=set()
    bs4_page_obj_list = [bs4_obj]
    if paginator:
        for a_ele in paginator.find_all('a'):
            url_set.add(a_ele.attrs.get('href'))
        for url in url_set:
            print(f'下载分页{url}')
            page_obj=requests.get(url,headers=headers)
            bs4_page_obj=bs4.BeautifulSoup(page_obj.text,'lxml')
            bs4_page_obj_list.append(bs4_page_obj)
    return bs4_page_obj_list

def fetch_mails(page_obj_list):
    mail_list=[]
    for bs4_obj in page_obj_list:
        comment_eles=bs4_obj.find_all("div",attrs={"class":"reply-doc"})
        for ele in comment_eles:
            comment_ele=ele.find('p',attrs={'class':'reply-content'})
            email_addr=re.search('\w+@+\w+.\w+',comment_ele.text,flags=re.A)
            if email_addr:
                pub_time=ele.find('span',attrs={'class':'pubtime'})
                print(email_addr.group(),pub_time.text)
                mail_list.append([email_addr.group(),pub_time.text])
    print(len(mail_list))

all_bs4_page_list=download_page('https://www.douban.com/group/topic/79870081/')
fetch_mails(all_bs4_page_list)