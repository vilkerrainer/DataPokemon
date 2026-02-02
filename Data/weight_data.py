from Data.raw_data.get_data import get_pokemon_data_by_name, get_pokemon_name_by_id

def clean_weight_data(id):
    weights = {}
    raw_weight_data = get_pokemon_data_by_name(id)["weight"]
    weights[get_pokemon_name_by_id(id)] = {
        "weight": raw_weight_data
    }

    return weights