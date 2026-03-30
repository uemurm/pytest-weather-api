import json
from pathlib import Path

import pytest

def load_locations():
    path = Path(__file__).parent / 'data' / 'cities.json'
    return json.loads(path.read_text(encoding='utf-8'))

ids = [f"{location['name']},{location['country']}" for location in load_locations()]

@pytest.mark.parametrize('location', load_locations(), ids=ids)
def test_retrieve_current_data_for_multiple_cities(client, location):
    """
    AC1: As a frequent flyer, I can retrieve current weather for multiple major cities.
    """
    city = location['name']
    country = location['country']
    resp = client.current_weather_by_city(city, country)

    assert resp['cod'] == 200
    assert 'coord' in resp and 'lat' in resp['coord'] and 'lon' in resp['coord']
    assert 'weather' in resp and isinstance(resp['weather'], list) and len(resp['weather']) > 0
    assert 'main' in resp and 'temp' in resp['main']
