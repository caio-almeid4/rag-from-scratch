from chunk import CharacterSplitting


cs = CharacterSplitting(chunk_size=55, overlap=25)

text = 'Suponha que esse seja um texto que voce ira realizar o processo de splitting.'

print(cs.split(text))