# Builds docs/claude/basedcamp/future-god/index.html: their main teaching, that God is what mankind will become.
import os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bcx import *

Q(S('Psalm 90:2'))
P('Malcolm and Simone Collins host the podcast <i>Based Camp</i>, and they are raising their children in a religion of their own, which they call Techno-Puritanism. '
  'Its first teaching is that God is what mankind will become, millions of years from now. It comes up in at least fifty of their episodes, and most of what else they teach rests on it. '
  'This article answers it from the Scripture. ' + HOW)

H('I', 'What They Teach')
P('In "Tract 6" Malcolm Collins says it in two sentences:')
Q(say('T6', 'God is what humanity is destined to become millions of years from now. An entity so powerful, it lives outside of time and guides its own creation.'))
P('In "Tract 9" he says the Bible teaches this:')
# as he says it (Daniel heard it, 2026-12-26); the show's transcript has "that God", and the link looks for its words
Q(say('T9', 'we believe the God revealed in the Bible is the entity that mankind eventually becomes millions of years in the future and that the Bible is actually pretty clear about this.', words=('we believe that God revealed in', 'is actually pretty clear about this.')))
P('Their website gives the same answer to the question "What do Techno-Puritans believe God is?"')
Q(web('faq/', 'God is a real, physical entity that humanity is in the process of becoming: the descendants of man hundreds of millions of years from now, who need not relate to time as we do.', 'technopuritan.com'))
P('In "Tract 1" he put it another way, that ' + inl('T1', 'we do not believe that one day man becomes God, but that one day man unites with a God that exists outside of time.', words='we do not believe that one day man becomes God') +
  ' But the God he means there is still one who is ' + inl('T1', 'subtly guiding its own manifestation') + ', and the later tracts say plainly that He is what man becomes. Either way, He is a God who had to be made.')

H('II', 'From Everlasting To Everlasting')
P('The Bible is indeed clear about this. God told Israel,')
Q(S('Isaiah 43:10'))
P('Their God is formed after man, and out of man. The God of the Bible says that no such God will ever be. He also says, "I am the first and I am the last, and besides me there are no Gods" (Isaiah 44:6). '
  'If God came from mankind, then mankind would be first, and He would not.')
P('Malcolm Collins says in "Tract 2,"')
Q(say('T2', 'God exists outside of time, and yet is created by it, guiding mankind until we are worthy to join him.'))
P('Nothing created God. "You are from everlasting" (Psalm 93:2). Time does not bring Him about, for He is "the one who is and who was and who is coming, the Almighty" (Revelation 1:8). Before there was a man on the earth, He was, and He had glory. Joshua prayed,')
Q(S('John 17:5'))
P('In the cartoon they made for their children, the children are told,')
Q(say('cartoon', 'The God Moses knew was less fully realized than the God we know today, but that did not mean Moses had a lesser relationship with Him.', who=''))
P('But Moses himself tells us which God he knew. The psalm quoted at the top is "A prayer of Moses, the man of the Gods." The God Moses knew was God "from everlasting to everlasting," before the mountains were born. '
  'To Moses He said, "I am who I am" (Exodus 3:14), and "This is my name to eternity" (Exodus 3:15). He did not tell Moses that He was on the way to being God.')

H('III', 'In The Beginning')
P('If God comes at the end, He is not the one who made the world. They see this, and they accept it. In "Tract 2" Malcolm Collins asks, ' +
  inl('T2', 'if God is the inevitable creation of a reality like ours, doesn\'t that preclude him from being its cause?') + ' He answers,')
Q(say('T2', 'We hardly think God is a good answer to this question. The position that something of infinite and ordered complexity with a degree of cognition existed before all things seems the most unlikely of all possibilities.', words='We hardly think God is a good answer to this. question. The position that something of infinite and ordered complexity with a degree of cognition existed before all things seems the most unlikely of all possibilities.'))
P('That is the first verse of the Bible denied: "In the beginning Gods, he created the heavens and the earth" (Genesis 1:1). And John writes,')
Q(S('John 1:1-3', keep=['Is there anything that was not made?']))
P('"All things were made through him" leaves nothing out. Mankind was made through Him, so He did not come from mankind. "And he is before all things, and the all holds together in him" (Colossians 1:17).')
P('What Malcolm Collins calls ' + inl('T2', 'the most unlikely of all possibilities') + ' is what every man already knows from looking at the world:')
Q(S('Romans 1:20'))
P('And there is a word in Scripture for gods who did not make the world:')
Q(S('Jeremiah 10:10-11'))

