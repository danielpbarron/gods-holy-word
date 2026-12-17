# Builds docs/claude/fallenstate/hebrew-israelite/index.html, answering The Fallen State episode
# "Hebrew Israelite, Captain Tazaryach, Joins Jesse! (#202)" (2021-01-08).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('202')
JEWS1 = '<a href="../../atc/jews/#i-lost-tribes">Ten Lost Tribes? &amp; Who Are The Jews?, section I, "Lost Tribes?"</a>'
JEWS2 = '<a href="../../atc/jews/#ii-the-jews">section II, "The Jews?"</a>'

Q(darwin('Romans', 9, 6, 8))

P('In January 2021 Jesse Lee Peterson had Captain Tazaryach of the Israelite School of Universal Practical Knowledge, a Hebrew Israelite group, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 202</a>). '
  'Tazaryach teaches that the Jews are only one of the twelve tribes, that the real Israelites today are blacks, Hispanics and Native Americans, that they are the angels who rebelled, and that God hates the white man. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Jews Is Just One Tribe"')
P('Tazaryach says,')
Q(fs('So you may see the term Jew, but that only encompasses one tribe or one kingdom, but there\'s two kingdoms, Southern Kingdom, Northern Kingdom. So to put it in proper context, the Israelites of today are the Blacks, Hispanics, and Native Indians in North, Central, and South America, as well as those that are in Africa, Europe, and Asia, the other continents across the country.', 'Tazaryach'))
P('But the ten northern tribes were never lost. God promised, "in their being in the land of their enemies, I will not reject them" (' + r('Leviticus', 26, 44) + '), and after the exile the returned people offered "as a sin offering for all Israel twelve bucks of the goats, according to the number of Israel\'s tribes" (' + r('Ezra', 6, 17) + '). In the New Testament "Jews" means all Israel. Peter preached to "all the house of Israel" in Jerusalem (' + r('Acts', 2, 36) + '), and Paul sets "Jews" against "nations," not against the other tribes: "Or, is the God only of Jews? Is he not also of nations? Yes, also of nations" (' + r('Romans', 3, 29) + '). See ' + JEWS1 + ', and ' + JEWS2 + '.')
P('And whoever the sons of Jacob are by the flesh, that is not what makes a man God\'s. "For not all who are from Israel are these Israel" (quoted at the top). "But, he is a Jew who is so inwardly, a circumcision of heart" (' + r('Romans', 2, 29) + '). "And if you are Christ\'s, then you are Abraham\'s seed, and heirs according to promise" (' + r('Galatians', 3, 29) + ').')

H('II', '"We\'re The Angels That Chose To Disobey God"')
P('Tazaryach says,')
Q(fs('There is no such thing as any angel rebelling against God at all. You know who rebels? We rebel. The reason why blacks and Spanish are in the condition that they\'re in because we\'re the angels that chose to disobey God.', 'Tazaryach'))
P('But Scripture says angels did sin: "For if the God did not spare messengers who sinned, but having cast them into Tartarus" (' + r('2 Peter', 2, 4) + '), and "messengers who did not keep their own rule, but left their own dwelling" (' + r('Jude', 1, 6) + '). Men are not fallen angels. Every man comes from Adam, whom God formed from the dust (' + r('Genesis', 2, 7) + '), and Christ came for men and not for angels: "For surely not of messengers does he take hold, but of Abraham\'s seed he takes hold" (' + r('Hebrews', 2, 16) + ').')

H('III', '"God Hates The White Man Too"')
P('Peterson asks whether hating the white man is not hate. Tazaryach answers, ' + fq('Well, God hates the white man too.') + ' and points to Romans 9:13 and Malachi 1: "The Jacob I loved, and the Esau I hated" (' + r('Romans', 9, 13) + '). But Esau is not the white race. Scripture says who he is: "Now these are the generations of Esau, who is Edom" (' + r('Genesis', 36, 1) + '), and God "laid waste his mountains" (' + r('Malachi', 1, 3) + '). God does hate, but not by skin: "You hate all workers of iniquity" (' + r('Psalms', 5, 5) + '), of every nation. And He saves out of every nation too:')
Q(darwin('Acts', 10, 34, 35))
P('"And he made from one blood every nation of men" (' + r('Acts', 17, 26) + '). In heaven John saw "a great crowd which no one was able to number, out of every nation and tribes and peoples and tongues" (' + r('Revelation', 7, 9) + '). See ' + BC('pre-adamites', 'One Blood') + '.')

H('IV', 'Conclusion')
P('Tazaryach gives black men an identity built on bloodline. But God does not count His children by the flesh: "not the children of the flesh, these are children of the God. But, the children of the promise are considered for seed."')

finish('hebrew-israelite', 'Children Of The Promise: Captain Tazaryach On The Fallen State', 'Children Of The Promise',
       'A Hebrew Israelite On The Twelve Tribes, Fallen Angels, And Race')
