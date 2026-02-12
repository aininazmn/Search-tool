### indexer.py ###
import re
import json
from collections import defaultdict

def tokenize(text):
    return re.findall(r'\b\w+\b', text)

def build_index(pages):
    index = defaultdict(lambda: defaultdict(int))
    full_texts = {}

    for page_id, text in pages.items():
        words = tokenize(text)
        full_texts[page_id] = ' '.join(words)
        for word in words:
            index[word][page_id] += 1

    return dict(index), full_texts

def save_index(index, full_texts, id_to_url, prefix="index"):
    with open(f"{prefix}.json", "w") as f:
        json.dump(index, f, indent=2)
    with open("full_texts.json", "w") as f:
        json.dump(full_texts, f)
    with open("url_map.json", "w") as f:
        json.dump(id_to_url, f)

def load_index():
    with open("index.json", "r") as f:
        index = json.load(f)
    with open("full_texts.json", "r") as f:
        full_texts = json.load(f)
    with open("url_map.json", "r") as f:
        id_to_url = json.load(f)
    return index, full_texts, id_to_url
