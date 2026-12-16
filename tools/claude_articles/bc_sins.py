# Builds docs/claude/basedcamp/sins/index.html, answering the Based Camp episode
# "Sins Aren't Equal: Ranking Activities..." (2026-06-22).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('sins-arent-equal-ranking-activities')

Q(darwin('Romans', 14, 23))

P('In June 2026 Malcolm and Simone Collins released an episode of <i>Based Camp</i> <a href="' + EPU + '">ranking "modern sins"</a> (video games, gambling, sports, dangerous hobbies, pornography) by the damage they do: the time and money they cost, the risk of death, the harm to others. '
  'They begin from a verse in Romans, and some of what they say is right. But they measure sin by its cost to a man\'s life rather than by the law of God, and so they end by calling sin what God does not, and calling harmless what God calls an abomination. '
  'All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', '"Whatever For God Means To You"')
P('Malcolm Collins says,')
Q(bc('And we’ll be using the Romans quote that’s in here, which is like anything you don’t do for God is sin.', 'Malcolm Collins'))
P('and then, ' + bq('whatever for God means to you', 'Basically anything you don’t do that you can’t be like, “This is something I am doing for...” whatever for God means to you.') + '. '
  'But the verse (quoted at the top) does not say "anything you don\'t do for God." It says "everything which is not from faith is sin." Faith is not whatever a man means by it. It is believing what God has said:')
Q(darwin('Romans', 10, 17))
P('And God is not whatever a man means by Him. He is the God who made the heavens and the earth (' + r('Genesis', 1, 1) + '), who gave His law at Sinai, and who sent His son. Without faith in Him, a man cannot please Him at all (' + r('Hebrews', 11, 6) + '), whatever he does.')

H('II', 'Sin Is Measured By God\'s Law')
P('Malcolm Collins says,')
Q(bc('sins are basically a list of things, you know, like don’t cheat on your wife, don’t be mean to people, don’t murder people, like listen to your parents. Stuff that’s just gonna F up your life if you don’t follow it', 'Malcolm Collins'))
P('and Simone Collins says,')
Q(bc('Is there is no universal like good or bad thing, or worse or better sin.', 'Simone Collins'))
P('But sin is not measured by what "F\'s up your life." Sin is breaking God\'s law:')
Q(rendering('', '1 John', 3, 4))
P('The Collinses are right that sins are not all equal. Jesus Himself said to Pilate,')
Q(darwin('John', 19, 11))
P('But the measure of "the greater sin" is God\'s judgment, not a man\'s accounting of hours and dollars. And every sin, the least included, earns death (' + r('Romans', 6, 23) + '):')
Q(rendering('', 'James', 2, 10))

H('III', 'Calling Evil Good')
P('Measuring sin by its cost, the episode ends by excusing what God calls an abomination. Malcolm Collins says,')
Q(bc('a lot of kinks that you may engage with have literally no negative externality but the time you waste.', 'Malcolm Collins'))
P('and Simone Collins, speaking of a man with a "femmification interest," says that had he not spent so much money on it,')
Q(bc('I would not have really seen it as sinful. It’s like, you do you. Like, that’s fun for you.', 'Simone Collins'))
P('But God says,')
Q(darwin('Deuteronomy', 22, 5))
P('Of pornography, Malcolm Collins says ' + bq('AI-generated content would be the lowest because no other human was ever even engaged with that', 'Well, no, AI-generated content would be the lowest because no other human was ever even engaged with that.') + '. But the sin of looking at a woman to desire her is in the heart of the one who looks, whether or not she ever existed:')
Q(darwin('Matthew', 5, 27, 28))
P('See ' + BC('lust', 'In His Heart') + '.')
Q(rendering('', 'Isaiah', 5, 20))

H('IV', 'Pills Cannot Change The Heart')
P('Malcolm Collins says that Jesus ' + bq('obviously didn’t mean exactly that in context', 'Like, he obviously didn’t mean exactly that in context') + ' when He said to take out the eye that causes stumbling, and that a drug that dampens desire fits ' + bq('the vibe of the message', 'but if you’re going with the vibe of the message naltrexone would fit perfectly in this.') + '. He hopes for')
Q(bc('a society where people don’t feel these impulses to the same degree anymore.', 'Malcolm Collins'))
P('Jesus did mean that sin is so serious that losing an eye is better than being thrown into hell:')
Q(darwin('Matthew', 5, 29, 30))
P('But no drug reaches where sin comes from:')
Q(darwin('Mark', 7, 21, 23))
P('A man does not need his impulses dulled. He needs a new heart, which only God gives:')
Q(rendering('', 'Ezekiel', 36, 26))
Q(darwin('John', 3, 3))

H('V', '"Free Range" On Enemies')
P('Asked how to reconcile "you shall not kill" with the killing in the Bible, Malcolm Collins rightly says the word means murder. (Darwin\'s note on Exodus 20:13 says the same: "This word is used for murder.") But then he says,')
Q(bc('It’s basically if the person is an enemy of your people, you have free range on them.', 'Malcolm Collins'))
P('and ' + bq('the Bible’s pretty carte blanche, do what you want', 'But if they are creating negative externalities for your people, the Bible’s pretty carte blanche, do what you want.') + '. '
  'This is false. The killing God commanded in the Bible was by His command, as with Amalek (see ' + BC('amalek', 'Mercy And The Sword') + '), or by the judgment of the law. God gives the sword to the governing authority, not to every man who thinks someone is bad for his people:')
Q(darwin('Romans', 13, 4))
P('To each man He says,')
Q(darwin('Romans', 12, 19, 21))
P('And the law itself commanded kindness to an enemy:')
Q(darwin('Exodus', 23, 4, 5))
Q(darwin('Matthew', 5, 43, 44))

H('VI', 'Conclusion')
P('The Collinses want to rank sins so as to live a better life. But a better life is not the question. Every man has sinned and comes short of the glory of God (' + r('Romans', 3, 23) + '), and it is not the size of his sins that condemns him but the fact of them. '
  'The only remedy is not a better budget of vices but the blood of Christ, received by faith. See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('sins', 'The Greater Sin: Based Camp on Ranking Sins', 'The Greater Sin',
       'Based Camp Ranks Sins By Their Cost')
