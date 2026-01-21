import nltk
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')
sentence="i am running"
tokens=nltk.word_tokenize(sentence)
tags=nltk.pos_tag(tokens)
print(tags)