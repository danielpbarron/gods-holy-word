# Builds docs/claude/fallenstate/hebrew-israelite/index.html, answering The Fallen State episode
# "Hebrew Israelite, Captain Tazaryach, Joins Jesse! (#202)" (2021-01-08).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('202')
JEWS1 = '<a href="../../atc/jews/#i-lost-tribes">Ten Lost Tribes? &amp; Who Are The Jews?, section I, "Lost Tribes?"</a>'
JEWS2 = '<a href="../../atc/jews/#ii-the-jews">section II, "The Jews?"</a>'

Q(darwin('Romans', 9, 6, 8))

P('In January 2021 Jesse Lee Peterson had Captain Tazaryach of the <a href="https://www.isupk.com/">Israelite School of Universal Practical Knowledge</a>,' + site('https://www.isupk.com/', 'The website is that of the Israelite School of Universal Practical Knowledge. It is the website of the group, not his own, and it is matched to him by the name of the group alone.') + ' a Hebrew Israelite group, on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 202</a>). '
  'Tazaryach teaches that the Jews are only one of the twelve tribes, that the real Israelites today are blacks, Hispanics and Native Americans, that they are the angels who rebelled, that God hates the white man and loves only Israel, that believing God is keeping the 613 laws, and that Jesus will return to enslave the white people. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Jews Is Just One Tribe"')
P('Tazaryach says,')
Q(fs('So you may see the term Jew, but that only encompasses one tribe or one kingdom, but there\'s two kingdoms, Southern Kingdom, Northern Kingdom. So to put it in proper context, the Israelites of today are the Blacks, Hispanics, and Native Indians in North, Central, and South America, as well as those that are in Africa, Europe, and Asia, the other continents across..', 'Tazaryach', words='So you may see the term Jew, but that only encompasses one tribe or one kingdom'))   # Daniel 2026-12-29: "he’s probably saying across the world, but i can’t hear it"
P('But the ten northern tribes were never lost. God promised, "in their being in the land of their enemies, I will not reject them" (' + r('Leviticus', 26, 44) + '), and after the exile the returned people offered "as a sin offering for all Israel twelve bucks of the goats, according to the number of Israel\'s tribes" (' + r('Ezra', 6, 17) + '). In the New Testament "Jews" means all Israel. Peter preached to "all the house of Israel" in Jerusalem (' + r('Acts', 2, 36) + '), and Paul sets "Jews" against "nations," not against the other tribes: "Or, is the God only of Jews? Is he not also of nations? Yes, also of nations" (' + r('Romans', 3, 29) + '). See ' + JEWS1 + ', and ' + JEWS2 + '.')
P('And whoever the sons of Jacob are by the flesh, that is not what makes a man God\'s. "For not all who are from Israel are these Israel" (quoted at the top). "But, he is a Jew who is so inwardly, a circumcision of heart" (' + r('Romans', 2, 29) + '). "And if you are Christ\'s, then you are Abraham\'s seed, and heirs according to promise" (' + r('Galatians', 3, 29) + ').')

H('II', '"We\'re The Angels That Chose To Disobey God"')
P('Tazaryach says,')
Q(fs('There is no such thing as any angel rebelling against God at all. You know who rebels? We rebel. The reason why blacks and Spanish are in the condition that they\'re in because we\'re the angels that chose to disobey God.', 'Tazaryach'))
P('But Scripture says angels did sin: "For if the God did not spare messengers who sinned, but having cast them into Tartarus" (' + r('2 Peter', 2, 4) + '), and "messengers who did not keep their own rule, but left their own dwelling" (' + r('Jude', 1, 6) + '). Men are not fallen angels. God formed the man from the dust (' + r('Genesis', 2, 7) + '), and "he made from one blood every nation of men" (' + r('Acts', 17, 26) + '). And Christ came for men and not for angels: "For indeed he does not take on messengers, but he takes on the seed of Abraham" (' + r('Hebrews', 2, 16) + ').')

