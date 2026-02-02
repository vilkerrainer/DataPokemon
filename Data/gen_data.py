from Data.raw_data.get_data import get_pokemon_species_by_id, get_pokemon_name_by_id

def convertion_gen_to_int(raw_gen):
    gen: int
    match raw_gen:
        case "generation-i":
            gen = 1
            return gen
        case "generation-ii":
            gen = 2
            return gen
        case "generation-iii":
            gen = 3
            return gen
        case "generation-iv":
            gen = 4
            return gen
        case "generation-v":
            gen = 5
            return gen
        case "generation-vi":
            gen = 6
            return gen
        case "generation-vii":
            gen = 7
            return gen
        case "generation-viii":
            gen = 8
            return gen
        case "generation-ix":
            gen = 9
            return gen

def clean_gen_data(id: int):
    generation = {}
    raw_gen_data = get_pokemon_species_by_id(id)["generation"]["name"]
    generation[get_pokemon_name_by_id(id)] = {
        "gen": convertion_gen_to_int(raw_gen_data)
    }

    return generation

# print(clean_gen_data(0))