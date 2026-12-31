# Builds docs/claude/timeline/index.html: "From Creation To Eternity", the main page of the timeline articles (Daniel 2026-12-26: "an article
# laying out the timeline from creation to eternity", "a diagram like the one i showed you for the timeline from creation to the end of the end").
# The whole diagram, a short section on each of the five parts with the way to its article, and how the years are counted.
# The years are Darwin's, from the footnotes of his translation (Genesis 1:1; 5; 11; 47:11), or worked out from the sum he gives there. The 483 years
# to Christ begin with the letter given to Nehemiah (his answer of December 29, 2026), after a time whose years Scripture does not give.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timeline_article import *

SLUG = MAIN
UPDATED = 'December 31, 2026'
P1, P2, P3, P4, P5, SUM = ('#' + x for x in ('i-from-creation-to-babel', 'ii-from-abram-to-joshua', 'iii-from-the-judges-to-christ', 'iv-from-christ-until-now', 'v-the-end',
                                             'vi-how-the-years-are-counted'))

LINE = [
    Stretch('Creation to Babel', P1, [
        Period('', 4, 'aqua', href=P1, tops='4545', ever=True),   # no name (Daniel 2026-12-26: "it didn't need to label the eternity before creation")
        Mark('In the beginning', '', P1, lane=1),
        Period('', 1, 'green', href=P1, tops='3'),
        Period('Before the flood', 16, 'violet', '', P1, tops='3434433433443434'),
        Mark('The flood', 'year 1656', P1),
        Period('', 1, 'navy', href=P1, tops='6', kind='flood'),
        Period('Babel', 4, 'orange', '', P1, tops='3434')]),
    Stretch('Abram to Joshua', P2, [
        Period('Abram', 3, 'aqua', '', P2, tops='233', lane=1),
        Mark('The promise', 'year 2153', P2, off=-2.25),
        Period('Egypt', 4, 'yellow', '', P2, tops='3445'),
        Mark('The law', 'year 2798', P2, lane=1),
        Period('', 1, 'magenta', href=P2, tops='4')]),
    Stretch('Judges to Christ', P3, [
        Period('Judges', 4, 'green', '', P3, tops='3232', lane=1),
        Mark('David', 'year 3234', P3, off=.4, lane=1),
        Period('Kings', 5, 'violet', '', P3, tops='45543'),
        Mark('Babylon', 'year 3707', P3, lane=1),
        Period('', 1, 'navy', href=P3, tops='2'),
        Period('The return', 1, 'orange', '', P3, tops='3', kind='hollow'),   # from Cyrus to Nehemiah; its name runs on under the years from Nehemiah to Christ
        Period('', 5, 'orange', href=P3, tops='23232')]),
    Stretch('Christ until now', P4, [
        Mark('Christ', 'after 4260', P4),
        Period('', 1, 'blue', href=P4, tops='5'),
        Mark('Revelation is written', '', P4, lane=2),
        Period('Until now', 13, 'blue', '', P4, tops='4343434343434', kind='hollow'),
        Bracket('We are somewhere in here', 3, off=-3, lane=3, open='right', right=True)]),
    Stretch('The end', P5, [
        Bracket('', 1, lane=3, open='left'),
        Mark('The seven years begin', '', P5),   # Daniel 2026-12-26: "a dividing line for the start of the seven years"
        Period('Seven years', 1, 'red', '', P5, tops='4', lane=1),
        Mark('The Lord comes', '', P5, lane=1),
        Period('', 1, 'red', href=P5, tops='5'),
        Mark('The battle', '', P5, lane=2),
        Period('The cleanup', 1, 'gray', '', P5, tops='3', lane=2),   # 75 days: 1,335 less 1,260 (Daniel 12:11-12; Darwin's "Yes" of December 29, 2026)
        Period('The thousand years', 10, 'yellow', '', P5, tops='2323323232'),
        Period('A little time', 1, 'gray', '', P5, tops='3', kind='hollow', lane=1, right=True),
        Mark('Final battle', '', P5, lane=1),
        Period('', 1, 'gray', href=P5, tops='2', kind='hollow'),   # the land cleansed (Ezekiel 39:9-16)
        Period('Eternity', 5, 'aqua', '', P5, tops='45454', on=True)])]

# ------------------------------------------------------------------------------------------------------------ the beginning
Q(timeline.small(LINE, [('In the beginning', 'Creation'), ('The flood', 'Flood'), ('The law', 'The law'), ('Christ', 'Christ'), ('The seven years begin', 'Seven years'), ('Eternity', 'Eternity')],
                 'The whole timeline, small'))
