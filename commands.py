### commands.py ###
def handle_print(index, id_to_url, word):
    word = word.lower()
    if word in index:
        for page_id, count in index[word].items():
            url = id_to_url.get(page_id, "Unknown URL")
            print(f"  {url}: {count} time(s)")
    else:
        print(f"'{word}' not found in index.")

def handle_find(index, full_texts, id_to_url, phrase):
    words = phrase.lower().split()
    matches = {}
    phrase_match_ids = []

    for word in words:
        if word not in index:
            continue
        for page_id, count in index[word].items():
            if page_id not in matches:
                matches[page_id] = {'count': 0, 'words': set()}
            matches[page_id]['count'] += count
            matches[page_id]['words'].add(word)

    for page_id in matches:
        if phrase in full_texts.get(page_id, ''):
            phrase_match_ids.append(page_id)

    def rank_key(item):
        return (page_id in phrase_match_ids, len(item[1]['words']), item[1]['count'])

    ranked = sorted(matches.items(), key=rank_key, reverse=True)

    if ranked:
        for page_id, data in ranked:
            url = id_to_url.get(page_id, "Unknown URL")
            match_type = "Exact phrase" if page_id in phrase_match_ids else (
                "All words" if len(data['words']) == len(words) else "Partial match")
            print(f"{url}")
            print(f"  -> Match: {match_type}, Words matched: {len(data['words'])}/{len(words)}, Total count: {data['count']}")
    else:
        print("No matches found.")