languages=['shona','english','french','spanish']
print(languages)
print(languages[0])
print(languages[-1])
print(languages[0].title())
message="My first language is " + languages[0].title() + "."
print(message)
languages[0]='ndebele'
print(languages)
languages=['shona','english','french','spanish']
print(languages)
languages.append('ndebele')
print(languages)
languages=[]
languages.append('shona')
languages.append('english')
languages.append('french')
languages.append('spanish')
print(languages)
languages.insert(0,'ndebele')
print(languages)
del languages[0]
languages=['shona','english','french','spanish']
print(languages)
popped_language=languages.pop()
print(languages)
print(popped_language)
print("The last language i learnt was " + popped_language.title() + ".")
first_language=languages.pop(0)
print("My first language was " + first_language.title() + ".")
languages=['shona','english','french','chinese']
print(languages)
languages.remove('english')
print(languages)
languages=['shona','english','chinese','french']
print(languages)
languages.sort()
print(languages)
languages=['shona','ndebele','english','chinese']
print(languages)
languages.sort(reverse=True)
print(languages)
languages=['shona','english','ndebele','chinese']
print("\nHere is the original list:")
print(languages)
print("\nHere is the sorted list:")
print(sorted(languages))
print("\nHere is the original list again:")
print(languages)
languages.reverse()
print(languages)
len(languages)