Q(S('Isaiah 41:4', keep=['Compare Revelation 1:17']))
P('Scripture tells the whole of time. Time begins on the day God created the heavens and the earth, and it goes on past the day when they are burned up, to an eternity without end. Before creation is also eternity, and it has no beginning. He is God through all of it:')
Q(S('Psalm 90:2'))
P('Or, as Darwin puts it, ' + DI('mormonism', 'i-like-corruptible-man', 'from eternity past to eternity future') + '. And all that comes to pass is from Him:')
Q(D('blog', None, 'He spoke everything into existence before it ever was (Isaiah 46:10).'))
P('And He had it written down. Darwin says of this record, ' + DI('believers', 'xii-from-then-to-now', 'God\'s writing of the past is certain and accurate') + '.')
P('The line at the top of this page is the whole of it, made small. It comes again below, large, with its names and its years. After that is a short section on each of its five parts, and each part has an article of its own, with the Scripture, what Darwin Fish has '
  'written about it, and a list of the passages that tell of it.')
P('The years are counted from creation. Some of them are printed in the footnotes of Darwin\'s translation, and the others are worked out from the sum he gives there, which is in <a href="' + SUM + '">section VI</a>. Where Scripture '
  'does not say how long a time was or will be, this page says so.')
Q(timeline.whole(LINE,
    'The timeline from creation to eternity, with the eternity before creation',
    'One filled column is about a hundred years, and a time too short to see has a column all the same. Eternity goes on past both edges. Hollow squares are a time whose length Scripture does not give. The years are counted from creation. '
    'How high the columns are means nothing. Each name leads to its section.'))
P('Darwin has gone through this same time and asked who in it walked with God. That is his article ' + A('believers', 'Believers Of The Past') + ', and a word from it stands under each part below.')

YEARS = ['Year', 'What happened', 'Where']
# ------------------------------------------------------------------------------------------------------------ I
H('I', 'From Creation To Babel')
how('aqua green violet navy orange', '2078 years, to the birth of Abram (Genesis 5:3-32; 7:6; 11:10-26; Luke 3:36). The eternity before them has no beginning (Psalm 90:2).')
Q(S('Genesis 1:1', keep=['Mathematically, this is the year of 4260 BCL']))
P('Before this beginning the Son had glory with the Father, and God had already chosen His own in Christ (John 17:5; Ephesians 1:4).')
P('God made the heavens and the earth and all that is in them in six days (Exodus 20:11). The first man sinned, and through his sin death came to all men (Romans 5:12). But before God sent the man out of the garden, He spoke of the seed of the woman, who would bruise the '
  'serpent on the head (Genesis 3:15). That promise runs through the whole timeline.')
P('In the days of Noach, the tenth from Adam, the earth was filled with violence, and God wiped out everyone on it with a flood, except the eight who were in the ark (Genesis 6:13; 7:23; 1 Peter 3:20). Afterward He told men to fill the earth. They would '
  'not be scattered, and at Babel He confused their language and scattered them (Genesis 9:1; 11:4-9).')
table('when', YEARS, [
    ('No beginning', 'Eternity. God is, and He chooses His own in Christ.', 'Psalm 90:2; Ephesians 1:4'),
    ('The first seven days', 'God makes the heavens and the earth, and on the seventh day He rests.', 'Genesis 1:1-2:3'),
    ('Before 130', 'The first sin.', 'Genesis 3:6; 5:3'),
    ('987', 'God takes Hanoch.', 'Genesis 5:21-24'),
    ('1656', 'The flood.', 'Genesis 7:11'),
    ('About 1887', 'Babel, in the days of Peleg.', 'Genesis 10:25; 11:1-9')])
Q(D('believers', 'ii-after-the-flood-to-abram', 'This brings a grand total of only five godly men, and no women, identified in Scripture by name as people of faith for the first approximately 2000 years of history.'))
full('creation-to-babel')

