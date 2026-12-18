# Builds docs/claude/greek-orthodoxy/index.html: "Greek Orthodoxy: A False Fire And Made-Up Sins", an article by Claude in the
# manner of Darwin Fish's articles, at Daniel's request (2026-12-18): false doctrine particular to the Greek Orthodox
# patriarchates (Jerusalem's Holy Fire, the Ecumenical Patriarch's "ecological sins", "sister Churches" with Rome),
# not already answered in Darwin's articles or in the general Orthodoxy article (docs/claude/orthodoxy/).
# Every Orthodox quotation is copied word for word from the page it links to (read 2026-12-18).
import os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

def frag(url, words): return url + '#:~:text=' + urllib.parse.quote(words, safe='')
def oq(text, url, label, words=None):
    href = frag(url, words) if words else url
    return f'<blockquote class="tp"><p>{text} (<a href="{href}">{label}</a>)</p></blockquote>'
def A(page, name, anchor=''): return f'<a href="../../atc/{page}/{anchor}">{name}</a>'
def R(book, ch, v1, ref=None): return rendering('', book, ch, v1, ref)

FIRE = 'https://arhiva.basilica.ro/en/the-holy-fire-is-a-gift-from-the-orthodox-church-to-the-world-patriarch-of-jerusalem/'
FIREL = 'Patriarch Theophilos III of Jerusalem, as reported by Basilica.ro, the Romanian Patriarchate\'s news agency, May 14, 2021'
OT = 'https://orthodoxtimes.com/come-receive-the-light-the-miracle-unfolds-in-jerusalem-video-upd/'
ECO = 'https://www.acton.org/public-policy/environmental-stewardship/theology-e/orthodox-churches-statement-environment'
ECOL = 'Ecumenical Patriarch Bartholomew, Santa Barbara, California, November 8, 1997'
JD = 'https://www.vatican.va/content/leo-xiv/en/travels/2025/documents/20251129-dichiarazione-congiunta.html'
JDL = 'Joint Declaration of Pope Leo XIV and Ecumenical Patriarch Bartholomew, November 29, 2025'

Q(R('Isaiah', 8, 20))
P('The Greek Orthodox Church is the part of Eastern Orthodoxy led by the Greek patriarchs: the Ecumenical Patriarch of Constantinople, '
  'whom all the Orthodox call "first among equals," the Patriarch of Jerusalem, and the Church of Greece. What the Orthodox churches hold in common is answered in '
  '<a href="../orthodoxy/">Eastern Orthodoxy Leads To Hell</a>, and what they share with Rome in ' + A('catholicism', 'Roman Catholicism Leads to Hell') + '. '
  'This article answers three things the Greek patriarchs themselves teach and do in the sight of the whole world.')

H('I', 'A False Fire')
P('Every year on the Saturday before Orthodox Easter, the Greek Orthodox Patriarch of Jerusalem goes into the small chamber built over what is called the tomb of Christ, '
  'in the Church of the Holy Sepulchre, and comes out with lit candles. The crowd lights its candles from his, and the flame is carried by plane to Greece and other Orthodox lands, received there by officials of the state. '
  'The Orthodox call it the Holy Fire and say it is a miracle that comes every year. In April 2026 the Orthodox Times headlined it '
  '<a href="' + OT + '">"Come Receive the Light" – The Miracle unfolds in Jerusalem</a>. Patriarch Theophilos III says of it,')
Q(oq('This is an experience of the Uncreated Light that shines from the Holy Tomb and that is symbolised in the lighted candles that spread light not only throughout the church, but throughout the world',
     FIRE, FIREL, 'This is an experience of the Uncreated Light'))
Q(oq('From the same place from which the Holy Fire emerges every year our Lord himself emerged after his three-day burial, to declare that death had been destroyed forever',
     FIRE, FIREL, 'From the same place from which the Holy Fire emerges'))
P('The Lord told His disciples exactly where not to look for Him, and the very words they would hear:')
Q(darwin('Matthew', 24, 23, 26))
P('"Behold, in the inner rooms! Do not believe." The tomb chamber is such an inner room, and the patriarch comes out of it with "the Uncreated Light" to show the world. '
  'But the messenger at the tomb said,')
