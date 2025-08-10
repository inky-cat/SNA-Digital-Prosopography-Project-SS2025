import json
import pandas as pd
import os
from itertools import combinations


def load_char_ids():
    if not os.path.exists('got_nodes3.xlsx'): #change number of season here
        raise FileNotFoundError("Use extract_nodes.py")

    df = pd.read_excel('got_nodes3.xlsx') #change number of season here
    return dict(zip(df['Label'], df['Id']))


def process_episodes(char_to_id):
    edges = []

    for filename in sorted(f for f in os.listdir('.')
                           if f.endswith('.json') and f.startswith('3')): #change number of season here
        with open(filename, 'r', encoding='utf-8') as f:
            episode = json.load(f)
            for location in episode.values():
                for event in location:
                    participants = list(set(event["participants"]))
                    for char1, char2 in combinations(participants, 2):
                        pair = tuple(sorted((char1, char2)))
                        edges.append({
                            "Source": char_to_id[pair[0]],
                            "Target": char_to_id[pair[1]],
                            "Type": "Directed",
                            "Weight": 1,
                            "Name1": pair[0],
                            "Name2": pair[1]
                        })

    return pd.DataFrame(edges)


def aggregate_edges(df):
    return df.groupby(['Source', 'Target', 'Type', 'Name1', 'Name2'])['Weight'].sum().reset_index()


if __name__ == "__main__":
    try:
        char_to_id = load_char_ids()
        edges_df = process_episodes(char_to_id)
        edges_agg = aggregate_edges(edges_df)
        edges_agg.to_excel('got_edges3.xlsx', index=False) #change number of season here
        print(f" {len(edges_agg)} interactions were saved in got_edges3.xlsx") #change number of season here
    except Exception as e:
        print(f"Error: {str(e)}")