# ------------------------------------------------------------------------------------------------------------ II
H('II', 'From Abram To Joshua')
how('aqua yellow magenta', '760 years, from the birth of Abram until Israel crossed the Jordan (Genesis 21:5; 25:26; 47:9; Exodus 12:40-41; Joshua 5:6).')
Q(S('Genesis 12:1-3', keep=['See Galatians 3:8-9']))
P('After two thousand years God chose one man, and He promised him a seed in whom all the nations of the earth would be blessed (Genesis 22:18). That seed is Christ (Galatians 3:16).')
P('Abraham begot Isaac, and Isaac begot Jacob, whom God named Israel (Genesis 35:10). A famine brought Jacob and his house to Egypt, seventy souls, and there they became a people and were made slaves (Genesis 46:27; Exodus 1:7-14). God brought them out by the '
  'hand of Moses, and at Mount Sinai He gave them His law and cut a covenant with them (Exodus 24:7-8). But they did not believe Him, and that generation fell in the wilderness (Numbers 14:11, 29-34). Joshua brought their sons over the Jordan into the '
  'land God had sworn to give to their fathers (Joshua 21:43-45).')
table('when', YEARS, [
    ('2078', 'Abram is born.', 'Genesis 11:26'),
    ('2153', 'Abram goes out from Haran with God\'s promise.', 'Genesis 12:1-4'),
    ('2178', 'Isaac is born.', 'Genesis 21:5'),
    ('2238', 'Esau and Jacob are born.', 'Genesis 25:26'),
    ('2368', 'Jacob comes into Egypt.', 'Genesis 47:9'),
    ('2718', 'Moses is born.', 'Exodus 7:7'),
    ('2798', 'Israel goes out of Egypt, and God gives the law at Sinai.', 'Exodus 12:40-41; 19:1'),
    ('2838', 'Israel crosses the Jordan.', 'Joshua 4:19; 5:6')])
Q(D('believers', 'iv-the-time-of-moses', ['Surely masses of people were saved? No, actually, just the opposite took place.',
    'An amazing work of the wrath of God was wrought upon the Israelites, time and again (e.g. Psalm 78 & 106), because they refused to believe in God and obey Him.']))
full('abram-to-joshua')

# ------------------------------------------------------------------------------------------------------------ III
H('III', 'From The Judges To Christ')
how('green violet navy orange- orange', 'about 1420 years from the Jordan to the coming of Christ, not counting the years between Cyrus and Nehemiah, which Scripture does not give (1 Kings 6:1; 2 Chronicles 36:20-23; Nehemiah 2:1-8; Daniel 9:25).')
P('When Joshua and those of his time had died, Israel forsook Yehvah and served other gods. He gave them into the hand of their enemies, and He raised up judges who saved them (Judges 2:7-19). Then they asked for a king. God gave them Saul, and after him David, '
  'a man after His heart (Acts 13:21-22). To David He promised,')
Q(S('2 Samuel 7:16', keep=['After the split in 1 Kings 12']))
P('David\'s son Solomon built the house of Yehvah, but when he was old he went after other gods, and because of this the kingdom was torn in two (1 Kings 11:4-13). Both kingdoms sinned against Yehvah, and He cast them both out of the land. The king of Assyria took '
  'Samaria, and the king of Babylon burned Jerusalem and its temple (2 Kings 17:6-20; 25:8-11). After the seventy years He had set for them, He stirred up Cyrus, the king of Persia, to send them back (Ezra 1:1-4). Later King Artaxerxes sent Nehemiah to build the city (Nehemiah 2:1-8), and God had told Daniel how long it would be '
  'from that word until the Messiah came (Daniel 9:24-25).')
table('when', YEARS, [
    ('Not given', 'Joshua dies, and after him come the judges.', 'Judges 2:8-19'),
    ('3194', 'Saul is king.', 'Acts 13:21'),
    ('3234', 'David is king.', '2 Samuel 5:4-5'),
    ('3278', 'Solomon begins to build the house of Yehvah.', '1 Kings 6:1'),
    ('About 3314', 'The kingdom is torn in two.', '1 Kings 11:42-12:20'),
    ('About 3574', 'Assyria takes Samaria.', '2 Kings 17:6; 18:10'),
    ('3707', 'The end of the kings. Babylon burns Jerusalem.', '2 Chronicles 36:11-21'),
    ('3777', 'Cyrus sends Israel back to build the house of Yehvah.', 'Ezra 1:1-4'),
    ('Not given', 'Artaxerxes gives Nehemiah letters to build Jerusalem, and the 483 years begin.', 'Nehemiah 2:1-8; Daniel 9:25'),
    ('After 4260', 'The coming of Christ.', 'Daniel 9:25')])
Q(D('believers', 'viii-from-solomon-to-babylon', 'This period from Solomon to the captivity in Babylon is approximately 400 years, and even though several (60) may be specifically identified as people of faith, overall, most people during this time '
    'forsook the Lord (e.g. 2 Chronicles 36:15-16).'))
