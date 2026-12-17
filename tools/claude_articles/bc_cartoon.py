# Builds docs/claude/basedcamp/cartoon/index.html, answering the Based Camp episode
# "AI Movie To Brainwash Our Kids About..." (2026-12-13): a feature-length cartoon of the Collinses' beliefs, made for their children.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('ai-movie-to-brainwash-our-kids-about')

Q(darwin('Deuteronomy', 6, 6, 7))

P('In December 2026 Malcolm and Simone Collins released an episode of <i>Based Camp</i> in which they aired "<a href="' + EPU + '">a feature length cartoon that we made for our kids about our family’s religious and beliefs on history</a>." '
  'Malcolm Collins introduces it as ' + bq('a fun summary of all of our beliefs so that we can get all the heresy maxing out of the way') + '. '
  'The cartoon tells children that Jesus is not God, that the virgin birth and hell were borrowed from the Greeks, that God does not exist yet, that angels are our descendants, that God sent Islam as a true religion, and that a nineteenth-century author was a true prophet. '
  'Each of these is contrary to the Scripture. All quotations below are from the episode\'s own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', '"If Jesus Was Literally God"')
P('The cartoon says,')
Q(bc('Many Christians today will tell you that Jesus was more than a man, and so show their true nature.'))
Q(bc('If Jesus was literally God, that seems like a pretty important thing to mention, yet it’s just not in most of the stories.'))
P('It says that the deity of Christ is found only in the Gospel of John, written last, after ' + bq('sixty or seventy years of retelling his story') + '. But Matthew, which the cartoon itself counts among the earlier books, says it in its first chapter:')
Q(darwin('Matthew', 1, 23))
P('Mark shows the scribes knew what Jesus was claiming when He forgave sins:')
Q(rendering('', 'Mark', 2, 5, ref='Mark 2:5-7'))
P('Paul, writing to the Romans years before the date the cartoon gives for Mark, calls Christ "God blessed unto the ages":')
Q(darwin('Romans', 9, 5))
P('And John says it plainly, as do the Lord\'s own words and Thomas\'s confession, which the Lord accepted:')
Q(darwin('John', 1, 1))
Q(darwin('John', 8, 58))
Q(darwin('John', 20, 28))
P('The cartoon calls this polytheism, ' + bq('Despite the copious warnings in the Bible against polytheism, they simply choose to define what they believe as not polytheism.') + ' But it is the Scripture itself that says "the Word was with the God, and God was the Word." There is one God (' + r('Deuteronomy', 6, 4) + '), and He is "Holy Gods" (' + r('Joshua', 24, 19) + '). See ' + A('heisholygods', 'He Is Holy Gods') + '.')
P('The cartoon also asks what it could mean for Jesus to be God\'s Son: ' + bq('Moreover, what would it even mean? That Jesus had God’s genes?') + ' The angel answered that question for Mary:')
Q(darwin('Luke', 1, 34, 35))
P('To deny the Son is to be without the Father:')
Q(rendering('', '1 John', 2, 22, ref='1 John 2:22-23'))

H('II', 'The Virgin Birth Is Not Zeus')
P('The cartoon says two teachings of the Bible came from the pagans:')
Q(bc('Other ideas came the same way: Hell, a fiery underworld where the dead are punished, like the Greeks’ Hades;'))
Q(bc('and God having a child with a human woman, as Zeus did again and again.'))
P('and that ' + bq('Neither is found in what the Old Testament says about God') + '. But the virgin birth is in the Old Testament, and Matthew says it was "spoken by the Lord through the prophet":')
Q(rendering('', 'Isaiah', 7, 14))
Q(darwin('Matthew', 1, 18))
Q(darwin('Matthew', 1, 22))
P('Mary was a virgin when she conceived and remained one until she gave birth (' + r('Matthew', 1, 25) + '). That is nothing like the lusts of Zeus. See ' + A('twovirginbirths', 'Two Virgin Births') + '.')