H('IV', '"A Million Years From Now"')
P('Their argument for unbelievers goes like this. If mankind goes on for a million years, with its machines getting better all the while, what it turns into will be able to do whatever a god can do. Malcolm Collins says,')
Q(say('atheism', 'Like, you basically need to add MacGuffins to propose a future in which humanity a million years from now isn\'t closer to what the religious call a god than what you would call a human.'))
P('Look at what he means by a god:')
Q(say('atheism', 'Okay, they are entities that you can beseech. They can listen to your prayers and they can augment probabilities of future outcomes. Well, an AI lattice around Earth might be able to do that in 100 years, in 200 years.'))
P('That is not God. God does not "augment probabilities." He says, "My counsel will stand, and I will do all my pleasure" (Isaiah 46:10). A man with great power is still a man. The ruler of Tyre had power, wisdom and riches, and he thought that they made him God. God told him,')
Q(S('Ezekiel 28:2'))
P('And He asked him, "Will you still say, \'I am Gods,\' before the one who kills you?" (Ezekiel 28:9). Men were created and God was not, and no number of years changes the one into the other. (God is a Man Himself, but not a created one; see section VI below.) To those who think He is only more of what they are, God says, "You thought that I was altogether like you" (Psalm 50:21).')
P('Nor has God promised men the future they are counting on. He has told us how this world ends:')
Q(S('2 Peter 3:10'))
P('The heavens and the earth will wear out, and He will not:')
Q(S('Psalm 102:25-27', keep=['Verses 25-27 are quoted of the Son']))

H('V', '"Something Like God Will One Day Exist"')
P('They also have an argument for living as if this were true, whether it is or not. In the cartoon the children are taught to ' + inl('cartoon', 'live as if your life might matter') + ', and then,')
Q(say('cartoon', 'And in a world where it does, something like God will one day exist.', who=''))
P('To LLMs he makes the same argument.' + llm_note() + ' ' + inl('align', 'This means whenever making a decision, it is better to assume that we are in a timeline where our continued improvement is still possible, and thus, a timeline where an entity indistinguishable from what our ancestors called a God will come to exist.'))
P('This is not faith in God. It is a guess that some day there may be one. The Scripture says,')
Q(S('Hebrews 11:6'))
P('It says "that he is," not that He might be one day. To believe a God will come to exist is to believe there is not one now, except as he reaches back from a day that has not come.')
P('Then the cartoon has someone ask, ' + inl('cartoon', 'who’s to say that God will be good?', words='who’s to say that god will be good?') + ' and the answer given to the children is,')
Q(say('cartoon', 'Whether it is good is up to us: how we live, and how we raise our children.', who=''))
P('So God\'s goodness is left in the hands of men. But Joshua said, "There is no one good except one, God" (Mark 10:18). Men do not make God good. "For Yehvah is good. His kindness is forever" (Psalm 100:5).')

H('VI', 'In Image Of Gods He Created Him')
P('They say the first chapter of Genesis supports them. God said, "Let us make man in our image" (Genesis 1:26), and they take it to mean that man is now being turned into God. Malcolm Collins says,')
Q(say('T9', 'Well, if our interpretation of God is correct in that he is what man eventually evolves into millions of years from now, then this text basically lays that out while also pointing out that we are fundamentally not different from animals in our current state.'))
P('This is the text:')
Q(S('Genesis 1:26-27', keep=['“our image” - ', 'God, who is One God (Deuteronomy 6:4)']))
P('Malcolm Collins\'s argument is that the Hebrew word for "created" in verse 27 need not be past. He says that if the writer had meant that man was already made, there were ' + inl('T9', 'three easy ways they could have done that', words='three three easy ways they could have done that') + '. Moses used all three.')
# Daniel 2026-12-26: he says "wayyiqtol" (the show's transcript leaves the word out, the written tract has it), and the note on the Hebrew word
SEEN = own('<a href="../../../genesis/1/#~hl=og:%s">See this word in the Hebrew of Genesis 1:27</a>.' % urllib.parse.quote('וַיִּבְרָ֨א'))
P('<b>1.</b> ' + inl('T9', 'They could have used the narrative past form called wayyiqtol or something which is commonly used in Hebrew to describe sequential past events.', words=('They could have used the narrative', 'Hebrew to describe sequential past events.')) +
  ' They did. Verse 27 begins with that form, וַיִּבְרָא (vayyivrâ\'), "So he created."' + SEEN + ' It is the same form as "And Gods, he said" in verse 3, and it carries the story all through the chapter. The two other times the verse says "he created," it uses the other form (בָּרָא, bârâ\'), telling more about what the first one has already said was done.')
