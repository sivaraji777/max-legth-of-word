#max length of word
a=input('enter something:')
words=a.split()
maxlen=0
for word in words:
    if len(word)>maxlen:
        maxlen=len(word)
print('max length of word:',maxlen)
#end of the program