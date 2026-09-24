s = "Was it a car or a cat I saw?"

s_one = "".join([char for char in s if not char.isalnum() and not char.isspace()])

s_two = []

for c in s[::-1]:
     s_two.append(c)

s_three = "".join(s_two)


