# Builds docs/claude/abram-to-joshua/index.html: "From Abram To Joshua", the second part of the timeline from creation to eternity
# (Daniel 2026-12-26). Some of the years are printed in the footnotes of Darwin's translation (Genesis 11:26, 32; 47:9, 11, 28; 50:22;
# Exodus 2:2), and the others follow from the ages in the text. The passages of the last section are in timeline_passages/abram-to-joshua.txt.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timeline_article import *

SLUG = 'abram-to-joshua'
UPDATED = 'December 31, 2026'
CALL, SONS, EGYPT, LAW, JOSHUA = ('#' + x for x in ('i-the-call-of-abram', 'ii-isaac-jacob-and-joseph', 'iii-egypt', 'iv-the-law-and-the-wilderness', 'v-joshua'))
points = lambda *items: Q('<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>')
YEARS = ['Year', 'What happened', 'Where']

# ------------------------------------------------------------------------------------------------------------ the beginning
Q(S('Galatians 3:16-17', keep=['σπέρματι (spermati)', 'εἰς χριστὸν (eis christon)']))
P('God made promises to one man. Centuries later He gave a law to the people who had come from him. Paul says that the law did not undo the promise. The promise, the law and the land are what this part of the timeline is about.')
P('This article is the second part of ' + part(MAIN, 'the timeline from creation to eternity') + ', after ' + part('creation-to-babel', 'From Creation To Babel') + '. It goes through that time in order: the call of Abram, then Isaac, Jacob and Joseph, '
  'the years in Egypt, the law and the wilderness, and Joshua. It ends with <a href="#viii-the-passages-on-each-part">a list of the passages of Scripture on each part</a>.')
P('The years are counted from creation. Some of them are in the footnotes of Darwin Fish\'s translation, and the others follow from the ages that Scripture gives.' + own(
  'Darwin gives the year for the birth of Abram, 2078, and for his death, 2253 (on ' + r('Genesis', 11, 26) + '); for the death of Terah, 2213 (on ' + r('Genesis', 11, 32) + '); for Jacob\'s coming into Egypt, 2368 (on ' + r('Genesis', 47, 9) + '), and his death, '
  '2385 (on ' + r('Genesis', 47, 28) + '); for the death of Joseph, approximately 2439 (on ' + r('Genesis', 50, 22) + '); and for the birth of Moses, 2718 (on ' + r('Exodus', 2, 2) + '). On ' + passages.html('Genesis 25:7, 17; 35:29') + ' he counts by the Hebrew '
  'text of Genesis 11, without Cainan (' + r('Luke', 3, 36) + '), and so the years there are 130 less.'))
Q(timeline.strip([
    Mark('Abram', 'year 2078', CALL, lane=2),
    Period('Abraham', 7, 'aqua', '100 years', CALL, tops='34'),
    Mark('The promise', 'year 2153', CALL, off=-2),
    Mark('Isaac', 'year 2178', SONS, lane=2),
    Period('Isaac, Jacob And Joseph', 13, 'aqua', '190 years', SONS, tops='43443'),
    Mark('Into Egypt', 'year 2368', EGYPT),
    Period('Egypt', 9, 'yellow', '430 years', EGYPT, tops='34344334'),
    Fold(),
    Period('Egypt', 20, 'yellow', '430 years', EGYPT, tops='43443343'),
    Mark('Moses', 'year 2718', EGYPT, off=-5.33, left=True),
    Mark('The law', 'year 2798', LAW, lane=2, left=True),
    Period('The Wilderness', 4, 'magenta', '40 years', LAW, tops='4344', right=True),
    Mark('The Jordan', 'year 2838', JOSHUA, left=True),
    Period('Joshua', 4, 'green', 'length not given', JOSHUA, tops='3434', kind='hollow')],
    'The timeline from Abram to Joshua',
    'A column is about fifteen years, and in the wilderness it is ten. Hollow squares are a time whose length Scripture does not give. How high the columns are means nothing. Each name leads to its section.'))

# ------------------------------------------------------------------------------------------------------------ I
H('I', 'The Call Of Abram')
how('aqua', '100 years, from the birth of Abram to the birth of Isaac (Genesis 11:26; 21:5).', 'The Call Of Abram')
P('Abram came from a family that served other gods (Joshua 24:2). Stephen tells where he was when God appeared to him:')
Q(S('Acts 7:2-3', keep=['In the OT God\'s first recorded encounter']))
P('His father Terah took him out of Ur of the Chaldeans to go to the land of Canaan. They came to Haran and stayed there, and Scripture does not say why (Genesis 11:31). Then Abram went on:')
Q(S('Genesis 12:1-4', keep=['Here we see the Lord’s call to forsake his family', 'See Galatians 3:8-9', 'Note Hebrews 11:8']))
P('Those words promise him a great nation and a blessing for all the families of the earth, and when he had come into the land, God promised it to his seed (Genesis 12:7). This part of the timeline goes as far as the day when Israel had become that '
  'nation and had that land (Genesis 46:3; Joshua 21:43). The blessing is in Christ, who is the seed (Galatians 3:8, 16).')
