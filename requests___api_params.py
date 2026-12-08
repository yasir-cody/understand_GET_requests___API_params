import requests
import sys
sys.stdout.reconfigure(encoding='utf-8')




# Version - 1
response = requests.get('https://api.github.com')

print(response)






# Version - 2
response = requests.get('https://api.github.com')

data = response.json()

print(data['current_user_url'])







# Version - 3
payload = {'q' : 'javascript'}

response = requests.get('https://api.github.com/search/repositories', params=payload)

data = response.json()

print(data)







# Version - 4
payload = {'q' : 'javascript'}

response = requests.get('https://api.github.com/search/repositories', params=payload)

data = response.json()

print(data['total_count'])
