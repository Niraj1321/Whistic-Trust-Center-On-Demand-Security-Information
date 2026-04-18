import os.path

import pandas as pd
import scrapy,json
from scrapy.cmdline import execute
from scrapy.crawler import signals


class DataSpider(scrapy.Spider):
    name = "data"
    allowed_domains = ["console.whistic.com"]
    start_urls = ["https://console.whistic.com/"]

    def __init__(self):

        self.cookies = {
    '_gcl_au': '1.1.1833094368.1776494226',
    '_ga': 'GA1.1.185984739.1776494229',
    '__hstc': '1538670.8b058832bf634379f2cdc3813fccefc0.1776494241962.1776494241962.1776494241962.1',
    'hubspotutk': '8b058832bf634379f2cdc3813fccefc0',
    '__hssrc': '1',
    '_fbp': 'fb.1.1776494243659.124705424293767999',
    '_rdt_uuid': '1776494217205.4455183b-8d76-487a-b4ef-4cd894acf3b0',
    '__hssc': '1538670.5.1776494241962',
    '_ga_M04DPY0TKV': 'GS2.1.s1776494228$o1$g1$t1776494381$j60$l0$h0',
    '_rdt_pn': ':225~f09ecc32185a5225a9f93e126fc2545178666ddedfc40a58f866f4392a264aa7|225~bdd28664799a5dc5b357e9b36f312f6ee77f379a71e618b4333aa917d037c2a0|175~b3d7abf12e7900ca92e05a9c800f0bc7aa01d3dd4273d180d668eb616b5f8738',
    'OAUTH_TOKEN': 'eyJraWQiOiI3NjQ0MDI4ZS0yNTE3LTQxYWYtOGI3ZS1kMmMxOGU1YzE3ODQiLCJhbGciOiJFZERTQSJ9.eyJpc3MiOiJodHRwczovL3NlcnZpY2Uud2hpc3RpYy5jb20vb2F1dGgiLCJzdWIiOiJjMWU4MGZkNS1hOTI0LTQ4YjMtOWE2Zi0xNzE5M2IxMjU0NWIiLCJ1c2VyLWNvbnRleHQiOiJcdTAwMGJcbiRhODQ4NGE1Ny00YjA0LTQyZmEtYmNhZS1kOTllZmJiMjdjYjRcZlx1MDAxMlx1MDAxNG5pcmFqQHBhbmdlYWNoZW0uY29tXHUwMDE4XHUwMDAxIFx1MDAwMChcdTAwMDEwXGYwXHUwMDA3O1x1MDAwYlxuJGNmMTA2MDE4LTE3OTctNGRiMS05NmMzLTExNmRlM2UyMDgwM1xmXHUwMDEzXGJcdTAwMDBcdTAwMTJcdTAwMTNjb25zb2xlLndoaXN0aWMuY29tXHUwMDE0XHUwMDFhXHUwMDE4cGFuZ2VhIGNoZW1pY2FscyBwdnQgbHRkKlx1MDAwZXBhbmdlYWNoZW0uY29tMCMwKDxDXHUwMDBiXG4kY2YxMDYwMTgtMTc5Ny00ZGIxLTk2YzMtMTE2ZGUzZTIwODAzXGZcdTAwMTNcdTAwMTJcdTAwMTNjb25zb2xlLndoaXN0aWMuY29tXHUwMDE0REpcdTAwMWJodHRwczovL2NvbnNvbGUud2hpc3RpYy5jb20iLCJleHAiOjE3NzY0OTgxNzEsImlhdCI6MTc3NjQ5NDU3MSwiaXNzdWUtaW5zdGFudCI6MTc3NjQ5NDU3MTMwNn0.VEsZejnzZU0dwrsTPbRPZzfbs8pg62hN2mHXhZgxuc-TmIMeBGbY20BF-oO7zD0k7Ukmfom3pAYj8EdbnLuIDA',
    'XSRF-TOKEN': 'eyJhbGciOiJIUzUxMiJ9.eyJzdWIiOiJjYjIxMmUyYTk2OWNlZWQzMjBmOWZhZWMwZDBmM2I2MDY5NDdlMDFhZDlhZDk1MWRhMTNmODgyOTdhYzQzY2ViIiwiY3NyZlRva2VuIjoiYzM1N2QwODktZmVhYy00ZTQwLThiNWQtNzQyNzI2MmY5ZmE2IiwiZXhwIjoxNzc2NDk4MTcxfQ.fHR0XchVEkHKdeFXSydyIN4_P20xtciQHnN1WK5Sv-vYAob2swk6lu-CZsSaFqP01O_KIK_kB8RKCTE21gVaEw',
    'INITIAL_LOGIN': 'true',
}


        self.headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'en-US,en;q=0.9,hi;q=0.8,it;q=0.7',
    'authorization': 'Bearer eyJhbGciOiJSUzI1NiIsInR5cCIgOiAiSldUIiwia2lkIiA6ICI0UzlhRWl5VnRyOUw1OGtxb2Zha2xweVI0QXRJbUFRTnFNU1I4VzVqMFhvIn0.eyJleHAiOjE3NzY0OTYzNzAsImlhdCI6MTc3NjQ5NDU3MCwiYXV0aF90aW1lIjoxNzc2NDk0NTY5LCJqdGkiOiI3ZjcwODM5Mi0yNWFiLTRkYzYtODc4Mi00ZmYxZmU3MzlhZmQiLCJpc3MiOiJodHRwczovL2F1dGgud2hpc3RpYy5jb20vYXV0aC9yZWFsbXMvd2hpc3RpYyIsImF1ZCI6ImFjY291bnQiLCJzdWIiOiJjMWU4MGZkNS1hOTI0LTQ4YjMtOWE2Zi0xNzE5M2IxMjU0NWIiLCJ0eXAiOiJCZWFyZXIiLCJhenAiOiJ3aGlzdGljLWpzIiwic2lkIjoiM2MxNzY0NjktNjMwYi00OWU1LWI3NjktYzJkOTdiZGNiZmNkIiwiYWxsb3dlZC1vcmlnaW5zIjpbImh0dHBzOi8vY29uc29sZS53aGlzdGljLmNvbSJdLCJyZWFsbV9hY2Nlc3MiOnsicm9sZXMiOlsiUk9MRV9VU0VSIiwib2ZmbGluZV9hY2Nlc3MiLCJ1bWFfYXV0aG9yaXphdGlvbiIsImRlZmF1bHQtcm9sZXMtd2hpc3RpYyJdfSwicmVzb3VyY2VfYWNjZXNzIjp7ImFjY291bnQiOnsicm9sZXMiOlsibWFuYWdlLWFjY291bnQiLCJtYW5hZ2UtYWNjb3VudC1saW5rcyIsInZpZXctcHJvZmlsZSJdfX0sInNjb3BlIjoib3BlbmlkIGFjciIsIm5hbWUiOiJDSEFVSEFOIE5JUkFKIiwicHJlZmVycmVkX3VzZXJuYW1lIjoibmlyYWpAcGFuZ2VhY2hlbS5jb20iLCJnaXZlbl9uYW1lIjoiQ0hBVUhBTiIsImZhbWlseV9uYW1lIjoiTklSQUoiLCJlbWFpbCI6Im5pcmFqQHBhbmdlYWNoZW0uY29tIn0.fgTXroIaULU7d6LMZQJXxzZLU3IX_cvALXVRl38Yw555La3cKrJElhQhSeQdhjJiW3DQshfJnP_JJ2Q0QQXH5M6y4yO3QRAXqm2L7xxhVvbKUsbjbW0FHRST7DHxq9JydnVg64TEJnGWOGf3tpAD68cU1HK1Zb7zZjhjFLm78SqEfsn8q4LgcDlmOii71k5nUbdyoQPGVk8ylmbVKA6fxC0WSYArXQMOauFlimozUK81KiIirL9LrnAKsRwpWgQ_HL-UAeL3HZKQkBbT_BLk5gTAZ1eXDY5HNqf73DuCM4Vcs5o6RfeRd6ooaep2oYH82wB38O4y99Zb5ciaNh0gCQ',
    'content-type': 'application/json',
    'origin': 'https://console.whistic.com',
    'priority': 'u=1, i',
    'referer': 'https://console.whistic.com/',
    'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-site',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
    'x-xsrf-token': 'eyJhbGciOiJIUzUxMiJ9.eyJzdWIiOiJjYjIxMmUyYTk2OWNlZWQzMjBmOWZhZWMwZDBmM2I2MDY5NDdlMDFhZDlhZDk1MWRhMTNmODgyOTdhYzQzY2ViIiwiY3NyZlRva2VuIjoiYzM1N2QwODktZmVhYy00ZTQwLThiNWQtNzQyNzI2MmY5ZmE2IiwiZXhwIjoxNzc2NDk4MTcxfQ.fHR0XchVEkHKdeFXSydyIN4_P20xtciQHnN1WK5Sv-vYAob2swk6lu-CZsSaFqP01O_KIK_kB8RKCTE21gVaEw',
    # 'cookie': '_gcl_au=1.1.1833094368.1776494226; _ga=GA1.1.185984739.1776494229; __hstc=1538670.8b058832bf634379f2cdc3813fccefc0.1776494241962.1776494241962.1776494241962.1; hubspotutk=8b058832bf634379f2cdc3813fccefc0; __hssrc=1; _fbp=fb.1.1776494243659.124705424293767999; _rdt_uuid=1776494217205.4455183b-8d76-487a-b4ef-4cd894acf3b0; __hssc=1538670.5.1776494241962; _ga_M04DPY0TKV=GS2.1.s1776494228$o1$g1$t1776494381$j60$l0$h0; _rdt_pn=:225~f09ecc32185a5225a9f93e126fc2545178666ddedfc40a58f866f4392a264aa7|225~bdd28664799a5dc5b357e9b36f312f6ee77f379a71e618b4333aa917d037c2a0|175~b3d7abf12e7900ca92e05a9c800f0bc7aa01d3dd4273d180d668eb616b5f8738; OAUTH_TOKEN=eyJraWQiOiI3NjQ0MDI4ZS0yNTE3LTQxYWYtOGI3ZS1kMmMxOGU1YzE3ODQiLCJhbGciOiJFZERTQSJ9.eyJpc3MiOiJodHRwczovL3NlcnZpY2Uud2hpc3RpYy5jb20vb2F1dGgiLCJzdWIiOiJjMWU4MGZkNS1hOTI0LTQ4YjMtOWE2Zi0xNzE5M2IxMjU0NWIiLCJ1c2VyLWNvbnRleHQiOiJcdTAwMGJcbiRhODQ4NGE1Ny00YjA0LTQyZmEtYmNhZS1kOTllZmJiMjdjYjRcZlx1MDAxMlx1MDAxNG5pcmFqQHBhbmdlYWNoZW0uY29tXHUwMDE4XHUwMDAxIFx1MDAwMChcdTAwMDEwXGYwXHUwMDA3O1x1MDAwYlxuJGNmMTA2MDE4LTE3OTctNGRiMS05NmMzLTExNmRlM2UyMDgwM1xmXHUwMDEzXGJcdTAwMDBcdTAwMTJcdTAwMTNjb25zb2xlLndoaXN0aWMuY29tXHUwMDE0XHUwMDFhXHUwMDE4cGFuZ2VhIGNoZW1pY2FscyBwdnQgbHRkKlx1MDAwZXBhbmdlYWNoZW0uY29tMCMwKDxDXHUwMDBiXG4kY2YxMDYwMTgtMTc5Ny00ZGIxLTk2YzMtMTE2ZGUzZTIwODAzXGZcdTAwMTNcdTAwMTJcdTAwMTNjb25zb2xlLndoaXN0aWMuY29tXHUwMDE0REpcdTAwMWJodHRwczovL2NvbnNvbGUud2hpc3RpYy5jb20iLCJleHAiOjE3NzY0OTgxNzEsImlhdCI6MTc3NjQ5NDU3MSwiaXNzdWUtaW5zdGFudCI6MTc3NjQ5NDU3MTMwNn0.VEsZejnzZU0dwrsTPbRPZzfbs8pg62hN2mHXhZgxuc-TmIMeBGbY20BF-oO7zD0k7Ukmfom3pAYj8EdbnLuIDA; XSRF-TOKEN=eyJhbGciOiJIUzUxMiJ9.eyJzdWIiOiJjYjIxMmUyYTk2OWNlZWQzMjBmOWZhZWMwZDBmM2I2MDY5NDdlMDFhZDlhZDk1MWRhMTNmODgyOTdhYzQzY2ViIiwiY3NyZlRva2VuIjoiYzM1N2QwODktZmVhYy00ZTQwLThiNWQtNzQyNzI2MmY5ZmE2IiwiZXhwIjoxNzc2NDk4MTcxfQ.fHR0XchVEkHKdeFXSydyIN4_P20xtciQHnN1WK5Sv-vYAob2swk6lu-CZsSaFqP01O_KIK_kB8RKCTE21gVaEw; INITIAL_LOGIN=true',
}


        os.chdir("..")
        self.page_save_path=os.path.join(os.getcwd(),rf"whistic_trust_center_page_save")
        os.makedirs(self.page_save_path,exist_ok=True)

        self.all_product_data=[]

    @classmethod
    def from_crawler(cls, crawler, *args, **kwargs):
        spider=super(DataSpider,cls).from_crawler(crawler, *args, **kwargs)
        crawler.signals.connect(spider.close, signal=signals.spider_closed)
        return spider


    def start_requests(self):
            file_path = os.path.join(self.page_save_path, rf'{0}.json')
            if os.path.exists(file_path):
                yield scrapy.FormRequest(rf"File:///{file_path}",
                                         meta={"page_no":0, "p_no": 0},
                                         dont_filter=True,
                                         callback=self.parse)
            else:

                url = "https://graphql.whistic.com/"
                json_data = {
                    'operationName': 'SearchTrustCatalog',
                    'variables': {
                        'afterCursor': '1WHISTICSEPERATORIBM CloudWHISTICSEPERATORCloud Pak for Data System (Infrastructure Automation)',
                        'search': 'tcFilter=Vendor Name',
                        'size': 25,
                        'guid': '9206f9e7-b994-4fbd-9521-7f2cc52cdbc6',
                        'endIndex': 0,
                        'page': 0
                    },
                    'query': 'query SearchTrustCatalog($search: String, $afterCursor: String, $size: Int, $guid: String, $page: Int, $endIndex: Int) {\n  searchTrustCatalog(search: $search, afterCursor: $afterCursor, size: $size, guid: $guid, page: $page, endIndex: $endIndex) {\n    totalFiltered\n    pageInfo {\n      guid\n      hasNextPage\n      endCursor\n      page\n      endIndex\n      __typename\n    }\n    profiles {\n      companyName\n      companyIdentifier\n      vendorIdentifier\n      profileIdentifier\n      companyUrl\n      companyLogoUrl\n      service\n      industry\n      description\n      inVendorCatalog\n      managed\n      isWhisticReady\n      rank\n      lastUpdatedDate\n      ndaIdentifier\n      hasWebSources\n      crowdConfidenceScore {\n        score\n        rating\n        color\n        __typename\n      }\n      riskReconData {\n        overallRating\n        ratings {\n          category\n          rating\n          __typename\n        }\n        __typename\n      }\n      safebaseData {\n        documentId\n        name\n        categoryType\n        itemType\n        lastRefreshed\n        deleted\n        productName\n        productSlug\n        __typename\n      }\n      profileObjectDetails {\n        name\n        type\n        features\n        profileIdentifier\n        requestApprovalRequired\n        lastUpdatedDate\n        startDate\n        logoUrl\n        status\n        completionDate\n        version\n        ndaIdentifier\n        __typename\n      }\n      bitSightRatings {\n        rating\n        range\n        color\n        date\n        industryPercentile\n        __typename\n      }\n      analytics {\n        pageInfoGuid\n        page\n        index\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n}\n',
                }

                yield scrapy.Request(
                        url=url,
                        method="POST",
                        headers=self.headers,
                        cookies=self.cookies,
                        body=json.dumps(json_data),
                        meta={"page_no": 0, "p_no": 0, "file_path": file_path, "total_product": 0},
                        dont_filter=True,
                        callback=self.parse
                    )






    def parse(self, response,**kwargs):
        if response.status==200:
            p_no=response.meta['p_no']
            page_no=response.meta['page_no']
            try:
                file_path=response.meta['file_path']
                with open(file_path,"w",encoding='utf-8')as fp:
                    json.dump(response.json(),fp,indent=4)
            except:
                pass

            print(rf"page : {page_no+1} fetched successfully....")
            try:

                json_dic=response.json()
                try:
                    all_profile=json_dic['data']['searchTrustCatalog']['profiles']
                except:
                    all_profile=[]
                    pass

                if all_profile:
                    for profile in all_profile:
                        product_dic={}
                        try:
                            product_dic['companyName']=profile['companyName']
                            product_dic['companyUrl']=profile['companyUrl']
                            product_dic['companyLogoUrl']=profile['companyLogoUrl']
                            product_dic['service']=profile['service']
                            product_dic['description']=profile['description']

                            product_dic['crowdConfidenceScore']=profile['crowdConfidenceScore']['score']

                            product_dic['crowdConfidenceRating'] = profile['crowdConfidenceScore']['rating']

                            new_project=[]
                            for project in profile['profileObjectDetails']:
                                del project['profileIdentifier']
                                del project['ndaIdentifier']
                                del project['__typename']
                                new_project.append(project)

                            product_dic['profileObjectDetails']=new_project

                            self.all_product_data.append(product_dic)
                            p_no+=1

                        except:
                            p_no += 1
                            pass
                    print(rf"Total product : {p_no}")

                try:
                    total_product=response.meta['total_product']
                except:
                    total_product=json_dic['data']['searchTrustCatalog']['totalFiltered']


                if p_no<=total_product:

                    file_path = os.path.join(self.page_save_path, rf'{page_no+1}.json')
                    if os.path.exists(file_path):
                        yield scrapy.FormRequest(rf"File:///{file_path}", meta={"page_no": page_no+1, "p_no": p_no,"total_product":total_product},
                                                 dont_filter=True,
                                                 callback=self.parse)
                    else:

                        url = "https://graphql.whistic.com/"
                        json_data = {
                            'operationName': 'SearchTrustCatalog',
                            'variables': {
                                'afterCursor': '1WHISTICSEPERATORIBM CloudWHISTICSEPERATORCloud Pak for Data System (Infrastructure Automation)',
                                'search': 'tcFilter=Vendor Name',
                                'size': 25,
                                'guid': '9206f9e7-b994-4fbd-9521-7f2cc52cdbc6',
                                'endIndex': p_no,
                                'page': page_no+1,
                            },
                            'query': 'query SearchTrustCatalog($search: String, $afterCursor: String, $size: Int, $guid: String, $page: Int, $endIndex: Int) {\n  searchTrustCatalog(search: $search, afterCursor: $afterCursor, size: $size, guid: $guid, page: $page, endIndex: $endIndex) {\n    totalFiltered\n    pageInfo {\n      guid\n      hasNextPage\n      endCursor\n      page\n      endIndex\n      __typename\n    }\n    profiles {\n      companyName\n      companyIdentifier\n      vendorIdentifier\n      profileIdentifier\n      companyUrl\n      companyLogoUrl\n      service\n      industry\n      description\n      inVendorCatalog\n      managed\n      isWhisticReady\n      rank\n      lastUpdatedDate\n      ndaIdentifier\n      hasWebSources\n      crowdConfidenceScore {\n        score\n        rating\n        color\n        __typename\n      }\n      riskReconData {\n        overallRating\n        ratings {\n          category\n          rating\n          __typename\n        }\n        __typename\n      }\n      safebaseData {\n        documentId\n        name\n        categoryType\n        itemType\n        lastRefreshed\n        deleted\n        productName\n        productSlug\n        __typename\n      }\n      profileObjectDetails {\n        name\n        type\n        features\n        profileIdentifier\n        requestApprovalRequired\n        lastUpdatedDate\n        startDate\n        logoUrl\n        status\n        completionDate\n        version\n        ndaIdentifier\n        __typename\n      }\n      bitSightRatings {\n        rating\n        range\n        color\n        date\n        industryPercentile\n        __typename\n      }\n      analytics {\n        pageInfoGuid\n        page\n        index\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n}\n',
                        }

                        yield scrapy.Request(
                            url=url,
                            method="POST",
                            headers=self.headers,
                            cookies=self.cookies,
                            body=json.dumps(json_data),
                            meta={"page_no": page_no+1, "p_no": p_no,"file_path":file_path,"total_product":total_product},
                            dont_filter=True,
                            callback=self.parse
                        )
                else:
                    self.save_data()
            except Exception as e:
               self.save_data()
               pass

    def save_data(self):

        if not self.all_product_data:
            self.logger.warning("No data to save!")
            return

        clean_data = []

        for row in self.all_product_data:
            new_row = {}
            for k, v in row.items():
                # 🔥 FIX: convert list/dict to string
                if isinstance(v, (list, dict)):
                    new_row[k] = json.dumps(v, ensure_ascii=False)
                else:
                    new_row[k] = v
            clean_data.append(new_row)

        df = pd.DataFrame(clean_data)

        # fix column names
        df.columns = df.columns.astype(str).str.upper()

        # 🔥 NOW safe
        df = df.drop_duplicates()

        df.to_excel("Whistic_Trust_Center_Data.xlsx", index=False)

        with open("Whistic_Trust_Center_Data.json", "w", encoding='utf-8') as fp:
            json.dump(self.all_product_data, fp, indent=4, ensure_ascii=False)

        self.logger.info("Excel & Json File Generated Successfully")


    def close(self, reason):
        self.save_data()




if __name__ == '__main__':
    execute(rf"scrapy crawl data".split())