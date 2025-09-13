def get_word_count(book_content):
    word_list = book_content.split()
    return len(word_list) 


def character_count(book_content):
    character_map = {}
    for character in book_content.lower():
        if character in character_map:
            character_map[character] += 1
        else:
            character_map[character] = 1
    return character_map

def sort_on(items):
    return items["num"]

def sort_dictionaries(character_dict):
    sorted_list = []
    for key, value in character_dict.items():
        sorted_list.append({"char": key, "num": value})    
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list


