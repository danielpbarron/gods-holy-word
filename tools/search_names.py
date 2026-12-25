# The names that the search page doesn't take for misspellings (Daniel 2026-12-25: "christmas" was searched as "christian").
#   docs/data/search-names.json  {"from": where the words come from, "w": "aachen aaliyah ..."}
# Names in the American English spelling dictionary made from SCOWL (free for any use with its notice). Left out: names that are
# in our verses or in docs/data/near/, since search.js knows those already. near/ has the ordinary words, without names.
# Not run by cachebust.py. Usage, with the folder of the npm package dictionary-en unpacked:
#   python3 tools/search_names.py <folder>/index.dic
import glob, json, os, re, sys

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'data'))


def build(dic):
    verses = ' '.join(x[3].lower() for x in json.load(open(f'{D}/search-verses.json', encoding='utf-8'))['v'])
    near = set()
    for f in glob.glob(f'{D}/near/*.json'):
        near |= set(json.load(open(f, encoding='utf-8')))
    words = {line.strip().split('/')[0] for line in open(dic, encoding='utf-8')}
    names = sorted(w for w in {w.lower() for w in words if re.fullmatch('[A-Z][a-z]{3,}', w)} if w not in near and w not in verses)
    notice = ('English Hunspell dictionary en_US, derived from SCOWL (wordlist.sourceforge.net), Copyright 2000-2018 by Kevin Atkinson. '
              'Permission to use, copy, modify, distribute and sell these word lists for any purpose is granted without fee, provided '
              'that this copyright notice appears in all copies. Provided "as is" without express or implied warranty.')
    json.dump({'from': notice, 'w': ' '.join(names)}, open(f'{D}/search-names.json', 'w', encoding='utf-8'), separators=(',', ':'))
    return len(names)


if __name__ == '__main__':
    print('names:', build(sys.argv[1]))
