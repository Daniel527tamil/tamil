# crops.py

import json

class CropDatabase:

    def __init__(self, file_path="crops.json"):
        self.file_path = file_path
        self.crops = self.load_crops()

    def load_crops(self):
        try:
            with open(self.file_path, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return {}

    def get_crop(self, crop_name):
        crop_name = crop_name.lower()
        return self.crops.get(crop_name, "Crop not found")

    def search_crop(self, keyword):
        results = []
        keyword = keyword.lower()

        for crop in self.crops:
            if keyword in crop:
                results.append(crop)

        return results

    def add_crop(self, name, data):
        self.crops[name.lower()] = data
        self.save()

    def save(self):
        with open(self.file_path, "w") as file:
            json.dump(self.crops, file, indent=4)

# Test run
if __name__ == "__main__":
    db = CropDatabase()

    maize = db.get_crop("maize")

    print(maize)