# Builds docs/claude/basedcamp/our-sins/index.html: their teaching that Jesus did not bear our sins.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bcx import *
MC = 'Malcolm Collins, '

Q(S('Isaiah 53:5-6'))
P('Malcolm and Simone Collins, who host the podcast <i>Based Camp</i>, will say that Jesus died, and even that He was a sacrifice. But they say that our sins were not laid on Him, and that a God who would do such a thing is evil. '
  'What they are throwing out is the gospel itself, which Paul delivered "among first things," that "Christ died on behalf of our sins according to the writings" (1 Corinthians 15:3). The Scripture calls Him Joshua, the same name. ' + HOW +
  ' One of the episodes is for paying subscribers, so those quotations come from the transcript on their website and have no button.')

H('I', 'What They Teach')
P('They call it "sin transference," and Malcolm Collins says of it,')
Q(say('infants', 'While he may have died for our sins, we do not believe in sin transference. Our sins do not get transferred to him.'))
P('Simone Collins had just said it more plainly:')
Q(say('infants', 'And we don’t think that Jesus died for our sins, or at least I don’t.', who='Simone Collins', words='And we don’t think that Jesus died for our sins. Or at least I don’t.'))
P('In "Tract 8" he says what he thinks of a God who would lay our sins on Jesus:')
Q(say('T8', 'I\'m like, that sounds like a malevolent entity to me.', words='I\'m like, , , that sounds like a malevolent entity to me.'))
P('What do they have instead? Each man must take away his own sin:')
Q(say('T8', 'No individual can sacrifice another to relieve themselves of their own sin. Only in your own martyrdom, in your own sacrifice, can your sin be forgiven.', words='No individual can sacrifice another to relieve themselves of their own sin. Only in your own martyrdom in your own sacrifice. Can your sin be forgiven?'))
P('"For the word of the cross is foolishness to those who are perishing, but to us who are being saved it is power of God" (1 Corinthians 1:18).')

H('II', '"It\'s Never Sent To God"')
P('Their main argument is from the scapegoat of Leviticus 16. The Hebrew word there is <i>azazel</i>, which they take for the name of a demon:')
Q(say('T8', 'the only place we find it happening is when the sin transference is being sent to Azazel. It\'s never sent to God. There is no sin transference ritual for God.',
      words=('the only place', 'transference ritual for God.')))
P('It is all through Leviticus, and it is always for God. The first offering in the book, a burnt offering to Yehvah, begins this way:')
Q(S('Leviticus 1:4', keep=['This indicates placing the sins']))
P('"Tract 9" adds that ' + inl('T9', 'lambs are never used for sin transference in the Bible') + ', and so John could not have meant it when he called Joshua the lamb of God. But God told them what to do with a lamb:')
Q(S('Leviticus 4:32-33'))
P('"And the priest shall atone for him for his sin which he sinned. And it will be forgiven him" (Leviticus 4:35). A lamb, a sinner\'s hand on its head, its blood on the altar of Yehvah, and the sinner forgiven.')
P('As for the scapegoat, it was never an offering to a demon. The two goats were one sin offering, "two bucks of the goats for a sin offering" (Leviticus 16:5), and Aaron stood them both "before Yehvah" (Leviticus 16:7). It was Yehvah who commanded it, "to atone for the sons of Israel from all their sins once a year" (Leviticus 16:34). '
  'And in the very next chapter He forbids them to give anything to such demons: "And they shall not again sacrifice their sacrifices to the goats which they played the harlot after them" (Leviticus 17:7). The one goat died, and the other carried the sins away, where no one would see them again:')
Q(S('Leviticus 16:21-22', keep=['מִּדְבָּר (midbârâh)']))
P('"As far as the east is from the west, so far has he removed our transgressions from us" (Psalm 103:12).')

H('III', '"The God Of Blood Magic And Animal Sacrifice"')
P('They go further. The sacrifices themselves, they say, were for a false god who got into the Bible:')
Q(say('T8', 'And yes, I am very confident in my stance that the God of blood magic and animal sacrifice and gold and gemstones and all of that.', words=('And yes, I am very confident', 'and gold and gemstones')))
P('He goes on that this god ' + inl('T8', 'is not the real God or a benevolent entity') + '. This is blasphemy. Leviticus opens with, "Yehvah spoke to him from the tent of meeting saying" (Leviticus 1:1), and it is Yehvah who says of the blood, "I have given it to you upon the altar to atone upon your souls" (Leviticus 17:11). '
  'Nor did Moses bring it in. "Yehvah looked to Abel and his offering" (Genesis 4:4), and He smelled the soothing aroma of Noach\'s (Genesis 8:21).')