H('III', '"He Just Does Not Bring Them Back"')
P('The cartoon tells children what happens to the wicked:')
Q(bc('And those who were bad, He blots out of the book of life. That means He just does not bring them back.'))
P('For this it cites Daniel 12:2, "Many of them that sleep in the dust of the earth shall awake," which it applies only to ' + bq('the good people', 'He brings back the good people') + '. But here is the whole verse:')
Q(rendering('', 'Daniel', 12, 2))
P('The wicked are brought back too, "to reproaches and everlasting abhorrence." Jesus said the same:')
Q(darwin('John', 5, 28, 29))
Q(darwin('Matthew', 25, 46))
Q(rendering('', 'Revelation', 20, 15))
Q(rendering('', 'Revelation', 14, 11))
P('Hell is not a Greek idea. It is the word of the Lord Jesus, who spoke of it more than anyone. See ' + A('hell', 'Hell') + '.')

H('IV', '"Something Like God Will One Day Exist"')
P('The cartoon explains why God allows suffering: ' + bq('If He pulled them all out, the tower would fall, and He would never exist at all.') + ' And it says, ' + bq('And in a world where it does, something like God will one day exist.') + ' '
  'But God is not waiting to come into being at the end of history. He was before it began:')
Q(rendering('', 'Psalm', 90, 2))
Q(rendering('', 'Isaiah', 43, 10))
Q(rendering('', 'Revelation', 1, 8))
P('As Darwin writes, God is "not created (Psalm 90:2), not a man who progressed and \'achieved his exalted rank\' as Mormons teach" (' + A('lordisaman', 'The Lord Is A Man') + '). '
  'The cartoon even says that picturing God as one with white hair came from Zeus. But that is how God showed Himself to Daniel, ' + bq('Daniel 7:9') + ':')
Q(rendering('', 'Daniel', 7, 9))

H('V', 'The Scripture Is Not Stories For Cavemen')
P('The cartoon says,')
Q(bc('Some people think those old stories, the ones meant for people thousands of years ago, are everything God can ever tell us about Himself. Those people are Christians and Jews.'))
Q(bc('Technopuritans, on the other hand, believe God probably had more to tell us than a near caveman could understand, and that He expected us to peel back the messages in those old stories with what we have since learned about reality.'))
P('But Abraham, Moses, and Daniel were not cavemen, and the Scripture is not a children\'s simplification waiting for scientists to correct it. It is complete, and it is enough:')
Q(rendering('', '2 Timothy', 3, 16, ref='2 Timothy 3:16-17'))
Q(rendering('', 'Jude', 1, 3, ref='Jude 3'))
Q(darwin('Deuteronomy', 4, 2))
P('The cartoon also says Genesis gives the order ' + bq('first life in the sea, then dinosaurs, then birds, then the animals on land that you see today, and people last of all') + ', and that this is ' + bq('the order scientists later found in the rocks') + '. That is not what Genesis says. God made the sea creatures and the birds together on the fifth day, and every creeping thing and beast of the earth on the sixth:')
Q(darwin('Genesis', 1, 20, 21))
Q(darwin('Genesis', 1, 24))
P('See ' + BC('genesis-numbers', 'The Flood Was Real') + ' and ' + A('kenham', 'Ken Ham is Full of Hog') + '.')

H('VI', 'Angels Are Not Our Descendants')
P('The cartoon says,')
Q(bc('We picture the future police, what Technopuritans call angels, like this: busy people in a great big city.'))
P('and asks the children to imagine an angel telling Abraham ' + bq('that the angel was really his own distant descendant') + '. But the angels were made by God, not born of men, and they are not men:')
Q(rendering('', 'Psalm', 148, 2, ref='Psalm 148:2-5'))
Q(rendering('', 'Hebrews', 1, 14))
Q(darwin('Luke', 20, 35, 36))

