# Builds docs/claude/basedcamp/index.html: "One Blood", an article by Claude in the manner of Darwin Fish's
# articles, on the Based Camp episode "Does Genesis Argue NPCs Are Real? (Do Pre-Adamites Still Exist?)"
# (Daniel's ask, 2026-12-16). Every quotation of the episode is copied from its transcript on Substack and links
# to the place it is found there (a text-fragment link).
import os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

EP = 'https://basedcamppodcast.substack.com/p/does-genesis-argue-npcs-are-real'
def at(words):
    # a (start, end) pair links a passage whose middle has a stutter left out of the quotation
    if isinstance(words, tuple): return EP + '#:~:text=' + ','.join(urllib.parse.quote(w, safe='') for w in words)
    return EP + '#:~:text=' + urllib.parse.quote(words, safe='')
def bc(text, time, words=None):
    """A block quotation of the episode, linked to the place in its transcript."""
    return f'<blockquote class="tp"><p>{text} (<a href="{at(words or text)}">Based Camp, {time}</a>)</p></blockquote>'
def bq(text, words=None):
    """An inline quotation of the episode, linked to where it is found."""
    return f'"<a href="{at(words or text)}">{text}</a>"'
def A(page, name): return f'<a href="../../atc/{page}/">{name}</a>'

Q(rendering('', '1 Corinthians', 15, 45))

P('On August 10, 2026, Malcolm and Simone Collins released an episode of their podcast <i>Based Camp</i> called '
  '"<a href="' + EP + '">Does Genesis Argue NPCs Are Real? (Do Pre-Adamites Still Exist?)</a>." '
  'The Collinses are the founders of "Techno-Puritanism," a false religion that borrows the names of God, Christ, and Scripture '
  '(see <a href="../technopuritanism/">Deus Ex Machina</a>). In this episode they turn to the book of Genesis and come away with a doctrine '
  'that not every man is a man. They teach that there were men on the earth long before Adam, that many of them were never accountable to God, '
  'and that many such "NPCs" (a gamer\'s word for the computer-run characters in a video game, who have no mind of their own) are still alive today.')
P('Malcolm Collins calls this ' + bq('one of our most offensive religious episodes') + '. It is offensive, but not the way he means. '
  'It is offensive to God, because it denies what He has plainly said. All quotations of the episode below are from its own transcript, and each one links to the place it is found there.')

H('I', 'Genesis Turned Into Evolution')
P('The whole episode rests on this foundation:')
Q(bc('I’m thinking that the story of Genesis 1 is about evolution', '0:09:43'))
P('From there Malcolm Collins says men, as animals, were on the earth for ' + bq('three hundred thousand years', 'three hundred thousand years') + ' before Adam. '
  'But God says how long He took to make everything, and He wrote it in stone with His own finger (' + r('Exodus', 31, 18) + '):')
Q(darwin('Exodus', 20, 11))
P('Each of those days had an evening and a morning (' + r('Genesis', 1, 5) + '; ' + r('Genesis', 1, 31) + '), and man was made on the sixth one. '
  'The Lord Jesus Himself says man was there "from the beginning of creation," not hundreds of thousands of years after it:')
Q(darwin('Mark', 10, 6))
P('To get around Genesis 2:7, Malcolm Collins says the Hebrew word for "formed" (<span lang="he">יָצַר</span>, yâtsar) ' + bq('is used in other places in the Old Testament to mean planned', 'It’s used in other places in the Old Testament to mean planned') + ', '
  'so the verse could mean that God made a plan for man to come out of the dust by evolution. But read the verse:')
Q(darwin('Genesis', 2, 7))
P('This word is the word for what a potter does with clay (see the footnote on "formed"). And the verse does not stop at "formed." God "breathed in his nostrils the breath of life; and the man became a living soul." '
  'A plan does not have nostrils. Paul says the same: "The first man is out of earth, made of dust" (' + r('1 Corinthians', 15, 47) + '). '
  'Evolution is not a reading of Genesis. It is unbelief of Genesis, and "the unbelieving" have their part in the lake of fire (' + r('Revelation', 21, 8) + '; see ' + A('kenham', 'Ken Ham is Full of Hog') + ').')

