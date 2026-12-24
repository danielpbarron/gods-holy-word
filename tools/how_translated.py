"""The note at the bottom of every book's page on how the book was translated. tools/pages.py puts it there.

Claude's 48 books: "How this rendering was made". The text is "intro" in docs/data/<book>.json. The line on the verse numbers is added
here, from the numbers in the data (heb_shift.py), so that it can't go out of date.

Darwin's 18 books: "How this book was translated". The text is below, and not in docs/data, so that the data of his books holds nothing
but his own work. These notes are by Claude too, and the first line of each one says so. They put together what Darwin says in his
preface (docs/about/), translation notes (docs/english/) and in his footnotes to the book. What stands in quotation marks is from his book, word for
word. Beyond that they give only plain facts, such as which verses the Hebrew numbers differently. Keep to that when you change one.

How the notes for Darwin's books are written below:
  {5:5}             a link to that verse of the same book, which opens the footnotes of the verse
  {5:5!}            a link to the verse itself, for a verse whose footnotes are about something else
  {Genesis 5:5}     the same for another book
  Hebrew and Greek  are found by their letters and marked by themselves

`python3 tools/how_translated.py` prints all 66 notes as plain text, and `python3 tools/how_translated.py ruth ezra` prints those two.
"""
import html, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import heb_shift

ARTICLE = '<a class="art" href="atc/heisholygods/">He is Holy Gods</a>'

# ---- The lines that are the same in every book, or nearly so

HEBREW = ('Darwin translated {name} from the Hebrew, combining “the Biblia Hebraica Stuttgartensia (BHS), Leningrad (WTT), and Ginsburg '
          'edition of the Bomberg/Ben Chayyim Masoretic Hebrew text.”')
LXX = ' His footnotes also consider the old Greek translation, the Septuagint (LXX).'
GREEK = ('Darwin translated {name} from “The Greek New Testament According to The Majority Text, by Hodges and Farstad (2nd Edition) and '
         'the Robinson-Pierpont Majority Text (1995) with footnotes of other readings.” Those are mostly from the Critical Text (CT) and '
         'the Received Text (RT or TR).')
WRITTEN = 'footnotes point out where the Hebrew has one word written (kethib) and another read (qere).'
GODS = ('אֱלֹהִים (\'elohiym) is a plural noun and is translated “Gods” (see {Genesis 1:1}). God\'s personal name, יְהוָה, is “Yehvah” '
        '(see {Genesis 2:4}).')
PRONOUNS = ' “Pronouns referring to God are not capitalized,” because %s makes no such distinction.'
NAMES = ('“Most names are spelled as they have been handed down through the English Bibles.” The first time a name appears in the '
         'translation, a footnote gives it in %s, how it is said, and often where else it is found.')
JOSHUA = ('“The name of the Savior, Joshua, is used rather than "Jesus," since this is, or should be, His name in English; since the '
          '"Joshua" of the OT is the same exact name” (see {Matthew 1:1}).')
JUDAH = ' In the same way Judas, who betrayed him, is “Judah” (see {Matthew 1:2}).'
LORD = 'Where the Old Testament has God\'s personal name, Yehvah, the Greek has “the Lord,” ὁ κύριος.'
QUOTES = 'Footnotes compare some of them with the Hebrew and with the Septuagint (LXX), the old Greek translation.'
SAME = ('“Original language words are not always translated with the identical (same) English word. Context often weighs heavily on a '
        'proper translation for any particular word.” The footnotes often list where else a word is found and how it is translated there.')


def hebrew(more, lxx=True): return ('Hebrew text.', HEBREW + (LXX if lxx else '') + ' ' + more)
def greek(more): return ('Greek text.', GREEK + ' ' + more)
def written(many, more): return ('Written and read.', f'{many} {WRITTEN} {more}')
def gods(more): return ("God's names.", GODS + ' ' + more + PRONOUNS % 'Hebrew')
def names(more='', language='Hebrew'): return ('Names.', NAMES % language + (' ' + more if more else ''))
def joshua(): return ('“Joshua” and “Judah.”', JOSHUA + JUDAH)
def lord(more, line=LORD): return ('“Lord.”', line + ' ' + more + PRONOUNS % 'Greek')
def quotes(more): return ('Quotes from the Old Testament.', QUOTES + ' ' + more)
def words(more): return ('Words the footnotes explain.', more)
def same(more): return ('One word, several English words.', SAME + ' ' + more)