P('God did not give the land to Abram himself: ' + sq('he did not give him an inheritance in it, not even a judgment of foot', 'Acts', 7, 5) + '.')
table('when', YEARS, [
    ('2078', 'Abram is born.', 'Genesis 11:26'),
    ('Not given', 'The God of the glory appears to him in Mesopotamia.', 'Acts 7:2-3'),
    ('2153', 'Abram, at 75, leaves Haran. In Canaan God promises the land to his seed.', 'Genesis 12:4-7'),
    ('Not given', 'He goes down to Egypt in a famine, and God plagues Pharaoh because of Sarai.', 'Genesis 12:10-20'),
    ('Not given', 'Lot separates from him and pitches his tent as far as Sodom.', 'Genesis 13:5-13'),
    ('Not given', 'Abram strikes the kings who took Lot, and Melchizedek blesses him.', 'Genesis 14:1-20'),
    ('Not given', 'He believes in Yehvah, and God cuts a covenant with him.', 'Genesis 15:1-21'),
    ('2163', 'After ten years in the land he takes Hagar.', 'Genesis 16:3'),
    ('2164', 'Ishmael is born. Abram is 86.', 'Genesis 16:15-16'),
    ('2177', 'Abram, at 99, is named Abraham, and he is circumcised.', 'Genesis 17:1-27'),
    ('The same year', 'Three Men come to Abraham. God overthrows Sodom and Gomorrah.', 'Genesis 18:1-19:29'),
    ('2178', 'Isaac is born. Abraham is 100.', 'Genesis 21:1-5')])
SUB('A', 'Melchizedek')
P('Lot was dwelling in Sodom when four kings made war against five and took him away (Genesis 14:8-12). Abram went after them with 318 men of his house and brought back Lot and all the rest (Genesis 14:14-16). Then Melchizedek came:')
Q(S('Genesis 14:18-20', keep=['מַלְכִּי־צֶדֶק (malkiy-tsedeq)', 'Abram gave Melchizedek a tenth of all']))
Q(D('statement', 'ii-god', 'We believe Melchizedek is God (Genesis 14:18-20; Hebrews 7:1-4), because Melchizedek is an eternal Man with no "beginning of days, nor end of life" (Hebrews 7:3).'))
P('More than a thousand years later David wrote, ' + sq('You are a priest forever after the order of Melchizedek', 'Psalms', 110, 4, ref='Psalm 110:4') + ', and those words were spoken to Christ (Hebrews 5:5-6). That priesthood is older than the one the law gave to Levi. '
  'Levi was not yet born, and he paid tithes to Melchizedek through Abraham (Hebrews 7:9-10).')
SUB('B', 'He Believed In Yehvah')
P('Abram had no child, and he said so to God (Genesis 15:2-3).')
Q(S('Genesis 15:5-6', keep=['Sarai, who was ten years younger than Abram', 'As illustrated here, believing what God says']))
P('There was no law of Moses then, and Abram was not yet circumcised.')
Q(D('lawofgod', None, 'Abraham was not under the law, yet he was accounted righteous by God (Genesis 15:6) and received the promise that in him all the nations would be blessed (Genesis 12:3; 18:18; 22:18; Galatians 3:8).'))
P('He became the father of all who believe as he did: ' + sq('Know therefore that those who are out of faith, these are sons of Abraham', 'Galatians', 3, 7) + '.')
SUB('C', 'Four Hundred Years Told Beforehand')
P('Abram asked how he would know that he would inherit the land (Genesis 15:8). God told him what the next centuries would bring:')
Q(S('Genesis 15:13-18', keep=['What is going on here?', 'כָּרַת (kârat)', 'Iniquities not yet complete?']))
P('All of it came. His seed went to Egypt (Genesis 46:6), and the Egyptians made them slaves (Exodus 1:13-14). God judged Egypt (Exodus 12:12). They came out with silver and gold (Exodus 12:35-36), and they went back to the land (Joshua 3:17).')
P('Men who cut a covenant passed between the parts of the animal (Jeremiah 34:18-19). Here Abram was in a deep sleep (Genesis 15:12), and an oven of smoke and a torch of fire passed between the pieces. Paul says of the inheritance, ' +
  sq('the God granted it to Abraham through promise', 'Galatians', 3, 18) + '.')
P('The land had to wait, because the iniquity of the Amorites was not yet complete. That comes again <a href="#the-iniquity-of-the-amorites">under Joshua</a>.')
SUB('D', 'Circumcision')
P('Thirteen years after Ishmael was born God appeared to Abram and gave him a new name. ' + sq('Your name shall be Abraham, for I have made you a father of many nations', 'Genesis', 17, 5) + '. And He gave him a sign:')
Q(S('Genesis 17:10-11', keep=['This is quite a sign!']))
P('Paul asks whether Abraham was circumcised or not when his faith was accounted to him for righteousness:')
Q(S('Romans 4:9-11', keep=['Abraham was declared righteous in Genesis 15 while uncircumcised']))
P('The ages in Genesis show how long before it was. He had no child when he believed (Genesis 15:2-6), and Ishmael was thirteen years old when they were circumcised (Genesis 17:25).')
SUB('E', 'The Three Men And Sodom')
P('In the same year God came to him again:')
Q(S('Genesis 18:1-2'))
Q(D('gen18', 'i-genesis-18', 'These three Men are the Lord.'))
P('They ate what he set before them (Genesis 18:8), and God told him that Sarah would have a son at the appointed time (Genesis 18:14). Two of the Men went on to Sodom (Genesis 18:22; 19:1). God would have spared the city for ten righteous (Genesis 18:32).')
Q(S('Genesis 19:24-25', keep=['Awesome!']))
Q(D('gen18', 'ii-genesis-19', 'God (the two Men) destroyed the cities of the plain, and God (the two Men) sent Lot out of the midst of the overthrow.'))
Q(D('homosexuality', 'ii-homosexuality-is-evil', 'In the first book of the Bible in the first mention of homosexuality, the Lord shows His utter disgust for the practice.'))
P('He set those cities as ' + sq('an example to those about to live ungodly', '2 Peter', 2, 6) + '. The Lord says that the day He is revealed will be like the day when Lot came out from Sodom (Luke 17:28-30). That day is in the last part of this series, ' +
  part('end-times', 'The Timeline Of The End') + '.')