P('For proof they say that the ritual ' + inl('T8', 'Does not work', words=('This ritual. Does not work',)) + ', because the men who refused to go into Canaan were not cleared by it, and died in the wilderness. But God never gave an offering for what those men did. He says so in the next chapter. For the one who sins unintentionally there is a sin offering, "and it shall be forgiven to him" (Numbers 15:28).')
Q(S('Numbers 15:30-31'))
P('It is true that the blood of animals could not finish the matter. The Scripture says why, and it is not that the sacrifices belonged to Baal:')
Q(S('Hebrews 10:1', keep=['εἰκόνα (eikona)']))
P('"For it is impossible for blood of bulls and goats to take away sins" (Hebrews 10:4). They were a shadow, and a shadow has the shape of the thing that casts it. That was a man\'s hand on the head of a lamb.')

H('IV', 'Yehvah Has Laid On Him The Iniquity Of Us All')
P('They tell people that no one believed this for a thousand years:')
Q(say('T10', 'this idea was added to Christianity by Anselm of Canterbury.'))
# Daniel 2026-12-30 (on resist-the-devil): where one of them reads a verse, it stands in his words, with a footnote naming the translation
NIV53 = own('The tract quotes Isaiah 53:5-6 as the New International Version has it.')
P('Isaiah wrote it long before Christ was born. "Tract 9" reads the passage aloud, down to ' + inl('T9', 'the Lord has laid on him the iniquity of us all') + ' (Isaiah 53:6),' + NIV53 + ' and then says,')
Q(say('T9', 'The only lane here that could credibly argue for sin transference is quote the punishment that brought us peace." End quote. Which seems like a remarkably indirect way to reference such a specific and well-known concept as sin transference.', who=''))
P('He had just read the line. What would a direct way be, if "Yehvah has laid on him the iniquity of us all" is not one? And he stops reading at verse 6. This is how Isaiah goes on:')
Q(S('Isaiah 53:10-12', keep=['אָשָׁם', 'Jesus applied this']))
P('"He bore the sin of many." The Hebrew word for "bore" here is the same one as in Leviticus 16:22, "the buck shall <i>carry</i> upon it all their iniquities" (italics added). Isaiah says of Christ exactly what Moses says of the goat. And if anyone asks whether Isaiah means Christ, a eunuch asked that question once, and Philip, "beginning from this writing, preached good news to him, the Joshua" (Acts 8:35).')
P('The apostles say it again. Peter says that He "himself bore up our sins in his body upon the tree" (1 Peter 2:24). Hebrews says that He was "offered once to bear sins of many" (Hebrews 9:28). And Paul,')
Q(S('2 Corinthians 5:21'))
P('Of that verse "Tract 9" says that ' + inl('T9', 'This could simply mean that the message was needed so that we might become righteous before God') + '. There is no message in the verse. There is One who did not know sin, whom God made sin for us. Darwin writes about this in ' + AS('justification', 'i-false-justification', 'False Justification') + '.')

H('V', 'The Lamb Of God Who Removes The Sin Of The World')
P('To get around John the Baptist, "Tract 9" goes to the Greek. It says that the word for "take away" in John 1:29 ' + inl('T9', 'is a form of anaphero', words='which is a form of anaphero') + ', to carry up, and so,')
Q(say('T9', 'it could also be saying that he is not taking away our sin but being sacrificed on the altar of our sin.', who=''))
P('That is the opposite of what John said, and "Tract 9" is mistaken about the Greek. The word in John 1:29 is not a form of <i>anapherô</i>. It is from <i>airô</i>, and it is what Joshua said at the tomb of Lazarus, "Remove the stone" (John 11:39). When they had done it, the stone was not there anymore. John says it once more in his letter: "that one was manifested so that he might remove our sins" (1 John 3:5).')
P('<i>Anapherô</i> is in 1 Peter 2:24 and Hebrews 9:28, and it does mean to bear up. What He bore up, on the tree, in His body, was "our sins." To say that He only carried ' + inl('T9', 'the weight of our sinful condition', words='carrying the weight of our sinful condition') + ' is to put other words where God put those.')

H('VI', '"Covenant Language, Not Transference Language"')
P('What was His death for, then? They say that it sealed a covenant, as men in those days killed an animal when they made one. They are right that the blood of Christ is the blood of a covenant, "Hence not even the first was dedicated without blood" (Hebrews 9:18). But they set that against dying for sins, and they claim that He never said otherwise:')
Q(say('T9', 'Also, it\'s super weird Christ himself doesn\'t talk about sin transference when talking about his death', who=''))
P('To show it, "Tract 9" reads what He said over the cup from Mark, from Luke, and from Paul\'s letter, and after Mark\'s it says, ' + inl('T9', 'Covenant language, not transference language') + '. It does not read Matthew\'s. This is Matthew\'s:')
Q(S('Matthew 26:27-28'))
P('The covenant and the forgiveness of sins are not two explanations. The forgiveness of sins is what this covenant is. God had said so when He promised it by Jeremiah: "For I will forgive their iniquity, and their sin I will remember no more" (Jeremiah 31:34). His death took place "for redemption of the transgressions under the first covenant" (Hebrews 9:15).')
P('He also said that He came "to give his soul a ransom for many" (Mark 10:45). And after He rose He opened their mind to understand what had been written:')
Q(S('Luke 24:46-47'))

