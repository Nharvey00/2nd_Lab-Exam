class mating_game:
    FLAMES = {'F': 'Friendship', 'L': 'Love', 'A': 'Affection', 'M': 'Marriage', 'E': 'Enemy', 'S': 'Sibling'}

    def __init__(self, name1, name2):
        self.name1 = name1
        self.name2 = name2

    def remove_common_letters(self):
        list1 = list(self.name1.lower().replace(" ", ""))
        list2 = list(self.name2.lower().replace(" ", ""))

        for letter in list(list1):
            if letter in list2:
                list1.remove(letter)
                list2.remove(letter)
        return len(list1) + len(list2)

    def _eliminate(self, count):
        flames = ['F', 'L', 'A', 'M', 'E', 'S']
        index = 0
        while len(flames) > 1:
            index = (index + count - 1) % len(flames)
            flames.pop(index)
        return flames[0]

    def calculate(self):
        count = self.remove_common_letters()
        if count == 0:
            return "Not compatible! Single forever </3"
        return self.FLAMES[self._eliminate(count)]

def remove_common_letters(string1, string2):

    set1 = set(string1)
    set2 = set(string2)

    common_chars = set1.intersection(set2)

    new_string1 = "".join(char for char in string1 if char not in common_chars)
    new_string2 = "".join(char for char in string2 if char not in common_chars)

    return new_string1, new_string2

print(" FLAMES - Mating Game by Morong hehehe")
print("-" * 40)
print()
name1 = input("Enter first name: ")
name2 = input("Enter second name: ")
game = mating_game(name1, name2)
n1, n2 = remove_common_letters(name1, name2)
print()
print("Your name: ", str(name1))
print("Crush name: ", str(name2))
print(f"Your name remaining: '{n1}'")
print(f"Your crush name remaining: '{n2}'")

print(f"Result: {game.calculate()}")
print()

