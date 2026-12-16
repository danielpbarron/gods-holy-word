# Builds docs/claude/basedcamp/lust/index.html, answering the Based Camp episode
# "Fapping Good? Actually Read The Bible..." (2024-10-02).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('fapping-good-actually-read-the-bible')

Q(darwin('Matthew', 5, 27, 28))

P('In October 2024 Malcolm and Simone Collins released an episode of <i>Based Camp</i> on <a href="' + EPU + '">what the Bible says about sexuality</a>, and in particular about masturbation and pornography. '
  'They are right that the Scripture does not forbid masturbation. But from there they go on to defend pornography, and to say that lusting after women other than your wife was wrong in the Middle Ages but is not wrong in an age of AI. '
  'That is contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'Where The Episode Is Right')
P('Malcolm Collins asks of masturbation, ' + bq('why didn\'t he ever mentioned it anywhere in the Bible, anywhere in the Bible?') + ' Darwin\'s Statement of Faith says the same, that Scripture does not condemn masturbation: "Although it is typically done in wickedness (Matthew 15:19 \'evil thoughts\'), it can be done in godliness (Titus 1:15)" (' + A('statement', 'Statement of Faith') + '). '
  'And the story of Onan, so often used against it, is about something else. Onan "ruined it on the ground, to not give seed to his brother":')
Q(darwin('Genesis', 38, 9, 10))
P('But notice what Darwin says next: "Masturbation with evil imaginations, which could include the use of pornographic material, is most certainly wicked (see also Job 31:1-4; Proverbs 6:25)" (' + A('masturbation', 'Masturbation') + '). That is where the episode goes wrong.')

H('II', 'Lust Is Not Tied To An Era')
P('Malcolm Collins says,')
Q(bc('During the medieval era, it really was good to not be lusting after women other than your wife. But in a modern era where you know, you have AI and drawing stuff and everything like that.', 'Malcolm Collins'))
Q(bc('the Bible can be interpreted two ways for two different technological contexts', 'Malcolm Collins'))
P('and he says he would ' + bq('categorize porn consumption in the same category of immoral action as video games', 'so, so I would say that I would categorize porn consumption in the same category of immoral action as video games') + '. '
  'But Jesus did not say "everyone who looks at a woman" in the first century. He said "everyone," and His words do not change with the technology:')
Q(darwin('Matthew', 24, 35))
Q(rendering('', 'Job', 31, 1))
Q(rendering('', 'Proverbs', 6, 25))
Q(rendering('', '1 Thessalonians', 4, 3, ref='1 Thessalonians 4:3-5'))
P('A man who looks at pornography to desire the woman in it "already committed adultery with her in his heart" (quoted at the top). That a drawing or an AI image shows her makes no difference to the heart that looks. See ' + BC('adam-eve', 'What The Garden Says') + ', section V.')

H('III', '"By Their Fruits"')
P('The episode\'s main argument is from statistics: that where pornography is restricted, other crimes rise. From this Malcolm Collins says,')
Q(bc('If one interpretation leads to more corruption, more harm, and more sin, then It\'s the wrong interpretation.', 'Malcolm Collins'))
P('and he cites "By their fruits you will know them." But Jesus said that of false prophets, not of His own commandments:')
Q(darwin('Matthew', 7, 15, 17))
P('God\'s commands are not tested by our forecasts of their results. To break one because breaking it is expected to do good is the very thing Paul condemned:')
Q(darwin('Romans', 3, 8))

H('IV', 'Conclusion')
P('The Collinses rightly refuse to add to the Scripture where it is silent. But they take away from it where it speaks. The Lord Jesus spoke plainly about looking at a woman to desire her, and right after it He said it is better to lose an eye than for the whole body to be thrown into hell (' + r('Matthew', 5, 29, 'Matthew 5:29-30') + '; see ' + BC('amalek', 'Mercy And The Sword') + ', section VI).')

finish('lust', 'In His Heart: Based Camp on Pornography and the Bible', 'In His Heart',
       'Based Camp Says Lust Was Wrong In The Middle Ages')