H('VII', 'A Working Of Deception')
P('The cartoon says,')
Q(bc('To Ishmael’s descendants God sent a prophet, and the religion called Islam.'))
P('The cartoon means that God sent Islam as a true word, a blessing to Ishmael\'s line. But God told Abraham that His covenant was with Isaac, not Ishmael:')
Q(darwin('Genesis', 17, 19, 21))
P('Islam denies that Jesus is the Son of God, and so it is the very thing John calls "the antichrist, he who denies the father and the son" (see section I). It is "another gospel":')
Q(rendering('', 'Galatians', 1, 8, ref='Galatians 1:8-9'))
P('Yet it is not outside God\'s hand. God says, "the prophet, if he is enticed and speaks a word, I Yehvah have enticed that prophet" (' + r('Ezekiel', 14, 9) + '). He sent a spirit of deception to Ahab\'s prophets:')
Q(darwin('1 Kings', 22, 22, 23))
P('And of those who refuse the truth Paul wrote,')
Q(rendering('', '2 Thessalonians', 2, 11, ref='2 Thessalonians 2:11-12'))
P('So if God sent Islam, He sent it as He sent the lying spirit to Ahab, a deception for those "who did not believe the truth," not as His word. See ' + A('deception', 'Yehvah Is The Cause of Deception') + '.')

H('VIII', 'Winwood Reade Is Not A Prophet')
P('The cartoon presents Winwood Reade\'s book <i>The Martyrdom of Man</i> (1872) as prophecy, saying of his predictions, ' + bq('Every one of them came true.') + ' It applies the test of Deuteronomy 13 and asks, ' + bq('So did Winwood Reade deny God, or tell us to go after other gods?') + ' Here is the test:')
Q(darwin_text('Deuteronomy', 13, 1, '“If a prophet<sup', ' [4H5]', 'Deuteronomy 13:1-3'))
P('And here is what the cartoon itself quotes from Reade:')
Q(bc('Man then will be perfect; he will then be a creator;'))
Q(bc('he will therefore be what the vulgar worship as a god.'))
Q(bc('We teach that there is a God, but not a God of the anthropoid variety,'))
P('To promise that man will become a god is to go after other gods. And Yehvah, the God of the Bible, is the very God Reade rejects. He made man in His own image (' + r('Genesis', 1, 27) + '), and "Yehvah is a man of war" (' + r('Exodus', 15, 3) + '; see ' + A('lordisaman', 'The Lord Is A Man') + '). By the cartoon\'s own test, Reade is a false prophet.')

H('IX', 'Faith And Adultery')
P('The cartoon says,')
Q(bc('What God was trying to make clear is that works of the law have nothing to do with salvation,'))
Q(bc('be that keeping the Sabbath, being faithful to our spouses, or not coveting what others have.'))
P('It is true that no one is justified by works of law (' + r('Romans', 3, 28) + '). But the cartoon defines faith as ' + bq('an intention of aligning yourself with God', 'faith must mean an intention of aligning yourself with God') + '. Faith is not an intention. It is believing God, who justifies the ungodly:')
Q(darwin('Romans', 4, 3, 5))
P('And those whom God justifies, He washes. They do not go on in adultery as if it had "nothing to do with salvation":')
Q(rendering('', '1 Corinthians', 6, 9, ref='1 Corinthians 6:9-11'))
P('See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

H('X', 'Conclusion')
P('The cartoon closes by telling the children that ' + bq('a full understanding of God is only for the elect: the people God has set apart. People like you.', 'But a full understanding of God is only for the elect: the people God has set apart. People like you.') + ' '
  'But the elect are those who believe the gospel (' + r('Romans', 8, 29, 'Romans 8:29-30') + '; ' + r('Acts', 13, 48) + '), and this cartoon teaches "another Jesus," one who is not God, not born of a virgin, and who will not raise the wicked to judgment (' + r('2 Corinthians', 11, 4) + '). The Lord Jesus warned what it is to lead children away from Him:')
Q(darwin('Matthew', 18, 6))
P('See also ' + BC('abraham-isaac', 'Abraham Passed The Test') + ', which answers the cartoon\'s account of Abraham and Isaac, and ' + BC('adam-eve', 'What The Garden Says') + '.')

finish('cartoon', 'Teach Them Diligently: Based Camp\'s Cartoon For Children', 'Teach Them Diligently',
       'A Cartoon That Teaches Children Another Jesus')