Q(darwin('Matthew', 28, 5, 6))
P('"Why are you seeking the living among the dead?" (' + r('Luke', 24, 5, 'Luke 24:5') + '). He is not in that tomb, nor does He send fire out of it once a year. '
  'He ascended into heaven and will come from there (' + r('Acts', 1, 11) + '). Jerusalem is holy, for Jerusalem is God (see ' + A('jerusalemisgod', 'Jerusalem is God') + '). But the Lord said the true worshippers would worship the Father in spirit and truth, not by going to a place, "neither on this mountain nor in Jerusalem":')
Q(darwin('John', 4, 21, 24))
P('A wonder does not prove that a thing is of God. God Himself tests His people by signs that come to pass, to see whether they will follow another god:')
Q(darwin_text('Deuteronomy', 13, 1, '“If a prophet<sup', ' [4H5]', 'Deuteronomy 13:1-3'))
P('And to those who will not love the truth He sends a working of deception, with "signs and wonders of a lie":')
Q(R('2 Thessalonians', 2, 9, '2 Thessalonians 2:9-11'))
P('Whether the flame is lit by a man\'s hand inside the chamber or is a lying wonder that God sends, it does not come as a sign of His truth, for it is given to confirm a church that '
  'curses those who will not worship its images and teaches men to pray to Mary to save them (see <a href="../orthodoxy/">Eastern Orthodoxy Leads To Hell</a>). '
  'And the patriarch offers it to every religion alike. Basilica.ro reports that he "underlined another aspect of the Holy Light: it unites people of different Christian denominations and different religions," and he says,')
Q(oq('So, the Holy Fire is not just for the Orthodox: it is a gift from the Orthodox Church to the world which is in great difficulty and confusion',
     FIRE, FIREL, 'So, the Holy Fire is not just for the Orthodox'))
P('The true Light divides. The Lord said, "Do you think that I came to give peace in the earth? No, I say to you, but rather division" (' + r('Luke', 12, 51) + '). '
  'A light that unites the religions is not His.')

H('II', '"These Are Sins"')
P('Bartholomew, the Ecumenical Patriarch since 1991, is known around the world as the "Green Patriarch." In 1997 he told a "Symposium on the Sacredness of the Environment" in California,')
Q(oq('It follows that, to commit a crime against the natural world, is a sin. For humans to cause species to become extinct and to destroy the biological diversity of God\'s creation... '
     'for humans to degrade the integrity of Earth by causing changes in its climate, by stripping the Earth of its natural forests, or destroying its wetlands... '
     'for humans to injure other humans with disease... for humans to contaminate the Earth\'s waters, its land, its air, and its life, with poisonous substances... these are sins.',
     ECO, ECOL, 'It follows that, to commit a crime against the natural world'))
P('Harming one\'s neighbor is sin by God\'s law (' + r('Romans', 13, 10) + '). But where has God called it sin to change the climate, to clear a forest, to drain a wetland, or to cause a kind of animal to die out? '
  'Sin is breaking His law:')
Q(R('1 John', 3, 4))
P('When God wanted a tree spared, He said so, and said which one and why: in a siege Israel was not to cut down the trees that give food, "Only, a tree which you know that it is not a tree of food, it you may ruin and cut" '
  '(' + r('Deuteronomy', 20, 19, 'Deuteronomy 20:19-20') + '). He made no law against clearing a forest or ending a kind of beast. To call these things sins is to add to His word:')
Q(darwin('Deuteronomy', 4, 2))
Q(R('Proverbs', 30, 6))
P('Yehvah Himself wiped out every beast and bird of the earth outside the ark (' + r('Genesis', 6, 7) + '). The Lord sent two thousand pigs into the sea to drown (' + r('Mark', 5, 13, 'Mark 5:13') + ') '
  'and dried up a fig tree with a word (' + r('Mark', 11, 14, 'Mark 11:14') + ', 20). He will burn up the earth and the works in it (' + r('2 Peter', 3, 10) + '). '
  'And He alone governs the seasons and the weather:')
