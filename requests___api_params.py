import requests
import sys
sys.stdout.reconfigure(encoding='utf-8')




# Version - 1
response = requests.get('https://api.github.com')

print(response)




# Version - 2
## Het omzetten van een JSON-response naar een leesbare Python-dictionary,
## en een specifieke value probeer te verkrijgen door de key te benoemen; key = 'current_user_url', value = (https://api.github.com/user)

# Version - 2
response = requests.get('https://api.github.com')

data = response.json()

print(data['current_user_url'])










# Version - 3
## Via parameters extra informatie op te vragen in het aanvraag verzoek (GET-requests), om te zoeken naar repositories met de zoekterm javascript.

# Version - 3
payload = {'q' : 'javascript'}

response = requests.get('https://api.github.com/search/repositories', params=payload)

data = response.json()

print(data)









# Version - 4
## Het opvragen van 1 specifieke waarde - ['total_count'].

# Version - 4
payload = {'q' : 'javascript'}

response = requests.get('https://api.github.com/search/repositories', params=payload)

data = response.json()

print(data['total_count'])