# ------------------------------------------------------------------------------------------------------------ II
H('II', 'Isaac, Jacob And Joseph')
how('aqua', '190 years, from the birth of Isaac until Jacob came into Egypt (Genesis 25:26; 47:9).', 'Isaac, Jacob And Joseph')
P('Sarah had always been barren (Genesis 11:30), and she was ninety years old (Genesis 17:17).')
Q(S('Genesis 21:1-3', keep=['יִצְחָק (yitschâq)']))
Q(D('believers', 'iii-from-abram-to-moses', 'Moving from this point in history, finally, after 2000 years, we have a woman recorded as a woman of faith, Sarah (Hebrews 11:11).'))
table('when', YEARS, [
    ('2178', 'Isaac is born.', 'Genesis 21:1-7'),
    ('Not given', 'Hagar and Ishmael are sent away.', 'Genesis 21:8-21'),
    ('Not given', 'Abraham offers up Isaac.', 'Genesis 22:1-19'),
    ('2215', 'Sarah dies at 127.', 'Genesis 23:1-2'),
    ('2218', 'Isaac, at 40, takes Rebekah.', 'Genesis 24:67; 25:20'),
    ('2238', 'Esau and Jacob are born. Isaac is 60.', 'Genesis 25:24-26'),
    ('2253', 'Abraham dies at 175.', 'Genesis 25:7-10'),
    ('About 2315', 'Jacob flees to Haran. On the way, in a dream, he sees Yehvah upon the ladder.', 'Genesis 27:41-28:15'),
    ('About 2335', 'He comes back after twenty years, and a Man wrestles with him.', 'Genesis 31:41; 32:22-30'),
    ('About 2346', 'Joseph, at 17, tends the flock with his brothers. He is sold into Egypt.', 'Genesis 37:2, 28'),
    ('2358', 'Isaac dies at 180.', 'Genesis 35:28-29'),
    ('About 2359', 'Joseph, at 30, stands before Pharaoh.', 'Genesis 41:46'),
    ('2368', 'Jacob, at 130, comes into Egypt. It is the second year of the famine.', 'Genesis 45:6; 47:9')])
P('Scripture gives the age of Abraham when Isaac was born, of Isaac when Esau and Jacob were born, and of Jacob when he came into Egypt. The four years marked "about" are worked out from the age of Joseph.' + own(
  'Joseph was 30 when he stood before Pharaoh (' + r('Genesis', 41, 46) + '). After that came seven years of plenty and two of famine (' + passages.html('Genesis 41:47-54; 45:6') + '), so he was about 39 when Jacob came to Egypt at 130, and Jacob was about 91 when Joseph was born. '
  'Darwin has the same ages in his footnote on ' + r('Genesis', 50, 22) + '. Joseph was born when Jacob had served fourteen years for his women (' + passages.html('Genesis 30:25-26; 31:41') + '), so Jacob was about 77 when he came to Haran and about 97 when he left it.'))
lives([('Abraham', 2078, 2253, 175), ('Sarah', 2088, 2215, 127), ('Ishmael', 2164, 2301, 137), ('Isaac', 2178, 2358, 180), ('Jacob', 2238, 2385, 147), ('Joseph', 2329, 2439, 110)],
      2070, 2445, 2368, 'aqua', 'Into Egypt', 'The years of Abraham, Sarah, Ishmael, Isaac, Jacob and Joseph')
P('Jacob was 15 years old when Abraham died, so the three of them dwelt in tents in the same land in the same years (Hebrews 11:9). When Isaac called Esau to bless him, he was old, and he said that he did not know the day of his death (Genesis 27:1-4). '
  'He lived some 43 years more.')
SUB('A', 'The Two Sons')
P('Ishmael was 14 when Isaac was born (Genesis 16:16; 21:5). When Isaac was weaned, Sarah saw Ishmael mocking, and she told Abraham to cast out the bondwoman and her son (Genesis 21:8-10). God told him to listen to her, ' +
  sq('for in Isaac seed shall be called to you', 'Genesis', 21, 12) + '. Paul says what the two women are:')
Q(S('Galatians 4:22-26', keep=['ἀλληγορούμενα (allêgoroumena)']))
Q(D('divorce', 'x-divorce-in-faith', 'The second reason given for Abraham\'s divorce of Hagar is that Sarah and Hagar and their children were symbolic of the two covenants God made with the children of Israel (Galatians 4:21-31).'))
P('The covenant at Mount Sinai was then still more than six hundred years ahead.')
SUB('B', 'The Offering Of Isaac')
P('Scripture does not say how old Isaac was when God tested Abraham:')
Q(S('Genesis 22:1-2', keep=['מֹּרִיָּה (moriyyâh)']))
P('More than a thousand years later Solomon built the house of Yehvah on mount Moriah (2 Chronicles 3:1).')
P('Abraham bound his son and took the knife, and the messenger of Yehvah called to him from the heavens to stop. Then he offered a ram instead of Isaac (Genesis 22:9-13). He considered that God is able to raise the dead:')
Q(S('Hebrews 11:17-19', keep=['ἐν παραβολῇ (en parabolê)']))
P('James says that by those works his faith was made perfect (James 2:21-22).')
Q(D('hermeneutics', 'ii-whole-counsel', 'In other words, saving faith has works. If there are no works, there is no saving faith, and thus no righteousness and no salvation.'))
P('Then God swore by Himself:')
Q(S('Genesis 22:16-18', keep=['Here Abraham has the gospel preached to him']))
SUB('C', 'The Older Shall Serve The Younger')
P('Rebekah was barren too, until Isaac entreated Yehvah for her. Twins struggled together within her, and she went to seek Yehvah (Genesis 25:21-22).')
Q(S('Genesis 25:23', keep=['Malachi 1:2-5']))
P('Paul says why God told her this before they were born:')
Q(S('Romans 9:11-13', keep=['Malachi 1:2-3']))
Q(D('calvinarmin', 'ii-unconditional-election-or-conditional-election-john-calvi', 'God\'s choice regarding Jacob and Esau was not based on anything they might do. It was not even based on whether they would believe or not, because believing is "good" '
    '(Lamentations 3:26), and verse 11 says before they had "done any good."'))
