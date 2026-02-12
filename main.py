### main.py ###
from crawler import crawl_all_pages
from indexer import build_index, save_index, load_index
from commands import handle_print, handle_find

index = {}
full_texts = {}
id_to_url = {}

print("Welcome to the search tool.")
print("Commands: build, load, print <word>, find <phrase>, quit")

while True:
    command = input(">> ").strip()

    if command == "build":
        pages, id_to_url, url_to_id = crawl_all_pages()
        index, full_texts = build_index(pages)
        save_index(index, full_texts, id_to_url)
        print("Index built and saved.")

    elif command == "load":
        index, full_texts, id_to_url = load_index()
        print("Index loaded.")

    elif command.startswith("print "):
        if not index:
            print("Please load or build the index first.")
        else:
            _, word = command.split(" ", 1)
            handle_print(index, id_to_url, word)

    elif command.startswith("find "):
        if not index:
            print("Please load or build the index first.")
        else:
            _, phrase = command.split(" ", 1)
            handle_find(index, full_texts, id_to_url, phrase)

    elif command in ("quit", "exit"):
        print("Goodbye!")
        break

    else:
        print("Unknown command. Use build, load, print <word>, find <phrase>, or quit.")