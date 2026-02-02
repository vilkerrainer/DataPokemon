from Data.type_data import clean_type_data
from Data.gen_data import clean_gen_data
from Data.weight_data import clean_weight_data
import json

id = 0
print(json.dumps(clean_type_data(id), indent=4))
print(json.dumps(clean_weight_data(id), indent=4))
print(json.dumps(clean_gen_data(id), indent=4))