SUB('D', 'Israel')
P('Jacob fled from Esau. On the way to Haran he saw in a dream a ladder that reached to the heavens, and Yehvah stood upon it and gave him the promises of Abraham:')
Q(S('Genesis 28:13-14'))
P('He served Laban, whom Darwin\'s translation calls White, for twenty years, fourteen for his two daughters and six for his flock (Genesis 31:41). Then he went back with eleven sons (Genesis 32:22), and on the way,')
Q(S('Genesis 32:24-30', keep=["יִשְׂרָאֵל (yisrâ'êl)"]))
P('Hosea says who the Man was: ' + sq('even Yehvah, Gods of the hosts', 'Hosea', 12, 5) + '. Benjamin was born after this (Genesis 35:16-18). So there were twelve sons, and from them came the twelve tribes of Israel (Genesis 35:22-26; 49:28).')
SUB('E', 'Joseph')
P('Joseph\'s brothers hated him (Genesis 37:4). He was seventeen when he tended the flock with his brothers (Genesis 37:2). He was sold for twenty pieces of silver and brought to Egypt (Genesis 37:28). At thirty he stood before Pharaoh, who set him over all the land (Genesis 41:41, 46). Famine brought '
  'his brothers to him, and he told them who had sent him there:')
Q(S('Genesis 45:5-8', keep=['This sentence is completely true']))
P('When their father was dead, he said it again: ' + sq('you meant bad against me. Gods, he meant it for good', 'Genesis', 50, 20) + '.')
P('So the seed of Abraham came into a land that was not theirs, as God had told him (Genesis 15:13).')

# ------------------------------------------------------------------------------------------------------------ III
H('III', 'Egypt')
how('yellow', '430 years (Exodus 12:40-41).', 'Egypt')
Q(S('Exodus 12:40-41', keep=['This 430 years is also mentioned in Galatians 3:17']))
table('when', YEARS, [
    ('2368', 'Jacob comes into Egypt. His house is seventy souls.', 'Genesis 46:26-27; 47:9'),
    ('2385', 'He blesses his sons and dies at 147.', 'Genesis 47:28; 49:28-33'),
    ('About 2439', 'Joseph dies at 110.', 'Genesis 50:22-26'),
    ('Not given', 'A king who did not know Joseph makes them slaves.', 'Exodus 1:8-14'),
    ('2715', 'Aaron is born.', 'Exodus 7:7'),
    ('2718', 'Moses is born.', 'Exodus 2:1-2; 7:7'),
    ('2758', 'Moses, at 40, flees to Midian.', 'Exodus 2:11-15; Acts 7:23-29'),
    ('2798', 'Moses, at 80, stands before Pharaoh. God strikes Egypt and brings Israel out.', 'Exodus 7:7; 12:40-41')])
SUB('A', 'Seventy Souls')
P('God spoke to Jacob in the night on his way there:')
Q(S('Genesis 46:3-4', keep=['In 430 years (Exodus 12:40-41) God made him a great nation']))
P('Seventy went in (Genesis 46:27). About 600,000 men on foot came out, besides the children (Exodus 12:37).')
P('Stephen says that 75 went in (Acts 7:14). The old Greek translation has 75, "which may be why Stephen declares 75," Darwin says in his footnote on ' + r('Genesis', 46, 27) + '.')
SUB('B', 'The Scepter Of Judah')
P('Before he died Jacob told his sons what would happen to them ' + sq('in the latter days', 'Genesis', 49, 1) + '. To Judah he said,')
Q(S('Genesis 49:10'))
P('In his footnote Darwin says that Shiloh here "appears to be speaking of Christ." The scepter came to Judah with David, more than eight hundred years later (1 Chronicles 28:4), and ' + sq('it is evident that our lord has risen out of Judah', 'Hebrews', 7, 14) + '.')
P('Joseph died some 54 years after his father. He knew that they would not stay in Egypt:')
Q(S('Genesis 50:24-25', keep=['Genesis 15:16; Hebrews 11:22']))
P('Moses took the bones with him (Exodus 13:19). They were buried at Shechem (Joshua 24:32), some four hundred years after Joseph died.')
SUB('C', 'A King Who Did Not Know Joseph')
Q(S('Exodus 1:8-12'))
P('God did this:')
Q(S('Psalm 105:24-25'))
P('The king told the midwives to kill the sons, but they feared the Gods and let them live (Exodus 1:15-17). Then he commanded all his people to cast every son into the river (Exodus 1:22).')
P('In Egypt Israel served other gods (Joshua 24:14; Ezekiel 20:7-8). Darwin counts those in Scripture who followed the Lord in the time from Abram to Moses:')
Q(D('believers', 'iii-from-abram-to-moses', 'This gives us a grand total of only eight righteous men and seven godly women that are identified. This does not mean there were not others (Genesis 18:19), but as far as any documentation of godly people, Scripture records only a '
    'few.'))
SUB('D', 'The Four Hundred And Thirty Years')
P('Paul says that the law came 430 years after the covenant that God had confirmed (Galatians 3:17, quoted at the top). In his footnote on Exodus 12:40 Darwin says that these are the same 430 years, and in his articles he counts '
  + DI('blog4', None, 'the 430 years Israel spent in Egypt') + '. Asked for this article whether they begin with Abraham or with Jacob in Egypt, he answered, "Jacob." The rest of this section is Claude\'s own reading, not his.')
P('God gave Abram the promise when he was 75. By the years on this page the law came 645 years after that. But God gave the covenant to more than one:')
Q(S('Psalm 105:8-10'))
P('The last time that Genesis tells of God speaking to Jacob is the night on his way into Egypt (Genesis 46:2-4). From that year until the law are the 430 years.')
P('Others begin the 430 years with the promise to Abram. Then 215 of them had passed when Jacob came into Egypt, and Israel was there for the other 215. The old Greek translation of Exodus 12:40 has '
  'both lands, "the land of Egypt and the land of Chanaan" (in Brenton\'s English). But the Hebrew says only Egypt, and God told Abram that his seed would serve and be afflicted for 400 years in a land not theirs (Genesis 15:13; Acts 7:6).')
