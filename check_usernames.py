def check_usernames(usernames):
    for username in usernames:
        if len(username) < 5 or len(username) > 20:
            return False

        for char in username:
            if not (char.islower() or char.isdigit() or char == "_"):
                return False

    return True

print(check_usernames(['dave_92', 'sam1']))
print(check_usernames(['dave_92', 'samantha1']))