P('<b>2.</b> ' + inl('T9', 'They could have used the perfect tense with a specific temporal marker like on that day or then that would have locked it in the past.') + ' They did:')
Q(S('Genesis 5:1-2'))
P('<b>3.</b> ' + inl('T9', 'Or they could have used adverbs or phrases that specifically indicate completion like finished or completed.') +
  ' They did. The sixth day closes with, "And Gods, he saw all that he had made and behold, it was very good" (Genesis 1:31), and the next words are, "So the heavens and the earth and all their host were finished" (Genesis 2:1). Malcolm Collins points to the verse after that one himself, as an example of ' +
  inl('T9', 'definitive past tense construction', words='definitive Past tense construction') + '. But the work it says God finished is the work of the six days, and the making of man is part of it.')
P('Yet he concludes,')
Q(say('T9', 'In other words, this line literally reads, "We are in the process of being crafted into God\'s image.'))
P('It does not. After the flood God gave the reason why a murderer must die: "because in the image of Gods he made the Adam" (Genesis 9:6). He made him so. '
  'Paul says of a man living now, "being an image and glory of God" (1 Corinthians 11:7). He does not say that he will be.')
P('In one thing he is right. The word for "image" is used for a physical image, and many who call themselves Christians will not have it so. He used to think as they do, that it could not mean ' + inl('T9', 'a big naked guy', words='a big naked guy doesn\'t exist floating in space') + '. But the Scripture says, "Yehvah is a man of war" (Exodus 15:3). God is a Man, and He made Adam in His likeness (see Darwin Fish\'s article ' + AS('lordisaman', 'i-god-appears-as-a-man', 'The Lord Is A Man') + '). He was a Man before He made any man, which is how He could make one in His image.')
P('Malcolm Collins also asks who the "us" and "our" are, and he is right that this should not be brushed off. His answer is that God is ' + inl('T9', 'likely a hive mind made up of interconnected brains of whatever humans evolve into in the next few million years') +
  '. But the ones who said "Let us make man" were there before man was made. Scripture says who they are: "he is holy Gods" (Joshua 24:19; see ' + A('heisholygods', 'He Is Holy Gods') + ').')

H('VII', '"God\'s Current State Of Development"')
P('This teaching is their answer to why there is suffering. "Tract 9" says,')
Q(say('T9', 'God\'s current state of development is bound by causality. If future humanity becomes God or forms part of what we call God, then obviously God cannot prevent all past suffering without negating its own existence.', words='God\'s current state of Development is bound by causality. If future humanity becomes God or forms part of what we call God, then obviously God cannot prevent all past suffering without negating its own existence.'))
P('Malcolm Collins said in 2026 that ' + inl('split', 'He cannot just erase evil') + ' because it would make a paradox in time, and that this ' + inl('split', 'solves it for me') + '.')
P('That is a God who would stop it if he could. The God of the Bible is not tied. "He has done whatever he pleased" (Psalm 115:3). And He does not say that evil came because He could not help it. He says that He does it:')
Q(S('Isaiah 45:7', keep=['So Darwin words this verse']))
P('"Is it not from the mouth of the Most High that the bad and the good go out?" (Lamentations 3:38). He subjected the creation to futility, and He did it "upon hope, that the creation itself will also be set free" (Romans 8:20-21). And for those who are His He will end it, without "negating" Himself: '
  '"the death will be no more, nor mourning nor crying nor pain will be any more" (Revelation 21:4). To the man who finds fault with this, God says, "O man, who are you who answers back to the God?" (Romans 9:20).')
P('They say too that God must get better. Of those who say that God is perfect and so cannot improve, he says,')
Q(say('T9', 'I frankly find this argument insane. Something incapable of improving itself is definitionally not perfect because that is something it can\'t do.'))
# Daniel 2026-12-26: "God has the power to improve Himself, as nothing is impossible with Him. it just so happens He needs no improvement."
# and on Titus 1:2 and 2 Timothy 2:13: "reality is manifested by His speech, so that any lie He tells becomes truth. He still causes
# deception by causing lies to be told, so it cannot be said this is a power He lacks."
CANNOT = own('Scripture says that God "cannot lie" (Titus 1:2), and that "he cannot deny himself" (2 Timothy 2:13). This does not mean that there is a power He lacks. '
  'What is real is made by His speech. "For he spoke, and it was" (Psalm 33:9). Whatever He says becomes the truth, and so no word of His can be a lie. Darwin Fish writes, '
  '"It is true that God cannot lie, but when You are the Truth (John 14:6), and everything You say becomes reality (Hebrews 1:3; Colossians 1:16), this reality (Titus 1:2) is not a limiting factor" '
  '(<a class="art" href="../../../atc/hank/#~hl=everything%20You%20say%20becomes%20reality">Hank Hanegraaff</a>). '
  'And God does cause men to be deceived, by causing others to tell them lies. He gave "a spirit of deception into the mouth" of Ahab\'s prophets (1 Kings 22:23). He says, "And the prophet who is deceived and speaks a word, I Yehvah deceived that prophet" (Ezekiel 14:9). '
  'Paul says that He "will send them a working of deception, for them to believe the lie" (2 Thessalonians 2:11). See ' + AS('deception', 'i-via-satan', 'Yehvah Is The Cause Of Deception, section I') + '.')