P('There is one thing that is hard to fit into 430 years. God said that they would return in the fourth generation (Genesis 15:16), and Darwin\'s footnote on Exodus 6:20 names the four: Levi, Kehath, Amram and Moses. Kehath was born before Jacob came into '
  'Egypt (Genesis 46:11). He lived 133 years, Amram lived 137 (Exodus 6:18, 20), and Moses was 80 (Exodus 7:7). Together that is 350 years. Also, the mother of Moses was Jochebed, a daughter of Levi, born to him in Egypt (Numbers 26:59). Levi died '
  'about 94 years into the 430,' + own(
      'Jacob had served seven years when he took Leah, and Levi was her third son (' + passages.html('Genesis 29:20-34') + '). So Jacob was about 87 when Levi was born, and Levi was about 43 when Jacob came into Egypt at 130. Levi lived 137 years (' + r('Exodus', 6, 16) + ').') +
  ' and Moses was born 350 years into them.')
P('Scripture does not say how these go together. It does say 430 years, and that is the count on this page.')
SUB('E', 'The Burning Bush')
P('The parents of Moses hid him three months by faith (Hebrews 11:23). Then he was set in the reeds in an ark, and the daughter of Pharaoh took him for her son (Exodus 2:3-10). At forty he fled to Midian (Acts 7:23-29). When another forty years were '
  'fulfilled, God called to him out of a burning bush (Acts 7:30; Exodus 3:1-4):')
Q(S('Exodus 3:6', keep=['See Matthew 22:23-32']))
P('Abraham had died 545 years before. Darwin adds in his footnote on ' + r('Acts', 7, 32) + ' that by this saying Abraham, Isaac and Jacob "were all physically resurrected already." Then Moses asked God for His name:')
Q(S('Exodus 3:14', keep=["אֶהְיֶה אֲשֶׁר אֶהְיֶה ('ehyeh 'asher 'ehyeh)", "אֶהְיֶה ('ehyeh) - Jesus noted Himself"]))
P('The Lord said, ' + sq('before Abraham was, I am', 'John', 8, 58) + '.')
SUB('F', 'The Ten Plagues')
P('Pharaoh would not let them go, because God hardened his heart (Exodus 4:21; 10:1). God told him the reason:')
Q(S('Exodus 9:16', keep=['“in all the earth” - see also Deuteronomy 2:25']))
Q(D('macwars', 'ii-hypocrisy', 'God raised Pharaoh up, hardened his heart, and made him harden his heart (Romans 11:36), so that Pharaoh would not let Israel go until God had displayed His awesome power (Exodus 10:1).'))
table('when', ['Plague', 'What God did', 'Where'], [
    ('1. Blood', 'The water of the river turns to blood, and the fish die.', 'Exodus 7:14-25'),
    ('2. Frogs', 'Frogs come up and cover the land.', 'Exodus 8:1-15'),
    ('3. Lice', 'The dust becomes lice on man and beast. The magicians say, "This is the finger of Gods!"', 'Exodus 8:16-19'),
    ('4. Flies', 'Swarms of flies ruin the land. There are none in Goshen, where Israel dwells.', 'Exodus 8:20-32'),
    ('5. Livestock', 'The livestock of Egypt dies. From the livestock of Israel not one dies.', 'Exodus 9:1-7'),
    ('6. Boils', 'Boils break out on man and beast, and on the magicians.', 'Exodus 9:8-12'),
    ('7. Hail', 'Hail with fire strikes all that is in the field. There is none in Goshen.', 'Exodus 9:13-35'),
    ('8. Locusts', 'Locusts eat all that the hail left.', 'Exodus 10:1-20'),
    ('9. Darkness', 'There is thick darkness for three days. The sons of Israel have light.', 'Exodus 10:21-29'),
    ('10. The firstborn', 'At midnight God strikes all the firstborn of Egypt, from man to beast.', 'Exodus 11:1-10; 12:29-30')])
SUB('G', 'The Passover')
P('On the fourteenth day of the first month Israel slaughtered one of the flock for each household and put the blood on the doorposts and the lintel (Exodus 12:3-7). God said,')
Q(S('Exodus 12:12-14', keep=['וּפָסַחְתִּי עֲלֵכֶם', 'See Ezekiel 45:21']))
P('More than fourteen hundred years later Christ died on that same day of the year:')
Q(D('thursday', 'ii-the-14th-and-15th-of-abib', "1 Corinthians 5:7 says Christ is our Passover. Exodus 12, Leviticus 23:5, and Numbers 28:16 mark the Passover to be on the 14th. That's the day Christ died on the cross - the 14th of Abib."))
SUB('H', 'Through The Sea')
P('God went before them in a pillar of cloud by day and a pillar of fire at night (Exodus 13:21). Pharaoh came after them with his army (Exodus 14:5-9). God divided the sea, and Israel went through it on dry ground. When the Egyptians went in after them, the '
  'waters returned, and not one of them remained (Exodus 14:21-28).')
Q(S('Exodus 14:30-31', keep=['But, they did not hold fast and endure to the end']))
Q(D('howcanagodoflovesendpeopletohell', None, 'For example, why did God kill the firstborn of Egypt (Exodus 12:29-30)? Psalm 136:10 says because His mercy endures forever. Why did the Lord destroy the Egyptian army in the Red Sea? Psalm 136:15 says because His mercy '
    'endures forever.'))

