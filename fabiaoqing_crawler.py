#!/usr/bin/env python
import re
import requests
from urllib.request import urlretrieve

img_url = 'https://www.fabiaoqing.com/biaoqing/lists/page/'
save_dir = './表情包/'
headers = {'user-agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_4) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/81.0.4044.138 Safari/537.36'}

def download(url):
    print('正在下载...')
    res = requests.get(url, headers=headers)
    infos = re.compile('data-original="(.*?)" title="(.*?)"', re.I)
    datas = infos.findall(res.text)
    for data in datas:
        #print(data)
        urlretrieve(data[0][:-43], save_dir + data[1][:4] + data[0][-4:])

for i in range(1, 5):
    url = img_url+str(i)
    download(url)