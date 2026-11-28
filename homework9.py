import requests
res_parse_list = []
response = requests.get('http://books.toscrape.com/')
response_text= response.text
response_parse = response_text.split('title="')

for parse_elem in response_parse[1:]:
        res_parse_list.append(parse_elem.split('"')[0])
print(res_parse_list)