# ------------------------------------------------------------------------------------------------------------ IV
H('IV', 'The Law And The Wilderness')
how('magenta', '40 years, from the way out of Egypt to the Jordan (Joshua 4:19; 5:6).', 'The Law And The Wilderness')
P('God had Moses write down their travels (Numbers 33:2). For the first two years and for the last one Scripture gives many of the days:')
table('when', ['When', 'What happened', 'Where'], [
    ('Year 1, month 1, day 14', 'The passover is slaughtered. At midnight the firstborn of Egypt die.', 'Exodus 12:6, 29'),
    ('Day 15', 'Israel goes out.', 'Numbers 33:3'),
    ('Month 2, day 15', 'They come to the wilderness of Sin, and God gives them manna.', 'Exodus 16:1-15'),
    ('Month 3', 'They come to Mount Sinai. God speaks the ten words, and the covenant is cut.', 'Exodus 19:1-20:17; 24:3-8'),
    ('40 days', 'Moses is on the mountain with God. The people make the golden calf.', 'Exodus 24:18; 32:1-6'),
    ('40 days more', 'He is there again, and the ten words are written on new tablets.', 'Exodus 34:1-28'),
    ('Year 2, month 1, day 1', 'The dwelling is raised up, and the glory of Yehvah fills it.', 'Exodus 40:17, 34'),
    ('Month 2, day 1', 'The men who can go to war are to be numbered. They are 603,550.', 'Numbers 1:1-3, 46'),
    ('Month 2, day 20', 'They leave Sinai.', 'Numbers 10:11-12'),
    ('The same year', 'Twelve men spy out the land for forty days. The people do not believe God, and He turns them back into the wilderness, forty years in all.', 'Numbers 13:1-14:35'),
    ('38 years', 'All the men of war of that generation die.', 'Deuteronomy 2:14-16'),
    ('Not given', 'Korah and those with him rise up against Moses. The earth swallows them, and fire from Yehvah consumes 250 men.', 'Numbers 16:1-35'),
    ('Month 1, year not given', 'They come to Kadesh, and Miriam dies there.', 'Numbers 20:1'),
    ('Year 40, month 5, day 1', 'Aaron dies at 123.', 'Numbers 33:38-39'),
    ('The same year', 'Those who look at the serpent of bronze live. Israel strikes Sihon and Og and takes their land.', 'Numbers 21:4-35'),
    ('The same year', 'Balaam is hired to curse Israel, and he blesses it. Israel is joined to Baal of Peor, and 24,000 die.', 'Numbers 22:1-25:9'),
    ('The same year', 'The men who can go to war are numbered again. They are 601,730.', 'Numbers 26:1-65'),
    ('Month 11, day 1', 'Moses begins to speak the words of Deuteronomy.', 'Deuteronomy 1:1-5'),
    ('Not given', 'Moses dies at 120. Israel weeps for him thirty days.', 'Deuteronomy 34:5-8'),
    ('Month 1, day 10', 'They come up out of the Jordan, five days short of forty years after they went out of Egypt.', 'Joshua 4:19')])
SUB('A', 'The Covenant At Sinai')
P('From the mountain God told Moses what to say to them:')
Q(S('Exodus 19:4-6'))
P('They answered, ' + sq('All that Yehvah speaks, we will do', 'Exodus', 19, 8) + '. God spoke the ten words, the ten commandments, to them out of the fire (Deuteronomy 4:12-13), and Moses sprinkled the blood of the covenant on the people (Exodus 24:8). He told them later that God had not '
  'cut this covenant with their fathers (Deuteronomy 5:3). Paul says what the law was for, and how long:')
Q(S('Galatians 3:19', keep=['προσετέθη (prosetethê)']))
Q(D('lawofgod', 'i-what-purpose-then-does-the-law-serve', 'In other words, when a man sees the standard of God (the law), and therefore sees his sinfulness (Jeremiah 17:9), he can then see his need for a Savior (Luke 18:13).'))
P('No one was ever saved by keeping it.')
Q(D('lawofgod', None, 'In fact, salvation has always been through faith, even for those under the law (Habakkuk 2:4; Romans 1:17; 4:1-16; Galatians 3:11; Hebrews 10:38; 11:1-32).'))
SUB('B', 'The Golden Calf')
P('They had just said, ' + sq('All that Yehvah says we will do and be obedient', 'Exodus', 24, 7) + '. Moses was forty days on the mountain, and they told Aaron to make them Gods to go before them (Exodus 32:1).')
Q(S('Exodus 32:4-5', keep=['חַג לַיהוָה (chag layhvâh)']))
Q(D('catholicism', 'viii-idolatry', 'When Aaron made a golden calf for the Israelites, the golden calf represented Yahweh (translated, "the LORD" in the NKJV), the true God.'))
P('About three thousand men fell that day (Exodus 32:28). Of God it is written, ' + sq('he said he would exterminate them, had not Moses his chosen one stood in the breach before him', 'Psalms', 106, 23, ref='Psalm 106:23') + '. Afterward He passed before Moses and proclaimed His name:')
Q(S('Exodus 34:6-7'))
SUB('C', 'A Dwelling For God')
Q(S('Exodus 25:8-9', keep=['The Lord showed Moses these things']))
P('It was raised up on the first day of the second year, and the glory of Yehvah filled it (Exodus 40:17, 34). The priests who serve by the law ' + sq('serve a copy and shadow of the heavenly things', 'Hebrews', 8, 5) + '.')
P('God was to be worshiped there as He had commanded. Nadab and Abihu, the sons of Aaron, brought fire that He had not commanded, and they died before Him (Leviticus 10:1-2).')
Q(D('christmas', 'iii-not-commanded-but-forbidden', 'The Lord has not given us the freedom to worship Him any way we choose. Nadab and Abihu learned this the hard way.'))
SUB('D', 'They Did Not Believe')
P('In the second year they came to Kadesh, near the land. Twelve men spied it out for forty days, and ten of them said, ' + sq('We are not able to go up to the people, for they are stronger than us', 'Numbers', 13, 31) + '. Caleb and Joshua told the '
  'people not to fear, but the people said to stone them (Numbers 13:30; 14:6-10).')