H('VII', '"Why Not Just Choose To Forgive Man?"')
P('Malcolm Collins has asked this since his first tract, and in "Tract 6" he puts it this way:')
Q(say('T6', 'I could not understand why God would need to sacrifice himself in the form of a man to forgive man for his sins. Why not just choose to forgive man?'))
P('Because God is righteous. He is "forgiving iniquity and transgression and sin, and by no means acquitting" (Exodus 34:7). He says Himself, "He who justifies the wicked and he who condemns the righteous, both of them alike are an abomination to Yehvah" (Proverbs 17:15). A judge who lets murderers walk out because he feels kindly that day is not good. '
  'God would not call sin nothing, and He would not leave us in it. So He paid for it Himself:')
Q(S('Romans 3:24-26'))
P('Next they ask what it could have cost Him. ' + inl('T6', 'Why would the sacrifice mean anything if immediately afterwards, he knew he was going to be brought back to life') + '? He knew that He would rise, and with that before Him He said, "My soul is very sad unto death" (Matthew 26:38). His sweat "became like drops of blood going down upon the ground" (Luke 22:44). On the cross He cried, "My God, my God, why did you forsake me?" (Matthew 27:46). '
  'His rising does not make His death less. It shows that God accepted it. He was "delivered up for our trespasses, and raised up for our justification" (Romans 4:25).')
P('In a newer episode another question is put:')
Q(web(T94[0], 'if the price of sin is the lake of fire, you know, eternal torment, then Jesus didn’t pay that. If the price of sin is death, well, humans still die after Jesus.', T94[1]))
P('It is for God to say what the price is, and He has said it: "with precious blood, as of a lamb without blemish and without spot, of Christ" (1 Peter 1:19). This is not the blood of one more man. It is God\'s "own blood" (Acts 20:28). He made His soul a guilt offering, and He said, "It is finished!" (John 19:30). '
  'Those who believe do still die, but not as payment, and not forever. "He who believes in me, even though he dies, he shall live" (John 11:25), and over them "the second death has no authority" (Revelation 20:6).')

H('VIII', '"I Don\'t Consent To That"')
P('They think that taking this gift would be wicked. God, they suppose, may have left it in the Bible as a test, to see who would be bad enough to accept:')
# Daniel 2026-12-27: 'i think he says "Like somebody" (he pauses between some and body)'; "give it a footnote"
SOMEBODY = own('The show\'s transcript has "some somebody." In the recording he says the word once, with a short pause between "some" and "body."')
Q(say('T9', 'Like somebody' + SOMEBODY + ' tells me they\'re the sinless person who died and was tortured for you and so you can just give all your sins to that person. And I\'d be like, I don\'t consent to that. Like that seems unjust. It seems like it would make me a bad person.', who='',
      words=('Like some somebody tells me', 'would make me a bad person')))
# Daniel 2026-12-27, on "That is not what happened": 'it is technically what happened, but still under romans 11:36'
P('An innocent man was seized and punished for what others did. That is what happened. One of the men crucified beside Him said, "But this one did nothing wrong" (Luke 23:41), and Isaiah says, "For the transgression of my people the stroke was upon him" (Isaiah 53:8). The men who did it did evil. They took Him "by lawless hands" (Acts 2:23).')
P('But God was the cause of it, as He is of everything: "Because, from him and through him and unto him are all things" (Romans 11:36). Joshua was "delivered by the determined counsel and foreknowledge of God" (Acts 2:23), and those who gathered against Him did "whatever your hand and your counsel determined to be" (Acts 4:28). (See ' + AS('calvinarmin', 'i-total-depravity-or-free-will-calvinists-contend', 'Calvinism &amp; Arminianism, section I') + '.) Does that make God unjust, as Malcolm Collins supposes? "There is not unrighteousness with the God, is there? May it not be!" (Romans 9:14).')
P('And Joshua was willing. In "Tract 8" Malcolm Collins did say that He was not, but in "Tract 9" he took it back, and there he was right: ' + inl('T9', 'I think this makes it clear it was a voluntary sacrifice') + '. "No one takes it from me, but I lay it down of myself" (John 10:18).')
P('Nor is He some third man who has nothing to do with it. A mere man could not do this for another:')
Q(S('Psalm 49:7-8'))
P('"But Gods will redeem my soul from the hand of sheol" (Psalm 49:15). The One we sinned against is the One who paid. "God was in Christ reconciling a world to himself, not accounting their trespasses to them" (2 Corinthians 5:19). The Collinses teach that Jesus is only a man, and so they cannot see it (see <a href="../only-a-man/">The Son Of The Living God</a>).')
P('Peter did not consent either, twice. When Joshua said that He must suffer and be killed, Peter told Him, "This shall by no means be to you," and He answered, "Get behind me, Satan!" (Matthew 16:22-23). When He stooped to wash Peter\'s feet, Peter refused again:')
Q(S('John 13:8'))
P('It sounds noble to refuse. It is pride. It supposes that we are the good ones in the story, who might be made bad by accepting. But "the God demonstrates his own love for us, that while we were yet sinners, Christ died for us" (Romans 5:8).')

