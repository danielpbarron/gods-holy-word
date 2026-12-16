# Builds docs/claude/basedcamp/adam-eve/index.html, answering the Based Camp episode
# "The Adam & Eve Story Does Not Say What You Remember" (2024-02-21).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('the-adam-and-eve-story-does-not-say')

Q(darwin('Romans', 5, 12))

P('In February 2024 Malcolm and Simone Collins released an episode of <i>Based Camp</i> called "<a href="' + EPU + '">The Adam &amp; Eve Story Does Not Say What You Remember</a>." '
  'They read Genesis 2 and 3 and come away saying that the tree of the knowledge of good and evil was ' + bq('just a regular tree', 'It was just a regular tree') + ', that the story ' + bq('doesn\'t really talk about sin anywhere', 'It doesn\'t really talk about sin anywhere') + ', that death was not a punishment, that the curses were meant to be undone by medicine, that Satan is ' + bq('a facet of God', 'It is a facet of God') + ', and that ' + bq('Man is made God, eventually', 'Man is made God, eventually, millions of years from now') + '. '
  'Each of these is contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'God Named The Tree')
P('The episode says,')
Q(bc('There was never a tree of knowledge of good and evil in the garden.'))
P('and that the knowledge of good and evil was only ' + bq('man\'s ability to make decisions about what is good and evil', 'man\'s ability to make decisions about what is good and evil in the same way') + ', so that the tree ' + bq('didn\'t actually need to have any special or magical properties to it') + '. But God is the one who made the tree and named it:')
Q(darwin('Genesis', 2, 9))
Q(darwin('Genesis', 2, 16, 17))
P('And after they ate, God Himself said what the eating had done:')
Q(darwin('Genesis', 3, 22))
P('To say "there was never a tree of knowledge of good and evil" is to say Yehvah Gods called a tree by a name it did not have. Man did not climb up to God\'s knowledge by eating it, either. As Darwin\'s footnote on Genesis 3:7 says, "with this opening of the eyes, came an ignorance and a darkening of understanding (Ephesians 4:18)."')
Q(darwin('Genesis', 3, 6, 7))

H('II', 'Genesis 3 Is About Sin')
P('The episode says,')
Q(bc('The concept of original sin, like eating the apple being original sin, I don\'t really get that from the piece. It doesn\'t really talk about sin anywhere.'))
Q(bc('I do not like the term original sin because I do not believe this story talks about sin.'))
P('But God told Adam why he was cursed: "Because you have listened to the voice of your woman and have eaten from the tree which I commanded you." To eat what God commanded not to eat is sin, and the rest of the Scripture calls it that:')
Q(darwin('Genesis', 3, 17))
Q(darwin('Romans', 5, 19))
Q(rendering('', '1 Timothy', 2, 13, ref='1 Timothy 2:13-14'))
P('"Through one man the sin entered into the world" (' + r('Romans', 5, 12) + ', quoted at the top). "Through the disobedience of the one man the many were made sinners." Every one of Adam\'s children is born "dead in the trespasses and the sins" (' + r('Ephesians', 2, 1, 'Ephesians 2:1-3') + '; see Darwin\'s footnote on Romans 5:12 above).')
P('The episode even says that the rules of good and evil that a society lives by are themselves the sin: ' + bq('General utilitarianism is original sin. Banning pornography is original sin.') + ' But the sin in the garden was not making a rule. It was breaking the one God had made.')

H('III', 'Death Is The Wages Of Sin')
P('The episode says that being sent away from the tree of life was not a punishment:')
Q(bc('It\'s not one of the punishments. It is a consequence.'))
P('But God told Adam beforehand what the eating would bring, "in the day you eat from it, dying you shall die" (' + r('Genesis', 2, 17) + '). Darwin\'s footnote there says "this \'dying you shall die\' literally happened. They ate (Genesis 3:6) and died spiritually (Ephesians 2:1 \'dead in trespasses and sins\') and physically died years later." Death is what God pays sinners for their sin:')
Q(darwin('Romans', 6, 23))
Q(darwin('Genesis', 3, 19))
Q(rendering('', '1 Corinthians', 15, 21, ref='1 Corinthians 15:21-22'))
P('The episode also says the tree of life ' + bq('is a metaphorical thing', 'this apple of everlasting life is a metaphorical thing') + ', because no one has run into ' + bq('an angel flipping about a flaming sword') + '. But God placed real cherubs and a real sword at a real garden "to guard the way to the tree of life":')
Q(darwin('Genesis', 3, 23, 24))
P('Darwin\'s footnote: "Here it is evident the Lord did not want man to have eternal life via the tree of life." And that tree is still real. It is in the paradise of God, and Jesus promises it to those who overcome:')
Q(rendering('', 'Revelation', 2, 7))
Q(rendering('', 'Revelation', 22, 14))

H('IV', '"You Will Be Like Gods"')
P('The worst thing in this episode is near the end:')
Q(bc('Man is made God, eventually, millions of years from now, a God that lives outside of time through this cycle of intergenerational improvement, right?', 'Malcolm Collins'))
P('and for this reason it says ' + bq('ultimate life extension, beyond just like health extension, is sinful', 'This is why ultimate life extension, beyond just like health extension, is sinful') + ', because a man who lived forever could not ' + bq('improve fast enough or meaningfully enough to ever become God') + '. '
  'This is the very promise the serpent made in the garden this episode is reading:')
Q(darwin('Genesis', 3, 4, 5))
P('And this is what God says about any god "formed" after Him:')
Q(rendering('', 'Isaiah', 43, 10))
Q(rendering('', 'Isaiah', 44, 6))
P('Man will never be God, not in a million years nor in a billion. Eternal life is not the danger the episode makes it. It is "the gift of the God ... in Christ Joshua our lord" (' + r('Romans', 6, 23) + ').')

H('V', 'Nakedness Is Not A "Social Construct"')
P('The episode says,')
Q(bc('Is being nude really evil? No, it\'s not really evil. It is a social construct that man Tell the other man about what is evil.', 'Malcolm Collins'))
P('Before they sinned, "they were not ashamed" (' + r('Genesis', 2, 25) + '). Darwin\'s footnote on that verse gives "at least one reason": "they didn’t know they were naked." But after they sinned it was not "man" who clothed them. It was God:')
Q(darwin('Genesis', 3, 21))
P('Jesus speaks of "the shame of your nakedness" (' + r('Revelation', 3, 18) + '), and He says what looking at a woman to lust after her is:')
Q(darwin('Matthew', 5, 28))
P('So to forbid pornography is not "original sin." It is obeying the Lord Jesus.')

H('VI', 'The Curse Is Still On The Ground')
P('The episode says the curses of Genesis 3 no longer apply:')
Q(bc('I believe that God did intend for us to free ourselves from these individual curses', 'Malcolm Collins'))
P('and Simone Collins adds, ' + bq('You can transition. I mean, you can go on hormone blockers and just not become female.') + ' Malcolm Collins asks, ' + bq('Does a man rule over women anymore? No, not really.') + ' '
  'But God made them "male and female" (' + r('Genesis', 1, 27) + '), and He calls it an abomination for a man or woman to dress as the other:')
Q(darwin('Deuteronomy', 22, 5))
P('And God\'s word to the woman, "he will rule over you" (' + r('Genesis', 3, 16) + '), is repeated in the New Testament, which gives the garden as its reason:')
Q(rendering('', '1 Timothy', 2, 11, ref='1 Timothy 2:11-14'))
P('It is no sin to ease pain in childbirth or to farm with a tractor. But no medicine has lifted the curse. Every man still eats "until you return to the ground" (' + r('Genesis', 3, 19) + '), and "all the creation groans together" until the day God sets it free:')
Q(darwin('Romans', 8, 20, 22))
Q(rendering('', 'Revelation', 22, 3))
P('It is God who takes away the curse, not man.')
P('The episode also says, ' + bq('we learn that, that you need to guard against this sort of social pressure that can come from your wives and from women in society') + '. It is true that "the woman, being deceived, came to be in transgression," and that God rebuked Adam for listening to his wife. But Adam, Darwin notes, "was NOT deceived" (footnote on ' + r('Romans', 5, 14) + '). He sinned with open eyes, and God held him, not the serpent and not Eve, as the "one man" through whom sin entered the world.')

H('VII', 'Satan Is Not A Facet Of God')
P('The episode says,')
Q(bc('Satan cannot challenge God\'s will.', 'Malcolm Collins'))
Q(bc('It is a facet of God. And so. The, the snake tempting Adam and Eve was not some entity in absence of God. It was God tempting Adam and Eve because he knew what needed to happen.', 'Malcolm Collins', words='It is a facet of God'))
P('and that God ' + bq('punishes this element of himself', 'for that reason he punishes this element of himself') + ', which it calls ' + bq('his evil side', 'That is his evil side') + '. '
  'It is true that Satan cannot resist the will of God. As Darwin writes, "Satan indeed \'deceives the whole world\' (Revelation 12:9), but who causes him to do so? Yehvah" (' + A('deception', 'Deception') + '). In 1 Kings 22 a lying spirit "came forward and stood before the Lord" and was sent. '
  'But that spirit stood before God. It was not God. The serpent of Genesis 3 is the devil (Darwin\'s footnote on Genesis 3:1, citing ' + r('Revelation', 12, 9) + ' and ' + r('Revelation', 20, 2) + '), a liar and murderer who is God\'s creature, not a part of Him:')
Q(darwin('John', 8, 44))
Q(rendering('', '1 John', 3, 8))
P('God has no "evil side":')
Q(darwin('Deuteronomy', 32, 4))
Q(rendering('', '1 John', 1, 5))
Q(rendering('', 'James', 1, 13))
P('And God does not punish Himself. He punishes the devil:')
Q(rendering('', 'Revelation', 20, 10))

H('VIII', 'Adam Was Never An Animal')
P('The episode reads Genesis 2 and 3 as a memory of ' + bq('this transition of man from being like an animal to being like a human as we think of him today') + ', and it places Eden at a settlement ' + bq('settled around 10, 000 years ago') + '. It calls the garden ' + bq('a place before he was sentient', 'i. e. a place before he was sentient') + '. '
  'But God formed Adam a man, in His image, from the first day of his life:')
Q(darwin('Genesis', 2, 7))
Q(rendering('', 'Mark', 10, 6))
P('Adam named every beast the day he was made (' + r('Genesis', 2, 19, 'Genesis 2:19-20') + '). He was not "before he was sentient." And Genesis does not leave room for ten thousand years (see ' + BC('genesis-numbers', 'The Flood Was Real') + ', ' + BC('pre-adamites', 'One Blood') + ', and ' + A('kenham', 'Ken Ham is Full of Hog') + ').')

H('IX', 'Conclusion')
P('The Collinses say the story of Adam and Eve "does not say what you remember." But it says just what its words say, and what the rest of Scripture says it means: God gave one command, Adam broke it, and death and the curse came on all his children. '
  'And in the same chapter God promised the Seed of the woman who would crush the serpent\'s head:')
Q(darwin('Genesis', 3, 15))
Q(darwin('Romans', 5, 18, 19))
P('Man will not become God. God is already a Man: "Yehvah is a man of war" (Exodus 15:3). The Son was a Man before He came (1 Corinthians 15:47), and He "became flesh" (John 1:14) as the Seed of the woman, born of a virgin, so that "through the obedience of the one the many will be made righteous." See <a href="../../atc/lordisaman/#ii-two-men">The Lord Is A Man of War</a>, sections II and <a href="../../atc/lordisaman/#viii-the-word-became-flesh-john-1-14">VIII</a>, and ' + A('whatmustido', 'What Must I Do To Be Saved?') + '.')

finish('adam-eve', 'What The Garden Says: Based Camp on Adam and Eve', 'What The Garden Says',
       'Based Camp Says Genesis 3 Is Not About Sin')
