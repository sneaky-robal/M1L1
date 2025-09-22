meme_dict = {
            'CRINGE': 'Coś wyjątkowo dziwnego lub zawstydzającego',
            'LOL' : 'Częsta reakcja na coś zabawnego',
            'SIGMA' : 'Ktoś godny szacunku, fajny',
}
word = input('Wpisz słowo którego nie rozumiesz (użyj wielkich liter!): ')
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print('Nie znaleziono takiego słowa :(')
