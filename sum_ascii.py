def sum_ascii(names):

    if not names:
        return "Names cannot be an empty list"

    highest_name = ""
    highest_score = 0

    for name in names:
        current_score = 0

        for char in name:
            current_score += ord(char)
            
        if current_score > highest_score:
            highest_score = current_score
            highest_name = name

    return highest_name

print(sum_ascii(['John', 'Amy', 'Priyanka']))

def test_if_names_is_not_empty():
    assert sum_ascii([]) == "Names cannot be an empty list"