NUMBERS = 'the line on the verse numbers'   # stands for numbers() of the book in the notes below


def numbers(d):
    """The verses that the Hebrew text numbers differently. d: the data of a book of the Old Testament"""
    runs = heb_shift.stretches(d)
    says = 'and a footnote on each of those verses says how.'
    if d['slug'] == 'psalms':
        more = (f'. In {len(runs)} psalms the Hebrew text counts the title as verse 1, or as verses 1 and 2, so the verses after it are '
                f'numbered differently, {says}')
    elif runs:
        s = [f'{{{r[0][0]}:{r[0][1]}}} through {{{r[-1][0]}:{r[-1][1]}}}' for r in runs]
        s = s[0] if len(s) == 1 else ' and '.join(s) if len(s) == 2 else ', '.join(s[:-1]) + ', and ' + s[-1]
        more = f'. The {"Aramaic" if d["slug"] == "daniel" else "Hebrew"} text numbers {s} differently, {says}'
    else: more = ', and the Hebrew text numbers them the same way.'
    return 'Verse numbers.', 'Verses have the numbers of English Bibles' + more


NOTES = {
    'genesis': [
        hebrew('At {11:12}, for example, it has one more generation, Cainan.'),
        ("God's names.",
         'אֱלֹהִים (\'elohiym) is a plural noun and is translated “Gods” ({1:1}), “to distinguish it from the singular nouns” that are '
         'translated “God.” Those are אֱלוֹהַּ (\'eloah) and אֵל (\'êl), which first comes in {12:8}. The plural is “most often used in a '
         'singular context,” so 1:1 has “Gods, he created.” God\'s personal name, יְהוָה, is “Yehvah” ({2:4}), and אֲדֹנָי (\'adonây) is “My '
         'Lords” ({15:2}).' + PRONOUNS % 'Hebrew'),
        names('Some names are translated, like “House of God” for Bethel ({12:8}) and “Two Camps” for Mahanaim ({32:2}).'),
        ('Years.',
         'From the ages in the text, the footnotes count years since creation (SC), after the flood (AF), and before Christ in lunar '
         'years (BCL). Creation is 4258 BCL ({1:1}), and the flood is 1656 SC ({7:11}). “Because there are no specifics in the text '
         'regarding what time of year is indicated, these numbers may not be accurate.”'),
        same('The word for “perfect” at {6:9}, for example, is “whole” in {Leviticus 3:9!}.'),
        NUMBERS,
    ],
    'exodus': [
        hebrew('At {9:16}, for example, the Septuagint and {Romans 9:17} have “show my power in you,” and the Hebrew is more literally '
               '“show you my power.” At {21:8} he keeps the “not” that is written in the Hebrew, where others follow another reading, “for '
               'himself.”'),
        gods('He has “the Gods” where others have “judges” ({21:6}, {22:9}). At {32:4} one calf is called “your Gods,” because the Hebrew '
             'there is plural. “I am who I am” ({3:14}) can also be translated “I will be who I will be,” but the context points to “I am.”'),
        words('He has “Sea of Reeds” where others have “Red Sea” ({13:18}), “propitiatory” where others have “mercy seat” ({25:17}), “the '
              'ten things” where others have “the Ten Commandments” ({34:28}), and “cause them to smoke as incense” where others have “burn '
              'them” ({29:13}).'),
        names('Moses appears to mean “drawn out one” ({2:10}). Some names are translated, like “Bitterness” for Marah ({15:23}), and “Test” '
              'and “Contention” for Massah and Meribah ({17:7}).'),
        ('Years.',
         'The footnote at {2:2} puts the birth of Moses in 2718 SC (years since creation), 1062 AF (after the flood), and 1540 BCL '
         '(before Christ, in lunar years). “Because there are no specifics in the text regarding what time of year is indicated, these '
         'numbers may not be accurate.”'),
        same('The word for “destroyed” at {22:20}, for example, is “devotes” in {Leviticus 27:28}.'),
        NUMBERS,
    ],
    'leviticus': [
        hebrew('At {11:21} the Hebrew has “not” written and “to him” read, and he follows the reading, because “context dictates” it. At '
               '{25:30} he keeps the written “not,” where the reading would make it “which has a wall.”'),
        gods('Leviticus often repeats “I am Yehvah your Gods” ({18:2!}).'),
        words('He has “appointed times” where others have “feasts” ({23:2}), “guilt offering” where others have “trespass offering” '
              '({5:6}), and “to smoke as incense” where others have “burn” ({1:9}). Hebrew has the same word for “sin” and “sin offering,” '
              'and the context shows which it is ({4:3}). The Hebrew for “scapegoat” is “Azazel” ({16:8}).'),
        same('The word for “perfect” at {1:3!}, for example, is “whole” at {3:9!} (see the footnote at {Genesis 6:9}).'),
        NUMBERS,
    ],
    'numbers': [
        hebrew('The words at {25:19}, for example, are in the BHS but not in the WTT. The Septuagint and others have them in {26:1!}.'),
        gods('The sayings of Balaam also have the singular אֵל (\'êl), “God” ({23:8}), and “the Almighty” ({24:4}).'),
        words('He has “separate one” where others have “Nazirite” ({6:2}), “rhino” where others have “wild ox” or “unicorn” ({23:22}), and '
              '“belly” where others have “tent” ({25:8}). The word for “adversary” at {22:22} is the word used for Satan in {Job 1:6!}.'),
        names('Some names are translated, like “Well” for Beer ({21:16}), “Acacias” for Shittim ({25:1}), and “Pomegranate Breakthrough” '
              'for Rimmon Perez ({33:19}).'),
        same('At {29:1}, for example, others have “blowing the trumpets” or “shouting” for “blasting,” since “the word can mean these '
             'different things depending on context.”'),
        NUMBERS,
    ],
    'deuteronomy': [
        hebrew('At {2:9}, for example, the “not” in “Do not harass Moab” is from the Ginsburg edition. The BHS and the WTT have “to.”'),
        gods('The singular אֱלוֹהַּ (\'eloah), “God,” is first found at {32:15}. The word for “one” in “Yehvah is one” ({6:4}) is “used for '
             'two becoming one” in {Genesis 2:24!}.'),
        words('He has “the ten things” where others have “commandments” ({4:13}), and “Upright one” where others have “Jeshurun” '
              '({32:15}). At {6:5} “your strength” is more literally “your very” or “your exceedingly.”'),
        names('Some names are translated, like “White” for Laban, “Reeds” for Suph, and “Enough of Gold” for Dizahab, all in {1:1}.'),
        same('The word for “words” at {4:21}, for example, is the word for the ten “things” at {4:13}.'),
        NUMBERS,
    ],
    'joshua': [
        hebrew('The Greek title is “Joshua Nun.”'),
        written('Some', 'At {5:1}, for example, “our crossing” is written, and “their crossing” is read.'),
        gods('At {24:19} Joshua says of Yehvah, “he is holy Gods.” The footnote shows that both words are plural, and points to the article '
             f'“{ARTICLE}.” In “the Lord of all the earth” ({{3:11!}}), “Lord” is אָדוֹן (adon).'),
        words('At {3:10} he has “a living God” where others have “the living God,” because the Hebrew has no “the.” He has “the book of the '
              'Upright” where others have “Jasher” ({10:13}), and a “tongue” of gold where others have a “wedge” or a “bar” ({7:21}).'),
        names('The name Joshua itself is explained at {Exodus 17:9}. Some names are translated, like “Trouble” for Achor ({7:24}), “Town '
              'of Forests” for Kirjath Jearim ({9:17}), and “Winepress” for Gath ({11:22}).'),
        same('The word for “knives” at {5:2}, for example, is “sword” at {5:13!}.'),
    ],
    'judges': [
        hebrew('At {8:18}, for example, he has “Where,” as the Septuagint does, and others have “What kind of.”'),
        written('Some', 'At {16:18}, for example, the text has “her,” and the margin has “to me.”'),
        gods('Samson calls to “Lords Yehovih” ({16:28}), and his father says, “we have seen Gods” ({13:22!}). “Yehvah lives” is said “when '
             'taking an oath,” and others have “As the LORD lives” ({8:19}).'),
        words('He has “savior” where others have “deliverer” ({3:9}), and “separate one” where others have “Nazirite” ({13:5}). A man with '
              '“his right hand bound” is “a left-handed man” ({3:15}), and “he is covering his feet” means that he is relieving himself '
              '({3:24}).'),
        names('Some names are translated, like “Bee” for Deborah ({4:4}), “Rest” for Manoah ({13:2}), “Hill” for Gibeah ({19:12}), and '
              '“Jaw Height” for Ramath Lehi ({15:17}).'),
        same('The word for “anger” at {6:39}, for example, is “nose” in {2 Kings 19:28!}.'),
    ],
    'ruth': [
        hebrew('Ruth is the eighth book in English Bibles. In the Hebrew Bible it is the twenty-eighth, “just after Proverbs.”', lxx=False),
        written('Two', 'At {2:1} he has “acquaintance,” which is written, and “relative” is read. At {4:5} he has “I would buy,” which is '
                       'written, because it “fits the reality of Deuteronomy 25:5-10,” and “you buy” is read.'),
        gods('Naomi also says “the Almighty” ({1:20!}). “Yehvah lives” ({3:13}) is an oath (see {Judges 8:19}).'),
        words('In {1:1!} “his woman” is his wife. Hebrew has one word for both (see {Deuteronomy 21:11}). He has “so and so” where others '
              'have “friend” ({4:1}).'),
        names('Elimelech means “my God is king” ({1:2}). Some names are translated, like “House of Bread” for Bethlehem (see '
              '{Genesis 35:19}) and “Bitter” for Mara ({1:20!}).'),
        same('The word for “virtuous” at {3:11}, for example, is “valor” in {Judges 20:46!}.'),
    ],
    '1-samuel': [
        hebrew('The Greek title is “1 Kings.” At {17:8}, for example, the Hebrew has “Eat,” and the Septuagint has “Choose.”'),
        written('Many', 'At {2:3} he has “actions are not right,” which is written, and others have “by Him actions are weighed,” which is '
                        'read.'),
        gods('In “Yehvah of hosts” ({1:3}), the word for “hosts” is also the word for “armies.”'),
        words('He has “kind ones” where others have “saints” ({2:9}). At {26:15} “your lords” is plural in Hebrew, though it is said of '
              'one man. Goliath\'s height, “six cubits and a span,” is “about 9ft., 8in.” ({17:4}).'),
        names('Some names are translated, like “Fool” for Nabal ({25:3}), “Winepress” for Gath ({5:8}), and “Tooth” for Shen ({7:12}).'),
        same('The word for “discretion” at {21:13}, for example, is “taste” in {Exodus 16:31!}.'),
        NUMBERS,
    ],
    '2-samuel': [
        hebrew('The Greek title is “2 Kings.” The song in chapter 22 is also Psalm 18, and the footnotes compare the two ({22:1}, '
               '{22:33}).'),
        written('Many', 'At {12:9} he has “his eyes,” which is written, and “my eyes” is read. At {1:8} he has “I said,” which is read, '
                        'and “he said” is written.'),
        gods('David prays to “Lords Yehvih” ({7:18}). In “The Gods is alive” ({2:27}), “alive” is singular and “The Gods” is plural.'),
        names('Some names are translated, like “Man of Shame” for Ishbosheth and “Two Camps” for Mahanaim, both in {2:8}, “Lord of '
              'Breakthroughs” for Baal Perazim ({5:20}), and “Serpent” for Nahash ({17:25}).'),
        same('The word for “gazelle” at {1:19}, for example, can also be “beauty” or “glory.”'),
        NUMBERS,
    ],
    '1-kings': [
        hebrew('The Greek title is “3 Kings.” At {19:18}, for example, the Hebrew has “I left,” and the Septuagint has “I will leave.”'),
        written('Many', 'At {22:48} he has “ten” ships, which is written, and others have “made,” which is read.'),
        gods('Solomon says “my lords Yehvah” ({2:26}) and “my Lords Yehvih” ({8:53}).'),
        words('He has “at peace” where others have “loyal” or “perfect” ({8:61}). At {21:10} he keeps “blessed,” though “the context '
              'dictates it being used in a bad sense,” and others have “blasphemed.” Footnotes explain measures too: a bath “is '
              'approximately 6-10 gallons” ({7:26}).'),
        names('Some names keep their longer Hebrew form, like “Elijahu” ({17:1}) and “Obadiahu” ({18:3}), and some are translated, like '
              '“Huts” for Succoth ({7:46}).'),
        same('The word for “garrison” at {4:19}, for example, is “pillar” in {Genesis 19:26!}.'),
        NUMBERS,
    ],
    '2-kings': [
        hebrew('The Greek title is “4 Kings.” Footnotes also compare Chronicles and Isaiah where they tell of the same things ({8:26}, '
               '{20:12}).'),
        written('Many', 'At {16:6} he has “Arameans,” which is written, and others have “Edomites,” which is read. At {8:10} he has “to '
                        'him,” which is read and is in the Septuagint, and “not” is written.'),
        gods('At {17:31} the singular אֱלֹהַּ (\'eloah) is written, and he has “god” there, since it is said of idols.'),
        words('He has “the Judeans” where others have “the Jews” or “men of Judah,” and “this is the first time this term is used” '
              '({16:6}). Their language is “Judean” where others have “Hebrew” ({18:26}).'),
        names('Some names keep their longer Hebrew form, like “Hezekiahu” ({16:20}), and some are translated, like “Dove” for Jonah '
              '({14:25}) and “Rock Badger” for Shaphan ({22:3}).'),
        same('The word for “letter” at {5:5}, for example, is “book” at {1:18!}.'),
        NUMBERS,
    ],
    'matthew': [
        greek('At {5:47}, for example, the Majority Text has “friends,” and the other two have “brothers.”'),
        joshua(),
        lord('Compare {22:44} with {Psalm 110:1!}.'),
        words('He has “good news” where others have “gospel” ({4:23}), “assembly” where others have “church” ({16:18}), and “immersed” '
              '({3:6!}) where others have “baptized” (see {Luke 3:3}). A “messenger” ({1:20}) is what others call an angel, because that is '
              'what the Greek word means (see {Luke 1:11}).'),
        names(language='Greek'),
        same('The word for “history” at {1:1}, for example, can also be “genealogy” or “origin.”'),
    ],
    'mark': [
        greek('At {3:32}, for example, the Majority Text has “and your sisters,” and the Received Text does not.'),
        joshua(),
        lord('Compare {12:36!} with {Psalm 110:1!}.'),
        words('He has “immersion” ({1:4}) where others have “baptism” (see {Luke 3:3}), and “faith of God” where others have faith “in '
              'God” ({11:22}). At {7:3} the Pharisees wash “with a fist,” a word that is “only found here.”'),
        names(language='Greek'),
        same('The word for “becomes rigid” at {9:18}, for example, is “withered” at {3:1!} and “dried up” at {5:29!}.'),
    ],
    'luke': [
        greek('Verse {17:36} is only in the Received Text, and he includes it. At {2:22} the Majority Text and the Critical Text have '
              '“their purification,” and the Received Text has “her.”'),
        joshua(),
        lord('Compare {20:42!} with {Psalm 110:1!}.'),
        quotes('Compare {3:4}, for example, with {Isaiah 40:3!}.'),
        words('He has “immersion” where others have “baptism” ({3:3}), “good news” where others have “gospel” ({2:10}), and “Skull” where '
              'others have “Calvary” ({23:33}). A “messenger” ({1:11}) is what others call an angel, because that is what the Greek word '
              'means.'),
        names(language='Greek'),
        same('The word for “freedom” at {4:18}, for example, is “forgiveness” at {1:77!} and {3:3!}.'),
    ],
    'john': [
        greek('At {1:18}, for example, the Majority Text has “son,” and the Critical Text has “God.” The Critical Text puts 7:53 through '
              '{8:11!} in brackets, and the other two “include these verses” (see {7:52}).'),
        joshua(),
        lord('Compare {1:23} with {Isaiah 40:3!}.'),
        words('“God was the word” ({1:1}) keeps the order of the Greek. He has “from above” where others have “again” ({3:3}), “dwellings” '
              'where others have “mansions” ({14:2}), “drags” where others have “draws” ({6:44}), and “Israeli” where others have '
              '“Israelite” ({1:47}).'),
        names(language='Greek'),
        same('The word for “condemn” at {3:17}, for example, is “judges” at {5:22!}.'),
    ],
    'acts': [
        greek('Verses {8:37} and {15:34}, and the last words of {9:5}, are only in the Received Text, and he includes them. All three texts '
              'have those last words at {26:14!}.'),
        joshua(),
        lord('Compare {2:34!} with {Psalm 110:1!}.'),
        quotes('The words from Isaiah at {8:33}, for example, follow “the LXX and not the Hebrew.”'),
        words('He has “immersed” ({2:38!}) where others have “baptized” (see {Luke 3:3}), “assembly” where others have “church” ({2:47}), '
              '“Passover” where the KJV has “Easter” ({12:4}), and “Israelis” where others have “Israelites” ({2:22}, see {John 1:47}). At '
              '{19:32} a crowd is an “assembly” too, because it is the same Greek word.'),
        ('“The God.”', 'The Greek often has “the” before “God” and before names. In Acts he keeps it in many places, like “the Peter” and '
                       '“the God” at {12:5!}. See the footnote at {John 1:1}.'),
        names('For some places the footnotes also say where they are, like “Seleucia” ({13:4}) and “Samothrace” ({16:11}).', 'Greek'),
        same('The word for “offspring” at {17:28}, for example, is “race” at {13:26} and {18:2}.'),
    ],
    'romans': [
        greek('At {8:1}, for example, the Critical Text stops after “Christ Joshua,” and the other two have the rest of the verse. The '
              'Majority Text has {16:25} through {16:27} after {14:23!}, and he has them at the end, as the other two do (see {16:24}).'),
        ('“Joshua.”', JOSHUA),
        lord('Compare {9:29} with {Isaiah 1:9!}.', LORD.replace('“the Lord,” ὁ κύριος', '“Lord,” κύριος')),
        quotes('At {1:17}, for example, the Hebrew of {Habakkuk 2:4!} has “by his faith,” and the Septuagint has “by my faith.”'),
        words('The word for “propitiation” at {3:25} is “propitiatory” in {Exodus 25:17}. He has “immersed” ({6:3!}) where others have '
              '“baptized” (see {Luke 3:3}), and “desire” where others have “covetousness” ({7:7}). At {3:3} the word for “faith” can also '
              'be “faithfulness.”'),
        ('“The God.”', 'The Greek often has “the” before “God.” In Romans he keeps it in many places, like “the faith of the God” at '
                       '{3:3}. See the footnote at {John 1:1}.'),
        names(language='Greek'),
        same('The word for “freed” at {7:2}, for example, is “nullified” at {6:6}.'),
    ],
}