full('judges-to-christ')

# ------------------------------------------------------------------------------------------------------------ IV
H('IV', 'From Christ Until Now')
how('blue blue-', 'Scripture does not say. We are still in this time, or in the first half of the seven years that follow it.')
Q(S('Luke 24:46-47'))
P('When the fullness of the time came, God sent forth His Son, born of a woman (Galatians 4:4). He was about thirty years old when John immersed Him and the Holy Spirit descended upon Him (Matthew 3:13-16; Luke 3:21-23). At the Passover He died for our sins, and He rose on the '
  'third day (1 Corinthians 5:7; 15:3-4). Through forty days He appeared to His disciples, and then He was taken up into the heaven (Acts 1:3, 9-11). On the day of Pentecost He poured out the Holy Spirit (Acts 2:1-4, 33), and His witnesses went from Jerusalem '
  'to the nations (Acts 1:8).')
P('In the last book of Scripture John is on the island called Patmos, and he is shown things which must come to pass (Revelation 1:1, 9-11). What has happened since then, Scripture tells only beforehand.')
table('when', ['When', 'What happened', 'Where'], [
    ('After 4260', 'The coming of Christ.', 'Daniel 9:25; Galatians 4:4'),
    ('About thirty years old', 'He is immersed, and He begins.', 'Luke 3:21-23'),
    ('The Passover', 'He is crucified.', 'John 19:14-18'),
    ('The third day', 'He rises from the dead.', 'Luke 24:1-7'),
    ('Forty days', 'He is taken up into the heaven.', 'Acts 1:3, 9-11'),
    ('Pentecost', 'He pours out the Holy Spirit.', 'Acts 2:1-4, 33'),
    ('Not given', 'John is shown the Revelation.', 'Revelation 1:1, 9-11')])
Q(D('believers', 'xii-from-then-to-now', 'After the last book of the Bible, Revelation, we have no more revelation. We have no more sure prophetic word (2 Peter 1:19) that gives us any information on any true believers of the past 1900 years. Does this mean there '
    'were none? No (Psalm 145:4), it just means we cannot name anyone, and the truth of Ecclesiastes stands true.'))
full('christ-until-now')

# ------------------------------------------------------------------------------------------------------------ V
H('V', 'The End')
how('red gray yellow gray- aqua', 'seven years, then seventy-five days, then a thousand years, and after them times whose length Scripture does not give (Daniel 9:27; 12:11-12; Revelation 20:2-7). Eternity has no end (Revelation 22:5).')
Q(S('1 Corinthians 15:24-26', keep=['Psalm 110:1']))
P('The last of Daniel\'s seventy sevens, a time of seven years, has not been fulfilled (Daniel 9:27). In the middle of it the man of sin is revealed, and on that day the Lord comes for His own (2 Thessalonians 2:1-4; 1 Thessalonians 4:16-17). After that day there is great '
  'tribulation for three and a half years (Matthew 24:21; Revelation 13:5). Then He comes with His armies, the beast is thrown into the lake of fire, and Satan is bound (Revelation 19:11-20:3). '
  'Daniel was told of 1,335 days, which is seventy-five more than the tribulation lasts, and when they are over the thousand years begin (Daniel 12:11-12; Revelation 11:3). ' + part('end-times', 'The Timeline Of The End', 'viii-the-cleanup') + ' has more on this.')
P('By then the earth is broken so badly that men would not know it. Every island has fled, and the mountains are not found (Isaiah 24:19-20; Revelation 16:18-20). So God makes new heavens and a new earth, and on this earth men still build houses and plant '
  'vineyards, and one who dies at a hundred years old dies young (Isaiah 65:17-25). There Christ reigns a thousand years.')
P('When they are over, Satan is released for a little time, and the nations he gathers are devoured by fire from heaven (Revelation 20:3-10). For seven years their weapons are burned (Ezekiel 39:9-10). The dead are judged before the great white throne, and this time the heavens and the earth are burned up, down to the elements they are '
  'made of (2 Peter 3:10; Revelation 20:11-15). Then there is a new heaven and a new earth again, and there the death is no more (Revelation 21:1-4). The seed of the woman, of Abraham and of David reigns unto the ages of the ages (Revelation 11:15).')
