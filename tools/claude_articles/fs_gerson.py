# Builds docs/claude/fallenstate/gerson/index.html, answering The Fallen State episode
# "JEWISH PHILANTHROPISTS RUN! Mark & Rabbi Erica Gerson Join Jesse! (#409)" (2025-06-20).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('409')

Q(darwin('John', 5, 46, 47))

P('In June 2025 Jesse Lee Peterson had Mark Gerson, author of <a href="https://www.godwasright.com/"><i>God Was Right</i></a>,' + site('https://www.godwasright.com/', 'The website is for the book <i>God Was Right</i> and names Mark Gerson as its author.') + ' and his wife, Rabbi Erica Gerson, on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 409</a>). '
  'Mark says that every piece of guidance in the Bible is true. But they set the New Testament aside as the book of another faith. Mark says the Hebrew Bible never tells a wife to obey her husband, and that he is blessed to follow his wife. Both say the Messiah has not yet come, that men are to repair the world until he does, and that God does not seek perfection. '
  'This article shows from the Old Testament itself that they do not believe it. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Every Single Thing The Bible Says Is True"')
P('Mark says he compared the Bible\'s guidance on three dozen subjects with modern social science, and')
Q(fs('Every single thing the Bible says is true.', 'Mark Gerson'))
P('That is right, and it is the reason the rest of this article matters. His book is about the Torah, the five books of Moses. But Moses wrote,')
Q(darwin('Deuteronomy', 18, 15))
P('Peter said that prophet is Jesus (' + r('Acts', 3, 22, 'Acts 3:22-23') + '), and Jesus said Moses "wrote concerning me" (quoted at the top). If every word Moses wrote is true, then the prophet he promised must be heard.')

H('II', '"Part Of A Different Faith Tradition"')
P('Asked whether they read the New Testament, Erica says,')
Q(fs('It\'s just, for us, it\'s part of a different faith tradition, so we might look at it for history or comparative religion, but not as our book that we have as a part of our relationship with God and the Jewish people.', 'Erica Gerson'))
P('But the New Testament is not another tradition\'s book. It is the thing the Hebrew Bible promised to the Jewish people by name:')
Q(S('Jeremiah', 31, 31, 33))
P('And of the prophet Moses promised, God said, ' + sq('the man who does not listen to my word that he speaks in my name, I myself will seek it from him', 'Deuteronomy', 18, 18, 19) + '. To leave His words unread is not to keep the Torah. It is to break it.')

H('III', '"Nothing In The Hebrew Bible ... Tell The Woman To Obey Her Husband"')
P('Mark says of his wife, ' + fq('I mean, she gives me guidance in anything and everything, and I am blessed to be able to follow her.') + ' Peterson asks Erica, a rabbi, whether she follows her husband. She answers from Genesis 2, that God made a helper for the man. Then Mark says,')
Q(fs('But yeah, there\'s nothing in the Hebrew Bible or subsequent Jewish teachings which tell the woman to obey her husband.', 'Mark Gerson'))
P('But the Hebrew Bible says the woman was made for the man and from the man:')
Q(darwin('Genesis', 2, 22, 23))
P('and after the fall God said to her, "your man will be your desire, and he will rule over you" (' + r('Genesis', 3, 16) + '). Sarah called Abraham "my lord" (' + r('Genesis', 18, 12) + '). A husband could cancel his wife\'s vow on the day he heard it (' + r('Numbers', 30, 6, 'Numbers 30:6-8') + '). And when the queen of Persia refused her husband, the decree went out "that every man should be ruling in his house" (' + r('Esther', 1, 22) + ').')
P('Mark cites God\'s word to Abraham, ' + fq('do what Sarah tells you to do') + ' (' + r('Genesis', 21, 12) + '). That was a word about sending away Hagar and Ishmael, "for in Isaac seed shall be called to you." It does not overturn the order of creation. And Isaiah counted it a mark of a people led astray that "women rule over them" (' + r('Isaiah', 3, 12) + '). See ' + FS('garland-hunt', 'Let A Woman Teach') + ' and <a href="../../atc/women/#i-the-curse">Scriptural View Of Women, section I</a>.')

