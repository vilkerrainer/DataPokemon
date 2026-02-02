import requests

"""
Hello, this api has a limit of 1025 pokemons, 
then use max id of 1024 (02/02/2026), thanks.
"""

#Get pokemon names by Id
def get_pokemon_name_by_id(id: int):
    api_name = requests.get("https://pokeapi.co/api/v2/pokemon/?offset=0&limit=1025")
    data_name = api_name.json()
    pokemon_name = data_name["results"][id]["name"]
    return pokemon_name

#Get pokemon data by Id
def get_pokemon_data_by_name(id: int):
    name  = get_pokemon_name_by_id(id)
    api_data = requests.get(f"https://pokeapi.co/api/v2/pokemon/{name}")
    data_pokemon = api_data.json()
    return data_pokemon

def get_pokemon_species_by_id(id: int):
    name  = get_pokemon_name_by_id(id)
    api_species = requests.get(f"https://pokeapi.co/api/v2/pokemon-species/{name}")
    data_species = api_species.json()
    return data_species
