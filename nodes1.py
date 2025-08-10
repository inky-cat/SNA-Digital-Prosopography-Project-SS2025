import json
import pandas as pd
import os
from collections import OrderedDict


def get_unique_characters():
    characters = OrderedDict()
    char_id = 1

    for filename in sorted(f for f in os.listdir('.')
                         if f.endswith('.json') and f.startswith('3')): #change number of season here
        with open(filename, 'r', encoding='utf-8') as f:
            episode = json.load(f)
            for location in episode.values():
                for event in location:
                    for participant in event["participants"]:
                        if participant not in characters:
                            characters[participant] = char_id
                            char_id += 1
    return characters


def save_nodes(characters):
    df = pd.DataFrame([{"Id": v, "Label": k} for k, v in characters.items()])
    df.to_excel('got_nodes3.xlsx', index=False) #change number of season here
    print(f" {len(characters)} characters were saved in got_nodes3.xlsx") #change number of season here
    return characters


if __name__ == "__main__":
    chars = get_unique_characters()
    save_nodes(chars)