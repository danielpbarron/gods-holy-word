# Builds docs/claude/basedcamp/martyrdom/index.html, answering the Based Camp episode
# "Tract 6: Why We Believe In A Technopuritan God" (2024-06-14), on Winwood Reade as a prophet.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('tract-6-why-we-believe-in-a-technopuritan')

Q(rendering('', 'Isaiah', 8, 20))

P('In June 2024 Malcolm and Simone Collins released an episode of <i>Based Camp</i> reading their sixth "tract," <a href="' + EPU + '">on why they believe their religion is true</a>. '
  'Its answer is a Victorian book, Winwood Reade\'s <i>The Martyrdom of Man</i> (1872), which they add to their Bible because it foretold flight, new engines, and lab-grown food. In the same episode they say they throw out the book of Revelation. '
  'This is contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'A Sign That Comes True')
P('The tract says the only way God could prove a text was His was')
Q(bc('to include something totally unfakeable that anyone could independently verify, like a detailed prediction of future events in a widely printed yet somehow almost entirely forgotten Victorian work.'))
P('But God told Israel what to do with a prophet whose sign comes true, if he leads them after other gods:')
Q(darwin_text('Deuteronomy', 13, 1, '“If a prophet<sup', ' [4H5]', 'Deuteronomy 13:1-3'))
P('Reade wrote that God ' + bq('does not deign to have personal relations with us human atoms that are called men', 'God is so great that he does not deign to have personal relations with us human atoms that are called men.') + ', and that')
Q(bc('Those who desire to worship their Creator must worship him through mankind.'))
P('That is another god. Whatever Reade guessed about engines and flying machines, "you shall not listen to the words of that prophet."')

H('II', '"I Send To You Prophets"')
P('The tract says,')
Q(bc('Another example would be lines in the Bible where Jesus warns us of future prophets to come (Matthew 23:34), then Paul gives us criteria for vetting their revelations (Thessalonians 5:20-21).'))
P('But read what Jesus said:')
Q(darwin('Matthew', 23, 34, 36))
P('The prophets He sent were sent to the scribes and Pharisees He was speaking to, who would "kill and crucify" and "scourge in your synagogues," and the judgment would come "upon this generation." It is not a promise of Victorian prophets. '
  'And Paul\'s "test all things" (' + r('1 Thessalonians', 5, 21) + ') means test them by the word of God: "To the law and to the testimony!" (quoted at the top).')

H('III', 'Revelation Is Scripture')
P('Malcolm Collins names among the books they throw out ' + bq('the book of revelations', 'examples would be like the book of revelations') + ', which he says he does not think is inspired by God.')
P('But Revelation pronounces a blessing on those who keep it:')
Q(rendering('', 'Revelation', 1, 3))
P('and a curse on those who take away from it:')
Q(rendering('', 'Revelation', 22, 19))
P('The Collinses take away a book God wrote and add one He did not.')

H('IV', 'Why The Son Had To Die')
P('The tract says,')
Q(bc('I could not understand why God would need to sacrifice himself in the form of a man to forgive man for his sins. Why not just choose to forgive man?'))
P('Because God is just. He cannot call the guilty innocent without the penalty being paid:')
Q(rendering('', 'Hebrews', 9, 22))
P('In Christ\'s blood God is both "just and the justifier of the one of faith of Joshua":')
Q(darwin('Romans', 3, 25, 26))
P('Reade, quoted in the tract, says the opposite of the gospel: ' + bq('The soul must be sacrificed; the hope in immortality must die.') + ' But Jesus said,')
Q(darwin('John', 11, 25, 26))

H('V', '"Use Sin Like Meat"')
P('The tract says,')
Q(bc('But to aspire to not sin at all, to think oneself capable of living a sinless life, is in itself a sin.'))
P('and')
Q(bc('We are to use sin like meat to tame the animal that still lives inside us, an evolutionary scar.'))
P('No one in this life is without sin (' + r('1 John', 1, 8) + '). But John wrote, "these things I write to you, so that you do not sin" (' + r('1 John', 2, 1) + '). And God does not tell men to feed the flesh with sin. He says,')
Q(darwin('Romans', 13, 14))
Q(darwin('Romans', 6, 1, 2))

H('VI', 'Conclusion')
P('The Collinses looked for a sign and found a Victorian book that told them what they already believed. But "an evil and adulterous generation seeks after a sign" (' + r('Matthew', 12, 39) + '), and the sign God gave is the resurrection of His son. See ' + BC('abrahamic-faith', 'No God Formed After Me') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('martyrdom', 'To The Law And To The Testimony: Based Camp\'s Sixth Tract', 'To The Law And To The Testimony',
       'Based Camp Makes A Victorian Book Scripture')