H('IV', '"We Think The Messiah Has Not Come Yet"')
P('Mark says,')
Q(fs('And, you know, we think the Messiah has not come yet, but we\'re preparing.. that we view our role is to prepare the world for the Messiah.', 'Mark Gerson', words='And we think the Messiah has not come yet, but we\'re preparing that we view our roles to prepare the world for the Messiah.'))
P('But Daniel said when He would come and be cut off, and that it would be before the city and the sanctuary were destroyed:')
Q(rendering('', 'Daniel', 9, 25, ref='Daniel 9:25-26'))
P('The sanctuary was destroyed in AD 70.' + fn('This date is not recorded in Scripture. The temple was destroyed at some point, for it is not there today, but we cannot know with certainty when it happened.') + ' The Messiah came before it, as Daniel said, born in Bethlehem, "whose goings forth are from of old, from the days of eternity" (' + r('Micah', 5, 2) + '). See ' + FS('tovia-singer', 'Pierced For His Own Transgressions') + '.')

H('V', '"I Don\'t Think That God Is Seeking Perfection"')
P('Erica says,')
Q(fs('And I don\'t think that God is seeking perfection. God is seeking us to always improve in that way.', 'Erica Gerson'))
P('and that our task is ' + fq('to be like God and partner with God') + ' in repairing the world. Mark says the same: ' + fq('But until the Messiah comes, we have a big job to do, which is to struggle to make the world a better place.') + ' But in their own Bible God said to Abraham, ' + sq('Walk before me and be perfect', 'Genesis', 17, 1) + '. He does seek it, and no man\'s improving reaches it: ' + sq('all our righteousnesses are like a rag of periods', 'Isaiah', 64, 6) + '. The world is not waiting on men to repair it so that the Messiah can come. The Messiah came to bear what men could not repair:')
Q(S('Isaiah', 53, 5, 6))

H('VI', '"We Find Joy In The Struggle"')
P('Peterson asks how a rabbi can teach about God without perfect peace. Mark says, ' + fq('So no, in the Jewish tradition, in Jewish thinking, there\'s no perfect peace.') + ' and ' + fq('we find joy in the struggle') + '. But the prophet said, "The steadfast mind you will keep in peace, peace, because it trusts in you" (' + r('Isaiah', 26, 3) + '). Isaiah names the one through whom that peace comes, ' + sq('Prince of Peace', 'Isaiah', 9, 6) + ', and how: ' + sq('The chastisement of our peace was upon him', 'Isaiah', 53, 5) + '. The peace they do not expect is in the Messiah they do not receive:')
Q(darwin('Romans', 5, 1))

H('VII', '"These Are Children Of God"')
P('Erica hopes that people will say of the Jews, ' + fq('these are children of God and they are no different from you and me') + '. Men are to be defended from those who hate them, Jews as any others. Moses did call Israel God\'s son (' + r('Exodus', 4, 22) + '; ' + r('Deuteronomy', 14, 1) + '). But he and the prophets also say what kind of sons they were. Moses called Israel ' + sq('sons with no faithfulness in them', 'Deuteronomy', 32, 20) + ', Isaiah called them ' + sq('a seed of evildoers, sons who act corruptly', 'Isaiah', 1, 4) + ', and God said through Hosea, ' + sq('you are not my people, and I will not be yours', 'Hosea', 1, 9) + '. So Jesus said to Jews who claimed God as their father, ' + sq('If God were your father, you would love me', 'John', 8, 42) + '. And Paul, a Jew, wrote, ' + sq('not the children of the flesh, these are children of the God', 'Romans', 9, 6, 8, ref='Romans 9:8') + '. See ' + A('jews', 'Ten Lost Tribes? &amp; Who Are The Jews?') + '.')

H('VIII', 'Conclusion')
P('Mark Gerson says God was right, and so He was. But the Gersons do not believe what He said in the books they hold. ' + 'For the Torah he praises points to the prophet like Moses, the Hebrew Bible his wife reads puts the wife under her husband, and the new covenant they call another faith was promised to the house of Israel. The Messiah they wait for has come. "If you were believing Moses, you would be believing me."')

finish('gerson', 'Moses Wrote Of Another: Mark And Rabbi Erica Gerson On The Fallen State', 'Moses Wrote Of Another',
       'How Mark And Erica Gerson Do Not Believe Moses And The Prophets')
