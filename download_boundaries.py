import requests
import json

# Download Malaysia state boundaries from public source
url = 'https://raw.githubusercontent.com/dosm-malaysia/data-open/main/datasets/geodata/administrative_1_state.geojson'

print('Downloading Malaysia state boundaries...')
response = requests.get(url)

if response.status_code == 200:
    with open('data/geospatial/malaysia_states.geojson', 'w') as f:
        json.dump(response.json(), f)
    print('Downloaded: data/geospatial/malaysia_states.geojson')
else:
    print(f'Error: {response.status_code}')
    print('Using alternative source...')
    # Fallback: create basic boundaries