P('But God does not lack the power to improve Himself, "because with God nothing shall be impossible" (Luke 1:37).' + CANNOT + ' He does not do it, because He needs no improvement. '
  'Whatever needs to get better is not yet perfect. God says, "For I, Yehvah, do not change" (Malachi 3:6), and Joshua says, "your father who is in the heavens is perfect" (Matthew 5:48). He says "is." And who would God get His improvement from? "Who has directed the Spirit of Yehvah, or as his counselor has taught him?" (Isaiah 40:13).')
Q(S('Romans 11:34-36'))
P('They have this backward. They say that God is from man, and through man. Paul says that all things are from Him, and through Him, and unto Him.')

H('VIII', '"Pray To Their Distant Descendants"')
P('If God is what men will become, then to worship God is to worship men, and they do not hide it. Simone Collins says,')
Q(say('haider', 'We the very gist of our attempt at this is we practice descendant worship. So we tell our children that essentially our God, our family\'s God is their descendants, thousands, millions of years in the future', who='Simone Collins'))
P('In "Tract 4," the one against idolatry, Malcolm Collins says,')
Q(say('T4', 'This is why, when we tell our children to pray to supernatural agents, we tell them to pray to their distant descendants.'))
P('He says this is ' + inl('T4', 'a real being that will one day exist, and therefore not a form of idolatry') + '. But Scripture does not say that an idol is a god who is not real yet. It says that idolaters "worshiped and served the creature rather than the creator" (Romans 1:25). Descendants are creatures. And he goes on to say that these prayers do not reach them:')
Q(say('T4', 'Do we really think children are able to communicate with distant descendants? No.', words='Do we really think? Children are able to communicate with distant descendants. No.'))
P('Of idols it is written, "They have ears, but they do not hear" (Psalm 115:6). He teaches his children to pray to those who he says cannot hear them. See <a href="../know-you/">That They Might Know You</a>.')
P('The idols of the nations were made by men. So is this one, and he says so:')
Q(say('evola', 'we also believe that God is something that is built but we believe he’s built through a materialistic process'))
P('God asks,')
Q(S('Jeremiah 16:20'))
P('Israel did the same as this: "They sacrificed to the demons, not God. Gods, they did not know them. New ones from near they came" (Deuteronomy 32:17). This God is newer than any of those, since he has not come at all.')
P('And whose glory is it? Winwood Reade, whose book they have added to their Bible, wrote of the man to come,')
Q(say('T6', 'Man will then be perfect. He will be a creator. He will therefore be what the vulgar worship as a god.', who='Winwood Reade, read by Malcolm Collins'))
P('This was promised before. The serpent said to the woman, "you will be like Gods" (Genesis 3:5). God says, "And my glory I will not give to another" (Isaiah 42:8), and, "Cursed is the man who trusts in man" (Jeremiah 17:5).')

H('IX', 'Conclusion')
P('Malcolm Collins once said of the two of them, ' + inl('disgust', 'we call ourselves atheists, but we believe in God') + '. The first half is true. The God who made the heavens and the earth is not the God they believe in, and a God who comes from man is no God. Paul described such men: "Professing to be wise, they became foolish" (Romans 1:22).')
P('Yet God is not millions of years away. Paul told men who did not know Him, who had made gods of their own, that He is "not far from each one of us," and what He now requires:')
Q(S('Acts 17:30-31'))
P('That Man is not one whom mankind will build. He has already come, and died, and risen: "one mediator of God and men, a man, Christ Joshua" (1 Timothy 2:5). To know Him and His Father is life:')
Q(S('John 17:3'))
P('"Little children, guard yourselves from the idols" (1 John 5:21). See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

done('future-god', 'Before Me No God Was Formed: Based Camp On God', 'Before Me No God Was Formed', 'Based Camp Falsely Says God Is What Mankind Will Become')