H('IX', '"Only In Your Own Martyrdom"')
P('In place of the blood of Christ they put our own lives, spent for our children\'s sake, one generation after another:')
Q(say('T0', 'Only through generational martyrdom can God\'s son, representing all of us, but also God, because we will eventually become God, remove mankind\'s flaws that prevent us from joining with God.'))
P('It is good to give up one\'s life for others. He left us "a pattern" (1 Peter 2:21), and "we ought to lay down the souls on behalf of the brethren" (1 John 3:16). But no one\'s sin was ever taken away by it. "If I deliver my body so that I will be burned, but do not have love, I am profited nothing" (1 Corinthians 13:3). We cannot pay with our lives, for our lives are what is unclean: "all our righteousnesses are like a rag of periods" (Isaiah 64:6). '
  'And if we could, then He died for no reason. "For if righteousness is through law, then Christ died for nothing" (Galatians 2:21). See <a href="../by-grace/">By Grace You Have Been Saved</a>.')
P('They have the generations of men offering themselves, century after century, and never finishing. That is the priests of the old covenant all over again:')
Q(S('Hebrews 10:11-14'))

H('X', 'Instead Of His Son')
P('They say that God already told us, on the mountain with Abraham and Isaac, that He would never do this:')
Q(say('T0', 'But God told us that he was not the type of entity to demand a father sacrifice his son to appease him in the story of Abraham.'))
P('Look at what is in that story. Isaac asks where the lamb is, and Abraham says,')
Q(S('Genesis 22:8', keep=['יִרְאֶה (yir']))
P('Then "Abraham went and took the ram and offered him up for a burnt offering <i>instead of his son</i>" (Genesis 22:13, italics added). One dies in the place of another, and it is God who provides him. That is the very thing they say the story denies. Abraham\'s son was spared, and God\'s was not: "Indeed, he who did not spare his own son, but for us all delivered him up, how will he not freely give us with him all things?" (Romans 8:32).')

H('XI', '"The Type Of Entity That Needs To Forgive Humans"')
P('Under all of this is something else. They do not think that God needs to forgive them. Malcolm Collins says in "Tract 5,"')
Q(say('T5', 'And I\'m like, I don\'t believe that God is the type of entity that needs to forgive humans. Like, he\'s so far beyond petty concepts like forgiveness.'))
P('And Simone Collins,')
Q(say('trolling', 'who has the gumption to believe that God is personally offended by you messing up God who made you?', who='Simone Collins'))
P('David did, and God wrote it down for us: "Against you, you only, I have sinned, and done the bad in your eyes" (Psalm 51:4). Joshua taught His disciples to ask, "And forgive us our debts" (Matthew 6:12), and He said that the man who went home justified was the one who would not even lift his eyes to heaven, but prayed, "God, be merciful to me, the sinner!" (Luke 18:13).')
P('They think it ' + inl('T9', 'ridiculous', words=('being able to pray to Jesus right before you die', 'I always thought was ridiculous')) + ' that a man could pray to Jesus right before he dies and be forgiven. There was one who did. He was a criminal with only hours left to live. He feared God, he confessed that he was getting what he deserved, and he rebuked the other condemned man (Luke 23:40-41). Then he said, "Remember me, Lord, when you come in your kingdom," and He said to him, "Truly I say to you, today with me you shall be in the paradise" (Luke 23:42-43).')
Q(S('1 John 1:8-10'))

H('XII', 'Conclusion')
P('They call the blood of Christ a loophole, a tortured guy to put it on, a thing no good person would accept. God has a word for this too:')
Q(S('Hebrews 10:29'))
P('"And almost all things are cleansed with blood according to the law, and without shedding of blood there is no forgiveness" (Hebrews 9:22). No one\'s children will ever clear him of his sins, however well he raises them. But "the blood of Joshua Christ his son cleanses us from all sin" (1 John 1:7). See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

done('our-sins', 'Without Shedding Of Blood There Is No Forgiveness: Based Camp On The Cross', 'Without Shedding Of Blood There Is No Forgiveness', 'Based Camp Falsely Says Jesus Did Not Bear Our Sins')
