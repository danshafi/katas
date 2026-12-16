def shift_vowels(text, shift):

    shifted_text = ""
    vowels = ["a","e","i" ,"o", "u"]


    for char in text:

        if char in vowels:
            shifted_index = (vowels.index(char) + shift) % len(vowels)
            shifted_text += vowels[shifted_index]
        else:
            shifted_text += char

    return shifted_text





# test suite

def test_empty_str_input_gives_empty_string():
   # Arrange Act Assert
   assert shift_vowels("", 1) == ""

def test_single_consonant_is_not_shifted():
    assert shift_vowels("g",1) == "g"

def test_multiple_consonants_are_not_shifted():
     assert shift_vowels("gjhdf",1) == "gjhdf"

def test_shift_of_zero_changes_nothing():
    assert shift_vowels("g", 0) == "g"
    assert shift_vowels("a", 0) == "a"

def test_shift_of_a_by_1_becomes_e():
    assert shift_vowels("a", 1) == "e"

def test_shift_of_e_by_1_becomes_i():
    assert shift_vowels("e", 1) == "i"

def test_shift_of_i_by_1_becomes_o():
    assert shift_vowels("i", 1) == "o"

def test_shift_of_o_by_1_becomes_u():
    assert shift_vowels("o", 1) == "u"

def test_can_shift_vowels_by_value_greater_than_1():
    assert shift_vowels("a", 2) == "i"

def test_shift_on_u_loops_back_to_a():
    assert shift_vowels("u", 1) == "a"

def test_can_shift_multiple_chars():
    assert shift_vowels("apple", 1) == "eppli"