H('II', 'No Man Before Adam')
P('Malcolm Collins says that if Genesis 1 is evolution and Adam came about 10,000 years ago, then')
Q(bc('the label of human, biblically speaking, does not apply to all Homo sapiens', '0:09:43'))
P('But the Scripture leaves no room for any man before Adam. Before Adam was formed, "there was no man to work the ground":')
Q(darwin('Genesis', 2, 5))
P('Adam is "the first man" (' + r('1 Corinthians', 15, 45) + '). Malcolm Collins quotes this verse himself, and then teaches that other men were there first. Eve is "the mother of all living":')
Q(darwin('Genesis', 3, 20))
P('And every nation of men is from "one blood." Darwin\'s footnote on this verse says it plainly: this verse is "a good one against" the claim that "there was a human race before the creation of Adam."')
Q(darwin('Acts', 17, 26, fix=[('mento', 'men to'), ('theboundaries', 'the boundaries')]))
P('The Collinses try to make "every nation" mean only the "civilized" nations, ' + bq('civilized, organized nations', 'civilized, organized nations') + '. But Paul says every nation of men is "to dwell upon all the face of the earth." '
  'He does not say some nations. He says all of them, everywhere.')
P('Even if there had been other men, the flood would have ended them. God killed every man on the earth except the eight in the ark (' + r('1 Peter', 3, 20) + '):')
Q(darwin('Genesis', 7, 23))
Q(darwin('Genesis', 9, 19))
P('Every man alive today is from Noah, and Noah is from Adam (' + r('Luke', 3, 36, 'Luke 3:36-38') + '). There are no "pre-Adamites" left anywhere, because there were none in the first place.')

H('III', 'Cain\'s Wife And Cain\'s City')
P('The Collinses ask, Who could kill Cain (' + r('Genesis', 4, 14) + ')? Where did Cain\'s wife come from? Who lived in the city he built (' + r('Genesis', 4, 17) + ')? The Scripture answers:')
Q(darwin('Genesis', 5, 4))
P('Adam lived 930 years (' + r('Genesis', 5, 5) + ') and had sons and daughters. Cain\'s wife was one of them, or a daughter of one of them. '
  'The Collinses object that this would be sin, since the law later forbids marrying a sister (' + r('Leviticus', 18, 9) + '). '
  'But that a thing is sin does not mean it did not happen. The Bible is full of the sins of men. Abraham married his half sister:')
Q(darwin('Genesis', 20, 12))
P('And notice how Darwin\'s footnote handles it: Abraham did what the law calls an abomination, and yet God counted him righteous because he believed. '
  'The Scripture does not hide such things. It records them. Men who make up a race of pre-Adamites to avoid a hard thing in the text have not solved anything. They have only added to God\'s words (' + r('Proverbs', 30, 6) + ').')

H('IV', 'Adam Is A Real Man, And Moses Wrote Genesis')
P('On the episode it is said of Adam,')
Q(bc('It clearly isn’t meant to be a specific real individual.', '0:42:38'))
P('But the Scripture counts the generations from Adam the same way it counts the generations from David. Luke ends the genealogy of the Lord Jesus with him:')
Q(darwin('Luke', 3, 38))
Q(rendering('', 'Jude', 1, 14, ref='Jude 14'))
Q(rendering('', '1 Timothy', 2, 13, ref='1 Timothy 2:13-14'))
P('A man who has a son named Seth, lives 930 years, and dies (' + r('Genesis', 5, 5) + ') is a "specific real individual." '
  'Malcolm Collins also says Genesis 1 and 2 ' + bq('come from two different traditions and were merged together in a single story later', 'these stories come from two different traditions and were merged together in a single story later') + '. '
  'But the Lord Jesus quotes Genesis 1:27 and Genesis 2:24 together, as one word from the one God "who made them":')
Q(darwin('Matthew', 19, 4, 5))
P('And He says who wrote it:')
Q(darwin('John', 5, 46, 47))
Q(rendering('', '2 Timothy', 3, 16, ref='2 Timothy 3:16-17'))

H('V', 'Death Is The Wages Of Sin')
P('The Collinses teach that death did not come as a punishment. Malcolm Collins says,')
Q(bc('We die because we are creatures of moral agency', '0:34:14'))
P('and ' + bq('that means that death wasn’t a curse') + '. But God told Adam what would happen if he ate:')
Q(darwin('Genesis', 2, 17))
Q(darwin('Romans', 5, 12))
Q(darwin('Romans', 6, 23))
Q(rendering('', '1 Corinthians', 15, 21, ref='1 Corinthians 15:21-22'))
P('Death is not a badge of "moral agency." It is "the wages of the sin," and it came "through one man." '
  'Malcolm Collins also says the curses on Adam and Eve no longer apply, because women can have epidurals and men can ' + bq('live off of the system', 'many people choose to live off of the system') + '. He calls the curses ' + bq('training wheels') + '. '
  'But the creation is still "subjected to the futility" (' + r('Romans', 8, 20, 'Romans 8:20-22') + '), and every man still returns to the dust (' + r('Genesis', 3, 19) + '). '
  'The curse is removed only in the new Jerusalem: "And every curse will be no more" (' + r('Revelation', 22, 3) + ').')

