translations = {
  "hello":"hola",
  "thank you":"gracias",
  "sorry":"lo siento",
  "bye":"adiós"
}
 
done = False

print('Type "done" at any time to exit')

while not done:
  word = input("Type a word in English to translate:")
  word = word.lower()

  if word == "done":
    done = True 
  elif word in translations:
    print(translations[word])
  else:
    print("Translation not available")
    
