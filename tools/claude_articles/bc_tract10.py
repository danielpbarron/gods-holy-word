# Builds docs/claude/basedcamp/judaism/index.html, answering the Based Camp episode
# "The Question That Breaks Judaism" (Tract 10, 2025-05-02).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('the-question-that-breaks-judaism')

Q(darwin('Deuteronomy', 7, 6, 8))

P('In May 2025 Malcolm and Simone Collins released an episode of <i>Based Camp</i> reading their tenth "tract," <a href="' + EPU + '">"The Question That Breaks Judaism"</a>: why did God choose the Jews? '
  'Malcolm Collins rightly argues that the new covenant was foretold in the Old Testament, so that Christianity is not an addition to it. But he answers the question wrongly, says the Jews who reject Christ still keep a covenant with God, and in the same tract says that Christ\'s death in the place of sinners was invented by Anselm and that the Bible "explicitly argues" Jesus is not God. '
  'All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'Where The Episode Is Right')
P('Malcolm Collins reads Jeremiah\'s promise of a new covenant:')
Q(rendering('', 'Jeremiah', 31, 31, ref='Jeremiah 31:31-33'))
P('He is right that this answers the claim that God\'s word forbids a new covenant. God Himself promised it. And Moses foretold the prophet whom Israel must hear:')
Q(darwin('Deuteronomy', 18, 18, 19))
P('Peter said this prophet is Jesus (' + r('Acts', 3, 22, 'Acts 3:22-26') + ').')

H('II', 'Why The Jews?')
P('Malcolm Collins says of the answer that early Jews had a more accurate conception of God, ' + bq('I would note that this is also what I believe in what I find to be the most satisfying answer.') + ' '
  'But God says why He chose Israel, and it was not for anything in them (quoted at the top): "Not because you were more numerous... but because of Yehvah\'s love for you," and for the oath He swore to their fathers. Nor was it for their righteousness:')
Q(darwin('Deuteronomy', 9, 4, 5))
P('God chooses whom He will, "that the purpose of the God according to election might remain, not from works, but from the one who calls" (' + r('Romans', 9, 11) + '). The question does not break Judaism or Christianity. It is answered by election.')

H('III', 'No Covenant Without The Son')
P('Malcolm Collins says,')
Q(bc('I say all this believing still that Jews have a divine mandate that they are still following a covenant that God gave them.', 'Malcolm Collins'))
P('and that ' + bq('they\'re not like inactive rebellion to God', 'And so they\'re not like inactive rebellion to God.') + '. But Jesus said,')
Q(darwin('John', 5, 23))
Q(darwin('John', 8, 24))
Q(rendering('', '1 John', 2, 23))
P('Paul, a Jew, prayed for Israel\'s salvation, because they were not saved:')
Q(darwin('Romans', 10, 1, 3))
P('The Collinses also say that ' + bq('demographically speaking right now the Jews very obviously have God\'s favor', 'We will also discuss how Christians have to reconcile with the fact that demographically speaking right now the Jews very obviously have God\'s favor') + '. But numbers are not God\'s favor (He chose Israel when they were "the littlest of all the peoples"). The branches were broken off "for the unbelief" (' + r('Romans', 11, 20) + '), and a true Jew is one inwardly:')
Q(darwin('Romans', 2, 28, 29))

H('IV', 'Christ Died In Our Place')
P('The tract says the belief in the son of God bearing sin in the place of sinners')
Q(bc('was added to Christianity by Anselm of Canterbury (c. 1033-1109)'))
P('and that the original texts instead ' + bq('seem to be arguing that Jesus needed to be sacrificed to seal a new covenant') + '. But Jesus said both in one breath:')
Q(darwin('Matthew', 26, 28))
P('"The new covenant," and "for forgiveness of sins." Isaiah wrote it seven hundred years before Christ, and two thousand years before Anselm:')
Q(rendering('', 'Isaiah', 53, 5))
Q(darwin('Matthew', 20, 28))
P('See ' + BC('sacrifice', 'The Lamb Of God') + '.')

H('V', 'Jesus Is God')
P('The tract says,')
Q(bc('The belief that Jesus was literally both God and God\'s son. We have not yet published our tract pointing out that this is not in the Bible and the Bible actually explicitly argues he is not'))
P('and that Jesus called Himself the son of God as the Old Testament called favored men children of God. But the Jews who heard Him did not understand it that way, and He did not correct them:')
Q(darwin('John', 5, 18))
P('Thomas, seeing Him risen, said,')
Q(darwin('John', 20, 28))
P('As Darwin\'s note on John 8:24 says, "if you don\'t believe Joshua is God (John 1:1, 14), you go to hell." See ' + A('heisholygods', 'He Is Holy Gods') + '.')

H('VI', 'Conclusion')
P('The question "Why the Jews?" has a plain answer: Yehvah loved them, and kept His oath. The same love sent His son. Whether Jew or Gentile, "the salvation is not in any other" (' + r('Acts', 4, 12) + '). See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('judaism', 'Because Of Yehvah\'s Love: Based Camp\'s Tenth Tract', 'Because Of Yehvah\'s Love',
       'Based Camp Asks Why God Chose The Jews')
