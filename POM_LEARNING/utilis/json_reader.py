import json
import os

def read_json():
    file_path = os.path.join("data_pom", "login_datapom.json")
    with open(file_path, "r") as file:
        return json.load(file)