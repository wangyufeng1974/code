import requests
from bs4 import BeautifulSoup

def get_product_info(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')
    product_list = soup.find_all('li', class_='gl-item')

    for product in product_list:
        title = product.find('div', class_='p-name').text.strip()
        price = product.find('strong', class_='J_price').text.strip()
        print('商品名称：', title)
        print('商品价格：', price)
        print('--------------')

if __name__ == '__main__':
    keyword = input('请输入要搜索的商品关键词：')
    url = f'https://search.jd.com/Search?keyword={keyword}&enc=utf-8'
    get_product_info(url)