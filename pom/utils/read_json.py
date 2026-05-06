import json

def get_test_data(file_path):
    with open(file_path, 'r') as f:
        data = json.load(f)
    return data['user_credentials']