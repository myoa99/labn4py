s = input("Введите строку: ")
first_space_index = s.find(' ')
imya = s[:first_space_index]
s = s[first_space_index + 1:]
second_space_index = s.find(' ')
otchestvo = s[:second_space_index]
s = s[second_space_index + 1:]
result = s + " " + imya[0] + "." + otchestvo[0] + "."
print(result)