table('when', ['How long', 'What happens', 'Where'], [
    ('Half of seven years', 'A covenant is confirmed with many. We may be in this time already.', 'Daniel 9:27'),
    ('One day', 'The man of sin is revealed, and the Lord comes for His own.', '2 Thessalonians 2:1-4'),
    ('42 months', 'The great tribulation.', 'Matthew 24:21; Revelation 13:5'),
    ('75 days', 'The battle, and the cleanup after it.', 'Daniel 12:11-12; Matthew 25:31-46; Revelation 19:11-20:3'),
    ('1000 years', 'Christ reigns on the earth, which God has made new.', 'Isaiah 65:17-25; Revelation 20:4-6'),
    ('A little time', 'Satan is released, and there is the final battle.', 'Revelation 20:3, 7-10'),
    ('At least 7 years', 'The weapons are burned, and the land is cleansed.', 'Ezekiel 39:9-16'),
    ('Not given', 'The burning, and the great white throne.', '2 Peter 3:10; Revelation 20:11-15'),
    ('No end', 'A new heaven and a new earth again, and the lake of fire.', 'Revelation 21:1-8; 22:5')])
Q(D('believers', 'xiv-what-about-the-future', 'This number is so great the Lord calls it "a great multitude which no one could number" (Revelation 7:9-17). From what we have recorded in Scripture, this time is a time unlike any in the history of mankind in which untold '
    'thousands, if not millions, are redeemed. God does a great work of salvation in the final days. Praise the Lord!'))
full('end-times')

# ------------------------------------------------------------------------------------------------------------ VI
H('VI', 'How The Years Are Counted')
P('Darwin gives this sum in his footnote on ' + r('Genesis', 47, 11) + '. It goes from the birth of one man to the next, then from one event to the next:')
table('when wide', ['From', 'To', 'Years', 'Where'], [
    ('Creation', 'The flood', '1656', 'Genesis 5:3-29; 7:6'),
    ('The flood', 'Jacob comes into Egypt', '712', 'Genesis 11:10-26; 21:5; 25:26; 47:9; Luke 3:36'),
    ('Jacob comes into Egypt', 'Israel goes out', '430', 'Exodus 12:40-41'),
    ('Israel goes out', 'Solomon begins the house of Yehvah', '480', '1 Kings 6:1'),
    ('The house is begun', 'The end of the kings', '429', passages.html('1 Kings 6:1; 2 Chronicles 9:30-36:11')),
    ('The end of the kings', 'Cyrus sends Israel back', '70', '2 Chronicles 36:20-23'),
    ('The letter given to Nehemiah', 'Christ', '483', 'Nehemiah 2:1-8; Daniel 9:25'),
    ('', 'Together', '<b>4260</b>', '')])
P('The 483 is Daniel\'s: ' + sq('seven sevens, and sixty-two sevens', 'Daniel', 9, 25) + ', which is sixty-nine times seven. They begin with the word ' + sq('to restore and to build Jerusalem', 'Daniel', 9, 25) + '. Asked where the 483 years begin, Darwin answered,')
answer('From the letter given to Nehemiah from Artaxerxes to rebuild Jerusalem (' + r('Nehemiah', 1) + '; ' + r('Daniel', 9, 25) + ').')
P('That letter was given in the twentieth year of Artaxerxes (Nehemiah 2:1), some time after Cyrus had sent them back. Scripture does not say how many years lie between the two, and the sum has none for them. So Christ came as many years after 4260 as lie between Cyrus and that letter' + (' (' + part('judges-to-christ', 'From The Judges To Christ', 'sixty-nine-sevens') + ' has more on this)' if exists('judges-to-christ') else '') + '.')
P('Darwin has written the sum out in his articles too. There he goes by the Hebrew text of Genesis 11, which has 130 years less. It goes from Arpachshad straight to Shelah. Luke has another father between them, Cainan (Luke 3:35-36), and in the footnotes of his translation Darwin adds the 130 years that the Greek '
  'translation of Genesis gives him (his footnote on ' + r('Genesis', 11, 12) + '). In one of those articles he goes on from Christ to our own time:')
Q(D('blog4', None, 'And, if history has any accuracy to it (which it may not, Ecclesiastes 1:11), adding an additional 2000 solar years reveals the present creation has only existed for approximately 6100 years. This figure is a far cry from millions of years!'))
P('He says "approximately," and besides the years between Cyrus and Nehemiah there are two places where the count could move:')
Q('<ul><li>The Greek translation also makes Arpachshad 135 years old when his son was born, where the Hebrew has 35. If the Greek is right in this too, every year after it is a hundred more (the same footnote).</li>'
  '<li>The sum counts the seventy years of Babylon from the end of the kings. If they are counted from the first year of Nebuchadnezzar, when God said that the nations would serve him seventy years (Jeremiah 25:1, 11), every year after them is about eighteen less.</li></ul>')
