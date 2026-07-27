import requests
r = requests.get("https://jsonplaceholder.typicode.com/posts/1",verify= False)
print(r.status_code)
print(r.json())

params = {"userId": 1, "_limit": 5}
url = "https://jsonplaceholder.typicode.com/post"
r = requests.get(url, params=params,verify=False)
print(r.url)
print(r.json())

def posts(n):
    url = f"https://jsonplaceholder.typicode.com/posts/{n}"
    r = requests.get(url,verify=False)
    m= r.json()["title"]
    return m
print(posts(3))

url="https://httpbin.org/headers"
headers = {"Accept": "application/json","Authorization": "1234sdcgf"}
r= requests.get(url, headers=headers,verify=False)
print(r.text)

data ={"title":"catz" ,"body":"soldier","userid":"4"}
url = "https://jsonplaceholder.typicode.com/posts"
r= requests.post(url, json=data,verify=False)
print(r.status_code)

id_post ="?userId=2"
url ="https://jsonplaceholder.typicode.com/posts?userId=2"
params= requests.get(url,verify= False)
high = max(params.json(),key= lambda p: p["id"])
print(high["title"])
id = high["id"]
post =f"https://jsonplaceholder.typicode.com/posts/{id}"
r2 = requests.get(url = post,verify=False)
print(r2.json())