Q(S('Numbers 14:11'))
P('The land was spied out for forty days, and they were to bear their iniquities for forty years, a day for a year (Numbers 14:34). At the end of it not a man was left of those who had been numbered at Sinai, except Caleb and Joshua (Numbers 26:64-65).')
Q(S('Hebrews 3:16-19', keep=['Τινὲς (tines)']))
Q(D('believers', 'iv-the-time-of-moses', 'Even though they were under the law, they nonetheless had the gospel preached to them (Hebrews 4:1-2). Yet, most of them went to hell (1 Corinthians 10:5).'))
SUB('E', 'The Rock And The Serpent')
P('All that time God fed them. They ate manna for forty years (Exodus 16:35), and their clothes did not wear out (Deuteronomy 8:4). Twice He gave them water out of a rock (Exodus 17:6; Numbers 20:11). Paul says who that rock was:')
Q(S('1 Corinthians 10:1-6', keep=["See Darwin's translation Exodus 17:6; Numbers 20:7-11", 'τύποι (tupoi)']))
P('In the last year they spoke against God again, and He sent snakes that bit them (Numbers 21:5-6). When they confessed their sin, He gave them a way to live:')
Q(S('Numbers 21:8-9'))
P('The Lord says what this looked ahead to:')
Q(S('John 3:14-15'))
SUB('F', 'Told Beforehand')
P('In that last year God also told what was still to come:')
points('A star from Jacob. Balaam, who had been hired to curse Israel, said, ' + sq('I see him and not now. I behold him and not near. A star shall tread from Jacob', 'Numbers', 24, 17) + '.',
       'A prophet like Moses. ' + sq('Yehvah your Gods shall raise up a prophet from your midst from your brethren like me. You shall listen to him', 'Deuteronomy', 18, 15) + '. Peter says that God raised Him up in Joshua, His servant (Acts 3:22-26).',
       'Israel scattered. ' + sq('And Yehvah will scatter you in all the peoples from the end of the earth and unto the end of the earth', 'Deuteronomy', 28, 64) + '.',
       'Israel brought back. ' + sq('And Yehvah your Gods will bring you into the land that your fathers possessed', 'Deuteronomy', 30, 5) + '. Darwin\'s footnote on ' + r('Deuteronomy', 30, 6) + ' says that this was "fulfilled in the books of Ezra and Nehemiah."')
P('The scattering and the return under Ezra and Nehemiah belong to the next part of the timeline, ' + part('judges-to-christ', 'From The Judges To Christ') + '.')
SUB('G', 'The Death Of Moses')
P('At Kadesh God told Moses to speak to the rock, and he struck it (Numbers 20:8-11). Yehvah said to him and to Aaron, ' + sq('Because you did not believe in me to make me holy to the eyes of the sons of Israel, therefore you will not bring this assembly to the land which I have given to them', 'Numbers', 20, 12) + '. God showed it to him from the top of the Pisgah (Deuteronomy 34:1-4).')
Q(S('Deuteronomy 34:5-7'))
P('Michael and the devil argued over his body (Jude 9). More than fourteen hundred years later three of the disciples saw Moses and Elijah in glory, speaking with the Lord (Luke 9:28-32).')
SUB('H', 'Job')
P('Job lived somewhere in or after these years:')
Q(D('believers', 'iv-the-time-of-moses', 'It is difficult to give any exact time for when the righteous men Job, Elihu, Eliphaz, Bildad, and Zophar (Job 1:1; 32:1f; 34:2) were on the earth, but the book of Job indicates it was sometime during and/or after the Exodus.'))
P('He shows it from the word Rahab in Job 9:13 and 26:12. In Isaiah 30:7; 51:9 and Psalms 87:4; 89:10 that is a name for Egypt.')

# ------------------------------------------------------------------------------------------------------------ V
H('V', 'Joshua')
how('green-', 'about six years from the Jordan until the land was divided (Joshua 14:7-10). Scripture does not say how long Joshua lived after that.', 'Joshua')
P('God said to Joshua, ' + sq('Moses my servant is dead. And now, arise and go over this Jordan', 'Joshua', 1, 2) + '.')
table('when', YEARS, [
    ('2838, month 1, day 10', 'The waters of the Jordan stand still, and Israel crosses on dry ground.', 'Joshua 3:14-17; 4:19'),
    ('Day 14', 'They keep the passover. They eat from the land, and the manna ceases.', 'Joshua 5:10-12'),
    ('Not given', 'The wall of Jericho falls on the seventh day.', 'Joshua 6:1-21'),
    ('Not given', 'Joshua reads the law to all Israel at Ebal and Gerizim.', 'Joshua 8:30-35'),
    ('Not given', 'The Sun stands still for about a day.', 'Joshua 10:12-14'),
    ('About 2844', 'The land is divided. Caleb is 85.', 'Joshua 14:1-14'),
    ('Not given', 'The tent of meeting is set up at Shiloh.', 'Joshua 18:1'),
    ('Not given', 'Joshua cuts a covenant with the people at Shechem, and he dies at 110.', 'Joshua 24:25-29')])
