from Data.raw_data.get_data import get_pokemon_data_by_name, get_pokemon_name_by_id

def clean_type_data(id):

    #Initialize variables
    types = {}
    raw_type_data = get_pokemon_data_by_name(id)["types"]

    # If raw type has one type, execute this
    if (len(raw_type_data) == 1):
        type_1 = raw_type_data[0]["type"]["name"]
        types[get_pokemon_name_by_id(id)] = {
                "Type 1": f"{type_1}"
                }
        
    # If raw type has two types, execute this
    elif (len(raw_type_data) == 2):
        type_1 = raw_type_data[0]["type"]["name"]
        type_2 = raw_type_data[1]["type"]["name"]
        types[get_pokemon_name_by_id(id)] = {
                "T1": f"{type_1}", 
                "T2": f"{type_2}",
                }    
    return types