import re
import os
import requests
from xpinyin import Pinyin

p = Pinyin()


class PicCrawler:
    def __init__(self, theme):
        self.theme_name = theme
        self.theme = p.get_pinyin(theme).replace('-', '')

        self.pic_save_path = self.create_pic_save_path()
        self.pic_url_list = list()

        # 伪装成为一个浏览器，人的操作，达到欺骗服务器的目的
        self.header = {
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36'
        }

    def create_pic_save_path(self):
        """构造保存图片的目录
        :return:
        """

        pic_save_path = f"{os.getcwd()}/699pic/{self.theme}/"

        if not os.path.exists(pic_save_path):
            os.makedirs(pic_save_path)

        return pic_save_path

    def get_pi_url(self):
        """
        获取关于输入的主题的图片链接
        :return:
        """

        start_url = f'https://699pic.com/tupian/{self.theme}.html'

        # 发送请求，获取响应
        response = requests.get(start_url, headers=self.header)

        # 3.解析响应，数据提取
        html_str = response.content.decode()

        # 正则提取图片链接
        pic_url_list = re.findall('data-original="(.*?)"', html_str)

        # 链接去重
        self.pic_url_list = list(set(pic_url_list))

    def save_pic(self):
        """
        循环遍历每一个图片url，获取响应并保存
        :return:
        """
        # 循环遍历，取出每一个图片地址
        # num值是图片地址,在pic_url_list中的下标, 用来作为文件的名称
        for num, img_url in enumerate(self.pic_url_list):

            try:
                resp = requests.get(f"https:{img_url}")

                if resp.status_code != 200:
                    continue

                data = resp.content

                # 保存数据
                with open(f"{self.pic_save_path}{str(num)}.jpg", 'wb') as f:
                    f.write(data)
                print(f'第{num + 1}张图片保存完成')

            except KeyboardInterrupt:
                print(f"手动终止'{self.theme_name}'主题图片抓取")
                break

            # 在爬取或者保存图片的过程中报错就跳过，继续爬取下一张
            except Exception:
                continue


if __name__ == "__main__":

    try:

        while True:
            theme = input('请输入图片主题：')

            # 初始化
            pic_crawler = PicCrawler(theme)

            # 获取关于输入的主题的图片链接
            pic_crawler.get_pi_url()

            # 爬取图片并保存
            pic_crawler.save_pic()

    except KeyboardInterrupt:
        print("程序被手动终止")
        exit()
