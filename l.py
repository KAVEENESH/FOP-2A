a=open('l.txt','x')
a.close()
import os
print('checking')
if os.path.exists('lf.txt'):
    print('exists')
else :
    print('not existing')
a=open('lf.txt','w')
a.write('hi The identity of the longest word in English depends on the definition of word and of length.Words may be derived naturally from the languages roots or formed by coinage and construction. Additionally, comparisons are complicated because place names may be considered words, technical terms may be arbitrarily long, and the addition of suffixes and prefixes may extend the length of words to create grammatically correct but unused or novel words. Different dictionaries include and omit different words.')
a.close()
os.remove('gh.txt')
os.rmdir('p')