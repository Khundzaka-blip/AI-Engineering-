def convert_to_snake(text):
    snake_case = ""
    for letter in text:
        if letter.isupper():
            snake_case += "_" + letter.lower()
        else:
            snake_case += letter
    return snake_case.lstrip("_")

print(convert_to_snake("HelloWorld")) 
print(convert_to_snake("ConvertToSnakeCase"))
print(convert_to_snake("ThisIsAnExample"))
print(convert_to_snake("FirstName"))