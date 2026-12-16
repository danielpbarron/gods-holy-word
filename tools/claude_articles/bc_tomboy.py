# Builds docs/claude/basedcamp/tomboy/index.html, answering the Based Camp episode
# "The Bible: Marry A Tomboy..." (2026-10-16), on Proverbs 31 and what to look for in a wife.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('the-bible-marry-a-tomboy-real-trad')

Q(rendering('', 'Proverbs', 31, 30))

P('In October 2026 Malcolm and Simone Collins released an episode of <i>Based Camp</i> on <a href="' + EPU + '">what the Bible says to look for in a wife</a>, reading Proverbs 31, Ruth, and the New Testament. '
  'Much of it is right: the woman of Proverbs 31 is not idle, she works with her hands, she buys a field and plants a vineyard, and her husband trusts her. '
  'But the Collinses make her a "tomboy," retranslate the "gentle and quiet spirit" into emotional self-control, and along the way say God would not care how His name is used. '
  'All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'Where The Episode Is Right')
P('Malcolm Collins says the Hebrew word rendered "virtuous" is about strength. Darwin\'s note on it says the same:')
Q(darwin('Ruth', 3, 11))
P('The woman of Proverbs 31 is strong, and she works:')
Q(rendering('', 'Proverbs', 31, 27))
P('And Malcolm Collins is right that the greatest thing said of her is that she fears Yehvah (quoted at the top). Charm and beauty are not what a man should look for first.')

H('II', '"A Manly Wife"')
P('But Malcolm Collins goes further:')
Q(bc('The true trad wife is the tomboy trad wife, Simone.', 'Malcolm Collins'))
P('and of the Greek rendering of the word, ' + bq('A manly wife', 'or a manly slash brave wife. A manly wife.') + '. '
  'The strength of the woman of Proverbs 31 is strength in her work for her house (' + r('Proverbs', 31, 17, 'Proverbs 31:17') + '). It is not a manly look or a manly manner. God forbids a woman to wear what belongs to a man:')
Q(darwin('Deuteronomy', 22, 5))
P('A woman is to be a woman. The same chayil is used of men of valor (Darwin\'s note above), but that does not make the "virtuous woman" a man.')

H('III', 'The Gentle And Quiet Spirit')
P('Malcolm Collins reads 1 Peter 3:4 and says of "gentle and quiet,"')
Q(bc('A more accurate translation here would be who has the self control to not become emotional, which is a very important trait in woman.', 'Malcolm Collins'))
P('Self-control is a good thing. But Peter says "quiet," and a word of the same root is used where Paul says a woman is to learn "in quietness":')
Q(rendering('', '1 Peter', 3, 3, ref='1 Peter 3:3-4'))
Q(rendering('', '1 Timothy', 2, 11, ref='1 Timothy 2:11-12'))
P('Peter goes on to say what this looks like: the holy women "being subject to their own men, as Sarah obeyed Abraham, calling him lord" (' + r('1 Peter', 3, 5, '1 Peter 3:5-6') + '). '
  'And Paul tells the older women to teach the younger to be "keepers at home":')
Q(rendering('', 'Titus', 2, 3, ref='Titus 2:3-5'))
P('Malcolm Collins says of this, ' + bq('I think the working here is the more important part of that line', 'I think the working here is the more important part of that line.') + '. But the line is "keepers at home," together with "being subject to their own men," "so that the word of the God may not be blasphemed."')

H('IV', 'God Cares How His Name Is Used')
P('Discussing the third commandment, Malcolm Collins says,')
Q(bc('And I don’t think God would be so trivial as to care if you use the term God in reference to him or the term Jesus in reference to Jesus in the wrong way.', 'Malcolm Collins'))
P('But God said,')
Q(darwin('Exodus', 20, 7))
P('"Yehvah will not acquit." That is not trivial. As Darwin\'s note says, "The name of Yehvah is who He is." And under the law, the one who cursed the name was put to death:')
Q(darwin('Leviticus', 24, 15, 16))
P('To use the name of God as an exclamation, "Oh my God," is to lift up His name "to the vanity."')

H('V', 'Why God Commanded The Nations Destroyed')
P('Malcolm Collins guesses why God commanded whole nations to be destroyed:')
Q(bc('That just made me realize that might be why god did go with the kill them all strategy in some of these historic battles is because not killing them all created widows and orphans, which caused people who just suffer and slowly die.', 'Malcolm Collins'))
P('God need not be guessed at. He gave His reasons: the wickedness of those nations, and so that they would not teach Israel their abominations:')
Q(darwin('Deuteronomy', 9, 4, 5))
Q(darwin('Deuteronomy', 20, 16, 18))
P('See ' + BC('amalek', 'Mercy And The Sword') + '.')

H('VI', 'Conclusion')
P('"A woman who fears Yehvah, she will be praised." The Collinses are right that this is what a man should look for in a wife. But the fear of Yehvah is not a matter of taste. It is trembling at His word (' + r('Isaiah', 66, 2) + '), and taking it as it is written, not as it can be made to fit a modern ideal. See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('tomboy', 'A Woman Who Fears Yehvah: Based Camp on Proverbs 31', 'A Woman Who Fears Yehvah',
       'Based Camp Says The Bible Wants A Tomboy Wife')