H('VI', 'Meat Before The Flood')
P('Malcolm Collins says that men were always allowed to eat meat, and that Bible translations which say otherwise are ' + bq('really an intentional mistranslation to attempt to confuse people', 'is just really an intentional mistranslation to attempt to confuse people') + '. '
  'Here is Darwin\'s translation, which is as literal as any:')
Q(darwin('Genesis', 1, 29, 30))
Q(darwin('Genesis', 9, 3))
P('As Darwin\'s footnotes say, before the flood plants were given for food, and after the flood the Lord added meat. "As the green herb, I have given all to you" means just that: as I gave you the herb, now I give you everything. '
  'There is no mistranslation here to confuse anyone. The confusion is in the man who needs the text to fit his evolutionary timeline.')

H('VII', 'Calling God Evil')
P('When the Collinses come to things in the Scripture they do not like, they accuse God. Malcolm Collins says that if Jesus could have gone to the Americas with the gospel and did not, ' + bq('That seems evil. Just evil, evil, evil') + '. '
  'His answer is that Jesus ' + bq('just didn’t have the capability to', 'he just didn’t have the capability to') + ', and that His healings may have been natural recoveries at the right time. '
  'But Jesus is God (' + r('John', 1, 1) + '; ' + r('John', 20, 28) + '), and the healing of the man born blind was something never heard of:')
Q(darwin('John', 9, 32))
P('God was not unable to send the gospel to every nation. He chose not to:')
Q(darwin('Acts', 14, 16, 17))
Q(rendering('', 'Psalm', 147, 19, ref='Psalm 147:19-20'))
P('And He is righteous in it, for no man is without witness (' + r('Romans', 1, 20) + '), and He has mercy on whom He wills:')
Q(darwin('Romans', 9, 18, 20))
P('God kills (' + r('Deuteronomy', 32, 39) + '), God hardens, and God is still holy. See ' + A('lordkills', 'THE LORD KILLS') + ' and ' + A('deception', 'Yehvah Is The Cause of Deception') + '. '
  'To call Him "evil" for what He does is to answer back to God.')

H('VIII', 'Pharaoh, The Canaanites, And Amalek Were Sinners')
P('The Collinses use God\'s judgments on Egypt, the Canaanites, and Amalek to prove that these peoples were not really men in God\'s eyes. Of the Egyptians Malcolm Collins says,')
Q(bc('God may relate to them the same way that he relates to puppies', '1:08:39'))
P('But Pharaoh himself confessed his sin, and the Scripture calls it sin:')
Q(darwin('Exodus', 9, 27))
Q(darwin('Exodus', 9, 34))
P('Puppies do not sin. Pharaoh did. And God says why He drove out the Canaanites: not because they were animals, but because of their iniquity and wickedness:')
Q(darwin('Genesis', 15, 16))
Q(darwin('Deuteronomy', 9, 5))
P('And when God sent Saul against Amalek, He named them for what they were:')
Q(darwin('1 Samuel', 15, 18))
P('"The sinners, Amalek." Malcolm Collins says the story of Saul shows ' + bq('how God wants us to relate to uncivilized people', ('how God wants us to relate to uncivilized', 'people')) + '. '
  'But God did not destroy Amalek because they were "uncivilized." He destroyed them because they sinned, as He said: "I will visit Amalek for what he did to Israel" (' + r('1 Samuel', 15, 2) + ').')

H('IX', 'Every Man Is Accountable To God')
P('The Collinses teach that men who do not examine their own "moral framework" are not accountable to God. Malcolm Collins says,')
Q(bc('a human who is an NPC, who lives an unexamined life, who doesn’t think through their own moral framework, their life may have no more value than the life of an animal.', '0:13:48', ('a human who is an NPC', 'than the life of an animal')))
P('But God has made all the world accountable to Him, Jew and Gentile, with or without the law:')
Q(darwin('Romans', 3, 19))
Q(darwin('Romans', 2, 12))
Q(darwin('Romans', 2, 14, 15))
P('Malcolm Collins reads Romans 2:14-15 on the episode as support for his idea that only some men are moral agents. It says the opposite. '
  'The nations who never had the law of Moses still have a conscience that accuses them, and so they "will also perish without law." '
  'No man is an animal before God. Every man bears His image, and that is why it is a capital crime to kill one:')
