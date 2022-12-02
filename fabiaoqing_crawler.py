import re
import os
import requests
from urllib.request import urlretrieve


class FBQCrawler:
    def __init__(self):

        self.save_dir = self.create_pic_save_dir()

        # 模拟成为一个浏览器
        self.header = {
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36'
        }

        self.img_url = 'https://www.fabiaoqing.com/biaoqing/lists/page/'

    @staticmethod
    def create_pic_save_dir():
        """构造保存图片的目录
        :return:
        """

        save_dir = f"{os.getcwd()}/fabiaoqing/"

        if not os.path.exists(save_dir):
            os.makedirs(save_dir)

        return save_dir

    def download(self, page):
        """
        提取表情包并保存
        :param page:
        :return:
        """
        print('开始从html中提取该页表情包链接...')
        res = requests.get(f"{self.img_url}{page}", headers=self.header)

        # 正则提取html页面中的表情包链接
        infos = re.compile('data-original="(.*?)" title="(.*?)"', re.I)
        datas = infos.findall(res.text)

        # 循环提取表情包链接 & 表情包名称， 并保存
        for data in datas:
            urlretrieve(data[0].split('" src=')[0], f"{self.save_dir}{data[1]}{data[0][-4:]}")
            print(f"{data[1]} 保存完成")


if __name__ == "__main__":

    while True:
        page = input('请输入需要爬取的页码：')

        fbq_crawler = FBQCrawler()

        try:
            fbq_crawler.download(page)
            print(f"第{page}页爬取完成")
        except KeyboardInterrupt:
            print("程序被手动终止")
            exit()
