import os
import requests


def show_image(url):
    response = requests.get(url, verify=False)
    path = os.path.abspath("image.png")
    with open(path, "wb") as f:
        f.write(response.content)
    print("התמונה נשמרה כאן:", path)

#pikachu
# pokemon_name= input("enter a pokemon name: ")
# url = "https://pokeapi.co/api/v2/pokemon"
# r= requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}", verify=False)
# pic = r.json()["sprites"]["front_default"]
# show_image(pic)

#canada
# nation_name = input("enter a nation: ")
# import requests
# response = requests.get(
#   f'https://api.restcountries.com/countries/v5?q={nation_name}',
#   headers={'Authorization': ''},verify=False
# )
# p= response.json()["data"]["objects"][0]["flag"]["url_png"]
# show_image(p)
# heders={"Authorization":""}
# res = requests.get("https://api.github.com/rate_limit",headers= heders)
# print(res.json())
#