P('At two other places some count differently. Some begin the 430 years with the promise to Abram, because Paul says that the law came 430 years after the covenant that God had confirmed (Galatians 3:17). And some say that Terah was 130 when Abram was born, because Abram left Haran at 75 (Genesis 12:4), '
  'Terah died there at 205 (Genesis 11:32), and Stephen says that God moved Abram to the land ' + sq('after the death of his father', 'Acts', 7, 4) + '. Asked about the two for this article, Darwin answered, "Jacob" and "70." So in the sum the 430 years begin when Jacob comes into Egypt, as Exodus counts them (Exodus 12:40-41), and Terah was 70 '
  'when Abram was born, as Genesis says (Genesis 11:26).' + (' There is more on both in ' + part('abram-to-joshua', 'From Abram To Joshua') + '.' if exists('abram-to-joshua') else ''))

# ------------------------------------------------------------------------------------------------------------ VII
H('VII', 'Where Scripture Tells It Again')
P('Scripture often goes through a long stretch of this time in one place. Matthew divides the time from Abraham to Christ the way the line above does, at David and at Babylon:')
Q(S('Matthew 1:17'))
P('These passages go through it in Scripture\'s own words:')
Q('<ul class="places">' + ''.join(f'<li><b>{what}</b> {passages.html(spec)}</li>' for what, spec in (
    ('From Adam to Abram, with the years', 'Genesis 5:1-32; 11:10-26'),
    ('From Adam to those who came back from Babylon, name by name', '1 Chronicles 1:1-9:34'),
    ('From Christ back to Adam, and to God', 'Luke 3:23-38'),
    ('From Abraham to David, to Babylon, and to Christ', 'Matthew 1:1-17'),
    ('From creation to the land', 'Psalms 136:1-26'),
    ('From creation to the return from Babylon', 'Nehemiah 9:6-37'),
    ('From Abraham to the land', 'Joshua 24:2-13; Psalms 105:1-45'),
    ('From Jacob to the land', 'Deuteronomy 26:5-9'),
    ('From Jacob to Saul', '1 Samuel 12:6-13'),
    ('From Abraham to Solomon, and to the killing of the Righteous One', 'Acts 7:2-53'),
    ('From Egypt to David', 'Psalms 78:1-72'),
    ('From Egypt to the exile', '2 Kings 17:7-23; Psalms 106:6-47; Ezekiel 20:5-32'),
    ('From Egypt to Christ', 'Acts 13:16-41'),
    ('From creation to the prophets, by faith', 'Hebrews 11:3-40'))) + '</ul>')
P('And in these God told it before it came:')
Q('<ul class="places">' + ''.join(f'<li><b>{what}</b> {passages.html(spec)}</li>' for what, spec in (
    ('To Abram, the years in Egypt and the way out', 'Genesis 15:13-16'),
    ('To Israel in the wilderness, the land, the exile and the return', 'Leviticus 26:3-45; Deuteronomy 28:1-30:10; 31:16-32:43'),
    ('To Daniel, the kingdoms from Babylon to the one that is never destroyed', 'Daniel 2:31-45; 7:1-28; 8:1-27; 11:1-12:13'),
    ('To Daniel, the seventy sevens', 'Daniel 9:24-27'),
    ('To the disciples, from the temple of their day to His coming', 'Matthew 24:1-25:46; Mark 13:1-37; Luke 21:5-36'),
    ('To John, the things which must come to pass, to the new heaven and the new earth', 'Revelation 4:1-22:5'))) + '</ul>')

# ------------------------------------------------------------------------------------------------------------ VIII
H('VIII', 'The First And The Last')
P('The one who calls the generations from the beginning is with the last of them too (Isaiah 41:4, quoted at the top). In the last chapter of Scripture the Lord says of Himself,')
Q(S('Revelation 22:13'))
P('That is what Yehvah says of Himself in Isaiah: ' + sq('I am the first and I am the last, and besides me there are no Gods', 'Isaiah', 44, 6) + '. The line has Christ at both of its ends.')
P('How much of it is left, God has not told us. ' + sq('It is not for you to know chronologies or times which the father put in his own authority', 'Acts', 1, 7) + '. But He has told us what this time is for:')
Q(S('2 Corinthians 6:2'))
P('See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish(SLUG, 'From Creation To Eternity', 'All Of Time, In Order', UPDATED)