VERSE = re.compile(r'\{((?:\d )?[A-Z][a-z]+ )?(\d+):(\d+)(!?)\}')
HEBREW_WORDS = re.compile(r'[\u0590-\u05FF]+(?: [\u0590-\u05FF]+)*')
GREEK_WORDS = re.compile(r'[\u0370-\u03FF\u1F00-\u1FFF]+(?: [\u0370-\u03FF\u1F00-\u1FFF]+)*')


def marked(text):
    """Hebrew and Greek words get their font, and the Hebrew its direction."""
    text = HEBREW_WORDS.sub(lambda m: f'<span class="he" lang="he" dir="rtl">{m.group()}</span>', text)
    return GREEK_WORDS.sub(lambda m: f'<span class="gr" lang="grc">{m.group()}</span>', text)


def lines(b, d, notes):
    """The lines of a note as [(what it is about, its HTML), ...], with the links as docs/data writes them ("#ruth-2-1")."""
    s = b['s']
    def link(m):
        book, c, v, plain = m.groups()
        to = {'Psalm ': 'psalms'}.get(book, book.strip().lower().replace(' ', '-')) if book else s
        return f'<a class="ref" href="#{to}-{c}-{v}{"" if plain else "~fn"}">{book if book and to != s else ""}{c}:{v}</a>'
    out = []
    for x in notes:
        about, text = numbers(d) if x is NUMBERS else x
        out.append((about, marked(VERSE.sub(link, text.replace('{name}', b['n'])))))
    return out