Q(darwin('Genesis', 9, 6))
P('Notice the word Darwin translates: "the Adam." Every man whose blood can be shed is "the Adam." There is no other kind of man.')
Q(rendering('', 'James', 3, 9))

H('X', 'Justifying The Wicked')
P('Simone Collins tells a horrifying account of a baby murdered by its mother\'s captors. Malcolm Collins\' answer is,')
Q(bc('These people didn’t have moral agency.', '1:25:29'))
P('Think about what that means. If the men who did this have no "moral agency," then they are no more guilty than a wolf, and they will not be judged. '
  'This teaching does not condemn the wicked. It acquits them. God says,')
Q(rendering('', 'Proverbs', 17, 15))
P('The Scripture says those murderers will be judged, every one of them:')
Q(darwin('Romans', 2, 5, 9))
Q(rendering('', 'Revelation', 21, 8))

H('XI', 'Exalting Themselves And Despising Others')
P('At the end of the episode Malcolm Collins says of the people who commit such evils, ' + bq('I would remove the category of human from the types of people who would do that', 'I would remove the category of human from the types of people who would do that') + '. '
  'He calls the falling birth rate a judgment on people who do not have children, and says, ' + bq('maybe this is the last period of time where God is wiping out, like the second Noah’s flood', 'maybe this is the last period of time where God is wiping out, like the second Noah’s flood') + '. '
  'Simone Collins says,')
Q(bc('There are people who should not be there in the future. There 100% people should not be there in the future.', '1:30:53', ('there are people who should not be there in the future', '100% people should not be there in the future')))
P('These are the words of people who think they are the righteous ones, the "civilized" ones, the real men. The Lord Jesus told a parable about such people:')
Q(darwin('Luke', 18, 9))
Q(darwin('Luke', 18, 14))
P('There is no "civilized" people that God looks on as righteous in themselves. There is no one at all:')
Q(darwin('Romans', 3, 10, 12))
Q(darwin('Romans', 2, 1))
Q(rendering('', 'Ephesians', 2, 3))
P('The Collinses are "by nature children of wrath, as also the rest." God hates all workers of iniquity (' + r('Psalm', 5, 5) + '; see ' + A('godhateseveryone', 'God Hates Everyone') + '), and that includes them.')

H('XII', 'Conclusion')
P('This episode denies the six days of creation, denies that Adam was the first man and a real man, denies that every man is from Adam, denies that Moses wrote Genesis, denies that death is the wages of sin, '
  'accuses God of evil, and teaches that some men are no more than animals who will never be judged. Each of these is a lie against the Word of God. '
  'There is one race of men, from one man, all of them sinners, all of them accountable, and all of them commanded to repent:')
Q(darwin('Acts', 17, 30, 31, fix=[('ofthe', 'of the'), ('inrighteousness', 'in righteousness'), ('himfrom', 'him from')]))
P('See also ' + A('whatmustido', 'What Must I Do To Be Saved?') + ' and ' + A('savednot', 'You Think You\'re Saved, But You\'re Not!'))


write('basedcamp', "One Blood: Based Camp's Pre-Adamite \"NPCs\" Deny The Word Of God",
      "by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish",
      'One Blood', f'''Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists (with his footnotes), otherwise Claude's rendering. Quotations of the episode from its <a href="{EP}">transcript</a>.''',
      sub='Based Camp\'s Pre-Adamite "NPCs" Deny The Word Of God')

# The page lives one level deeper (claude/basedcamp/pre-adamites/, one article per episode; Daniel 2026-12-16),
# and claude/basedcamp/ forwards to it for the address first published.
_old = f'{ROOT}/claude/basedcamp/index.html'
_new = f'{ROOT}/claude/basedcamp/pre-adamites/index.html'
_page = open(_old, encoding='utf-8').read().replace('"../../', '"../../../').replace('"../technopuritanism/', '"../../technopuritanism/')
os.makedirs(os.path.dirname(_new), exist_ok=True)
open(_new, 'w', encoding='utf-8').write(_page)
open(_old, 'w', encoding='utf-8').write('''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/><title>One Blood · God's Holy Word</title>
<meta http-equiv="refresh" content="0; url=pre-adamites/"/><link rel="canonical" href="pre-adamites/"/>
<script>location.replace('pre-adamites/' + location.hash)</script></head>
<body><p>This article has moved to <a href="pre-adamites/">One Blood</a>.</p></body></html>
''')
print('moved to', _new)