H('III', '"God Hates The White Man Too"')
P('Peterson asks whether hating the white man is not hate. Tazaryach answers, ' + fq('But God hates the white man too.', 'Well, God hates the white man too.') + ' and points to Romans 9:13 and Malachi 1: "The Jacob I loved, and the Esau I hated" (' + r('Romans', 9, 13) + '). But Esau is not the white race. Scripture says who he is: "Now these are the generations of Esau, who is Edom" (' + r('Genesis', 36, 1) + '), and God "laid waste his mountains" (' + r('Malachi', 1, 3) + '). God does hate, but not by skin: "You hate all workers of iniquity" (' + r('Psalms', 5, 5) + '), of every nation. And He saves out of every nation too:')
Q(darwin('Acts', 10, 34, 35))
P('"And he made from one blood every nation of men" (' + r('Acts', 17, 26) + '). In heaven John saw "a great crowd which no one was able to number, out of every nation and tribes and peoples and tongues" (' + r('Revelation', 7, 9) + '). See ' + BC('one-blood', 'From One Blood Every Nation') + '.')

H('IV', '"God Only Loves The Children Of Israel"')
P('Asked whether his God loves white people, Tazaryach says,')
Q(fs('God only loves the children of Israel.', 'Tazaryach'))
P('and, ' + fq('You would have to show me chapter and verse where God loves anyone but the children of Israel.') + ' Here is one:')
Q(S('John', 3, 16))
P('And those whom Christ purchased by His blood are ' + sq('out of every tribe and tongue and people and nation', 'Revelation', 5, 9) + '. Jesus said that many would come from east and west to recline with Abraham, while ' + sq('the sons of the kingdom will be cast out into the outer darkness', 'Matthew', 8, 11, 12) + '. Being an Israelite ' + fq('by birth') + ' saves no one.')

H('V', '"The 613 Laws"')
P('Asked how he knows he believes in God, Tazaryach says,')
Q(fs('Because I keep his commandments. And what are his commandments. His commandments are the 613 laws that you\'re following throughout the Bible.', 'Tazaryach'))
P('He faults Christians because ' + fq('They go to church on Sunday, which is the worship of the sun.', 'They go to church on Sunday, which is the worship of the son.') + ' and because they eat what the law forbids, and he says, ' + fq('God is not in the Christian.') + ' But no man stands before God by keeping the law:')
Q(S('Galatians', 2, 16))
P('The man who rests on the law must keep all of it, and is cursed if he does not (' + r('Galatians', 3, 10) + '). And of foods and days Paul says, ' + sq('let no one judge you in food or in drink, or in respect of a feast or of a new moon or of Sabbaths, which are a shadow of the things about to be', 'Colossians', 2, 16, 17) + '. See ' + A('sabbath', 'The Sabbath') + ' and ' + A('lawofgod', 'The Law of God') + '.')

H('VI', '"Is The White Man The Devil?"')
P('Peterson asks, ' + fq('Is the white man the devil?', 'Is the white man the devil? Yes.') + ' Tazaryach says yes. He says, ' + fq('The white man has never believed in God ever.') + ' He says that Christ ' + fq('is a black man') + ', and to the question whether ' + fq('Jesus will return to Earth and enslave the white people.') + ' he answers, "True." None of this is in the Scripture. The devil is a spirit, ' + sq('the ancient snake, who is called Devil and Satan', 'Revelation', 12, 9) + ', not a race of men. Christ according to the flesh is of the seed of David (' + r('Romans', 1, 3) + '), and to call Him black is to take Scripture further than what it says. When He returns He will judge every man by his works and not by his nation (' + r('Romans', 2, 6, 'Romans 2:6-11') + '). And in Him ' + sq('There is not Jew nor Greek', 'Galatians', 3, 28) + '.')

H('VII', 'Conclusion')
P('Tazaryach gives black men an identity built on bloodline, a salvation built on law, and a God who loves one race. But God does not count His children by the flesh: "not the children of the flesh, these are children of the God. But, the children of the promise are considered for seed."')

finish('hebrew-israelite', 'The Children Of The Flesh Are The Seed: Captain Tazaryach On The Fallen State', 'The Children Of The Flesh Are The Seed',
       'The Errors Of Captain Tazaryach')