def items(lines): return '\n'.join(f'<li><b>{about}</b> {text}</li>' for about, text in lines)


def note(b, d):
    """b: a book, as docs/data/books.json lists it; d: its data"""
    if not b['d']:
        start, ul, end = marked(d['intro']).rpartition('</ul>')
        return start + (items(lines(b, d, [NUMBERS])) + '\n' if b['t'] == 'ot' else '') + ul + end
    return ('<h2>How this book was translated</h2>\n'
            '<p><b>This note is by Claude, not by Darwin Fish.</b> It puts together what he says in his '
            f'<a href="../about/">preface</a> and <a href="../english/#notes">translation notes</a> and in his footnotes to {b["n"]}. Words in quotation marks are from his '
            'book.</p>\n<ul>\n' + items(lines(b, d, NOTES[b['s']])) + '\n</ul>')


if __name__ == '__main__':
    D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'data')
    for b in json.load(open(f'{D}/books.json', encoding='utf-8')):
        if sys.argv[1:] and b['s'] not in sys.argv[1:]: continue
        text = note(b, json.load(open(f'{D}/{b["s"]}.json', encoding='utf-8')))
        text = html.unescape(re.sub(r'<[^>]+>', '', text.replace('<li>', '- ')))
        print(f'\n{b["n"]}\n' + re.sub(r'\n+', '\n', text))