Q(darwin('Genesis', 8, 22))
P('Bartholomew also explains away what God said to man. He says,')
Q(oq('We have been called by God, to “be fruitful, increase and have dominion in the earth” (Gen 1:28). Dominion is a type of the Kingdom of Heaven. . . . '
     'Dominion is not domination, it is an eschatological sign of the perfect Kingdom of God, where corruption and death are no more.',
     ECO, ECOL, 'We have been called by God'))
P('But God said,')
Q(darwin('Genesis', 1, 28))
Q(darwin('Genesis', 9, 2, 3))
P('"Subdue it and rule," and "They are given into your hand." That is dominion as God means it. Bartholomew goes on to name the root of the sin he invented:')
Q(oq('And our sin toward the world, or the spiritual root of all our pollution, lies in our refusal to view life and the world as a sacrament of thanksgiving, and as a gift of constant communion with God on a global scale.',
     ECO, ECOL, 'And our sin toward the world'))
Q(oq('Therefore, we proclaim the sanctity of all life, the entire creation being God\'s and reflecting His continuing will that life abound.',
     ECO, ECOL, 'Therefore, we proclaim the sanctity of all life'))
P('God never calls the world a sacrament, nor all life holy. He said to Peter of the unclean beasts, "Arise, Peter, kill and eat" (' + r('Acts', 10, 13) + '). '
  'A religion that makes the earth sacred and its own rules into sins is the old religion of the heathen:')
Q(darwin('Romans', 1, 25))
P('And it is the way of the Pharisees, whom the Lord answered from Isaiah:')
Q(darwin('Matthew', 15, 8, 9))

H('III', '"Our Sister Churches"')
P('In 1054 Rome and Constantinople excommunicated each other. In 1965 Pope Paul VI and Patriarch Athenagoras lifted those excommunications, and in November 2025 Pope Leo XIV and Bartholomew met at Nicaea and signed a joint declaration. '
  'In it they look ahead')
Q(oq('towards the hoped-for restoration of full communion between our sister Churches', JD, JDL, 'towards the hoped-for restoration of full communion'))
P('and they say,')
Q(oq('We believe that authentic interreligious dialogue, far from being a cause of syncretism and confusion, is essential',
     JD, JDL, 'We believe that authentic interreligious dialogue'))
P('The head of Greek Orthodoxy calls the church of Rome, with its pope, its purgatory, and its Mary "Queen of Heaven," his sister, '
  'and calls talk with the other religions "essential." But the Lord said,')
Q(darwin('John', 14, 6))
Q(R('2 Corinthians', 6, 14, '2 Corinthians 6:14-16'))
Q(R('Revelation', 18, 4))
P('This is the ecumenism Darwin Fish exposed in the Coptic church (' + A('coptic', 'Coptic Orthodox Church Of Egypt Leads To Hell', '#iii-ecumenism') + ', III. Ecumenism). '
  'See also ' + A('unity', 'The Unity of the Saints') + '.')

H('IV', 'Conclusion')
P('The Greek patriarchs show the world a fire from an empty tomb and say it is the Light of God; they make up sins God never named and call the earth sacred; '
  'and they call a church that leads to hell their sister. None of it is from Scripture, and "If they do not speak according to this word, it is because there is no dawn for them" '
  '(' + r('Isaiah', 8, 20) + '). The Lord says,')
Q(darwin('Matthew', 7, 13, 14))
P('See ' + A('savednot', 'You Think You\'re Saved, But You\'re Not!') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?') + '.')

write('greek-orthodoxy', 'Greek Orthodoxy: A False Fire And Made-Up Sins',
      "by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish",
      'Greek Orthodoxy: A False Fire And Made-Up Sins',
      "Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, otherwise Claude's rendering; "
      'a footnote is kept only where it bears on the point. Each Orthodox quotation links to its source: Basilica.ro (Patriarch Theophilos of Jerusalem), '
      'the Ecumenical Patriarch\'s 1997 Santa Barbara address (as published by the Acton Institute), and the 2025 joint declaration on the Vatican\'s website.')