SUB('A', "The Leader Of Yehvah's Army")
P('By Jericho Joshua met a Man:')
Q(S('Joshua 5:13-15', keep=['This is similar to Exodus 3:5']))
Q(D('lordisaman', 'i-god-appears-as-a-man', 'In Joshua 5:13-15 the Lord appears to Joshua exactly as Exodus 15:3 says, as a literal Man of war.'))
SUB('B', 'The Sun Stood Still')
Q(S('Joshua 10:12-14', keep=['Hezekiah experienced a miracle with the Sun']))
SUB('C', 'The Iniquity Of The Amorites')
P('God had told Abram that the iniquity of the Amorites was not yet complete (Genesis 15:16). Nearly seven hundred years later it was, and Moses told Israel why the land was given to them:')
Q(S('Deuteronomy 9:5'))
P('Leviticus 18 tells what the nations there had done, and it says that the land vomited them out (Leviticus 18:24-28). No city but Gibeon made peace with Israel (Joshua 11:19).')
Q(S('Joshua 11:20', keep=['לְחַזֵּק (lechazzêq)']))
P('In Jericho Rahab the prostitute, whom Darwin\'s translation calls Rachab, had heard what God did at the sea forty years before, and she hid the spies (Joshua 2:4-11). ' + sq('By faith Rachab the prostitute did not perish with those who disobeyed', 'Hebrews', 11, 31) + '.')
SUB('D', 'Not A Word Fell')
Q(S('Joshua 21:43-45'))
Q(D('believers', 'v-the-time-of-joshua', "This is a unique time of history. As should be evident already, it is not the norm for the masses of humanity to follow the Lord. But in Joshua's day, and during the lives of the elders who outlived Joshua, the Israelites believed "
    'in the Lord.'))
SUB('E', 'You Are Not Able To Serve Yehvah')
P('Before he died Joshua gathered the tribes at Shechem and told them what God had done for them since Terah (Joshua 24:1-13). Then he said,')
Q(S('Joshua 24:14-15'))
P('They said that they would serve Yehvah (Joshua 24:16-18). Joshua answered,')
Q(S('Joshua 24:19', keep=["אֱלֹהִים קְדֹשִׁים ('elohiym qedoshiym)", 'אֵל־קַנּוֹא הוּא', "Why does Joshua say He won't forgive them?"]))
P('They did serve Him, all the days of Joshua and of the elders who outlived him (Joshua 24:31). Then ' + sq('a new generation arose after them who did not know Yehvah', 'Judges', 2, 10) + '. With them the next part of the timeline begins, ' +
  part('judges-to-christ', 'From The Judges To Christ') + '.')

# ------------------------------------------------------------------------------------------------------------ VI
H('VI', 'What We Are Not Told')
points('In what year God first appeared to Abram.',
       'How the death of Terah goes with the years of Abram. Genesis says that Terah was 70 when he begot Abram, Nahor and Haran, and that he died in Haran at 205 (Genesis 11:26, 32). So he lived for 60 years after Abram had left Haran at 75 (Genesis 12:4). '
       'But Stephen says that God moved Abram to the land ' + sq('after the death of his father', 'Acts', 7, 4) + '. Some say because of this that Terah was 130 when Abram was born. Asked about it for this article, Darwin answered, "70."',
       'How old Isaac was when he was offered.',
       'Which Pharaohs these were. Genesis and Exodus do not name them.',
       'In what year the sons of Israel became slaves.',
       'How the four generations from Levi to Moses fill <a href="#the-four-hundred-and-thirty-years">the 430 years</a>.',
       'When most of what happened in the thirty-eight years in the wilderness happened.',
       'Where Moses is buried. ' + sq('And no man knows his grave unto this day', 'Deuteronomy', 34, 6) + '.',
       'How old Joshua was at the Jordan, and so in what year he died.',
       'In what years Job lived.')

# ------------------------------------------------------------------------------------------------------------ VII
H('VII', 'The Seed Of Abraham')
P('Israel had the land, and not a word had fallen from what God had spoken. But it was not the last rest:')
Q(S('Hebrews 4:8-9', keep=['Ἰησοῦς (iêsous)', 'σαββατισμὸς (sabbatismos)']))
P(sq('For we who believed do enter into the rest', 'Hebrews', 4, 3) + '.')
Q(D('notbyworks', 'v-if-by-works-no-salvation', 'This rest is faith in Christ. It is where the believer "does not work" to be found righteous in the sight of God (Romans 4:5).'))
P('Nor was that land all that Abraham looked for. He dwelt in the land in tents, and he was ' + sq('waiting for the city having the foundations, whose craftsman and builder is the God', 'Hebrews', 11, 10) + '. That city is at the other end of the timeline (Revelation 21:2, 10-14).')
P('The promises were spoken to Abraham and to his seed, who is Christ (Galatians 3:16). So those who are in Christ have them too:')
Q(S('Galatians 3:26-29'))
P('See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

# ------------------------------------------------------------------------------------------------------------ VIII
H('VIII', 'The Passages On Each Part')
P('These lists try to hold every passage of Scripture on each part. Left out are the laws themselves, except where they tell when or why they were given, and the many places that only name Abraham, Moses or the law in passing. A passage that speaks of more than '
  'one part is in more than one list.')
lists(SLUG, {
    'The Call Of Abram': [cite('believers', 'iii-from-abram-to-moses'), cite('gen18'), cite('heisholygods', 'i-various-testimonies'), cite('lawofgod')],
    'Isaac, Jacob And Joseph': [cite('believers', 'iii-from-abram-to-moses'), cite('calvinarmin', 'ii-unconditional-election-or-conditional-election-john-calvi'), cite('lordisaman', 'i-god-appears-as-a-man')],
    'Egypt': [cite('movieexodus'), cite('macwars', 'ii-hypocrisy'), cite('thursday', 'ii-the-14th-and-15th-of-abib')],
    'The Law And The Wilderness': [cite('believers', 'iv-the-time-of-moses'), cite('lawofgod', 'i-what-purpose-then-does-the-law-serve'), cite('sabbath'), cite('christmas', 'iii-not-commanded-but-forbidden')],
    'Joshua': [cite('believers', 'v-the-time-of-joshua'), cite('lordisaman', 'i-god-appears-as-a-man')]})

finish(SLUG, 'From Abram To Joshua', 'The Promise, The Law And The Land', UPDATED)
