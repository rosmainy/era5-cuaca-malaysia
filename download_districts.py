import requests
import json
import os

os.makedirs('data/geospatial', exist_ok=True)

# Download Malaysia district boundaries
url = 'https://raw.githubusercontent.com/dosm-malaysia/data-open/main/datasets/geodata/administrative_2_district.geojson'

print('Downloading Malaysia district boundaries...')
response = requests.get(url)

if response.status_code == 200:
    with open('data/geospatial/malaysia_districts.geojson', 'w', encoding='utf-8') as f:
        json.dump(response.json(), f, ensure_ascii=False)
    print('Downloaded: data/geospatial/malaysia_districts.geojson')
else:
    print(f'Error: {response.status_code}')
    print('Trying alternative source...')
    
    # Alternative: state level only
    url2 = 'https://raw.githubusercontent.com/dosm-malaysia/data-open/main/datasets/geodata/administrative_1_state.geojson'
    response2 = requests.get(url2)
    if response2.status_code == 200:
        with open('data/geospatial/malaysia_districts.geojson', 'w', encoding='utf-8') as f:
            json.dump(response2.json(), f, ensure_ascii=False)
        print('Downloaded state boundaries as fallback')
