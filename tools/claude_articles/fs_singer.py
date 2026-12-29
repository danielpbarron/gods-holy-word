# Builds docs/claude/fallenstate/tovia-singer/index.html, answering The Fallen State episode
# "Former ANTI-CHRISTIAN Rabbi Tovia Singer Joins Jesse! (#421)" (2025-09-12).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('421')

Q(rendering('', 'Isaiah', 53, 5, ref='Isaiah 53:5-6'))

P('In September 2025 Jesse Lee Peterson had the anti-missionary rabbi <a href="https://www.outreachjudaism.org/">Tovia Singer</a>' + site('https://www.outreachjudaism.org/', 'The website is that of Outreach Judaism and names Rabbi Tovia Singer as its founder and director.') + ' on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 421</a>). '
  'Singer, whose work is turning Jews who believe in Jesus back to Judaism, says that the innocent cannot die for the wicked, that Jesus was the son of God no more than any man, that no one needs a mediator, that men are good by nature, and that a man turns back to God by his own free will. '
  'He says the New Testament is not the word of God, and that the true Messiah has not yet come. '
  'He says he goes with Moses, Daniel and Abraham every time. This article shows from the Old Testament alone that he does not believe them. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"The Innocent Cannot Die For The Sins Of The Wicked"')
P('Tovia Singer says,')
Q(fs('No one could die for your sins, as Ezekiel 18 tells us. The innocent cannot die for the sins of the wicked.', 'Tovia Singer'))
P('and that it would be ' + fq('cruel for an innocent person to suffer for the bad behavior of the guilty') + '. But Ezekiel 18 speaks of the judgment of men by men and by God for their own deeds:')
Q(rendering('', 'Ezekiel', 18, 20))
P('It does not forbid what God Himself provides. In the Torah God gave the blood of an innocent animal' + fn('Scripture does call animals evil. Jacob said of Joseph, ' + sq('a bad life has devoured him', 'Genesis', 37, 33) + ', and God promised Israel, ' + sq('I will cause evil life to cease from the land', 'Leviticus', 26, 6) + '. See also ' + sq('I send my four bad judgments upon Jerusalem, sword and famine and bad life and pestilence', 'Ezekiel', 14, 21) + '. God also holds animals to account for blood: ' + sq('From the hand of every living creature I will require it', 'Genesis', 9, 5) + ', and ' + sq('if an ox gores a man or woman and he dies, the ox shall surely be stoned', 'Exodus', 21, 28) + '. The animal is called innocent here only in this, that it is not sacrificed for any wrongdoing of its own.') + ' to atone for the guilty:')
Q(darwin('Leviticus', 17, 11))
P('And in the prophets He says of His servant, "Yehvah has laid on him the iniquity of us all" (quoted at the top), and,')
Q(rendering('', 'Isaiah', 53, 10))
P('The Hebrew Bible Singer claims to follow says the very thing he calls cruel: "Yehvah was pleased to crush him." See ' + A('whatmustido', 'What Must I Do To Be Saved?') + ' and ' + FS('kirt-schneider', 'Born Of The Will Of Man') + '.')

H('II', 'The Son And The Mediator')
P('Singer, speaking of Jesus, says He was')
Q(fs('no more or no less a son of God than you or me.', 'Tovia Singer', 'no more or no less the Son of God than you or me.'))
P('But the son of whom the prophets speak is no mere man. "His name will be called Wonderful, Counselor, Mighty God, Father of Eternity, Prince of Peace" (' + r('Isaiah', 9, 6) + '), and the nations are told,')
Q(rendering('', 'Psalms', 2, 12))
P('No one is told to take refuge in you or me. Singer also says, ' + fq('you don\'t need a mediator between you and God.') + ' But Moses was the mediator of Israel:')
Q(darwin('Deuteronomy', 5, 5))
P('and God promised a prophet like Moses, whom Israel must hear (' + r('Deuteronomy', 18, 18, 'Deuteronomy 18:18-19') + '). Peter said this prophet is Jesus (' + r('Acts', 3, 22, 'Acts 3:22-26') + ').')

H('III', '"We Are Intrinsically Good"')
P('Singer asks where the Bible says all men are evil, ' + fq('when Abraham, as an example, was a righteous person?') + ', and says,')
Q(fs('So, we are intrinsically good because we are created in the image of God.', 'Tovia Singer'))
P('But God said after the flood,')
Q(darwin('Genesis', 8, 21))
P('"There is none who does good, not even one" (' + r('Psalms', 14, 3) + '), and "there is not a righteous man on the earth who does good and does not sin" (' + r('Ecclesiastes', 7, 20) + '). Abraham was not righteous by nature.' + fn('Abraham came out of a house of idolaters: ' + sq('your fathers dwelt from antiquity, Terah, father of Abraham and father of Nahor, and they served other gods', 'Joshua', 24, 2) + '. In fear for his life, he had Sarah say she was his sister, and Pharaoh took her. Pharaoh said to him, ' + sq('What is this you have done to me? Why did you not tell me that she was your woman?', 'Genesis', 12, 18) + ' He did the same in Gerar, and Abimelech said to him, ' + sq('you have brought upon me and upon my kingdom a great sin? Deeds which should not be done, you did to me', 'Genesis', 20, 9) + '. He also married his half sister. He said of Sarah, ' + sq('truly, she is my sister, the daughter of my father, but not the daughter of my mother, and she became my woman', 'Genesis', 20, 12) + '. The law given afterward through Moses says, ' + sq('The nakedness of your sister, the daughter of your father or the daughter of your mother, born in the house or born outside, you shall not uncover their nakedness', 'Leviticus', 18, 9) + ', and ' + sq('Cursed is one who lies with his sister, his father\'s daughter or his mother\'s daughter', 'Deuteronomy', 27, 22) + '.') + ' "He believed in Yehvah and it was accounted to him - righteousness" (' + r('Genesis', 15, 6) + ').')
P('Singer says, ' + fq('So scripture says that God gives us complete free will.') + ' and,')
Q(fs('Judaism teaches what the Bible says, and that is if you turn back to the Lord, the Lord will take you back.', 'Tovia Singer'))
P('Singer is right that God takes back whoever turns to Him. ' + sq('Return to me, and I will return to you, says Yehvah of hosts', 'Malachi', 3, 7) + ', and ' + sq('let him return to Yehvah, and he will have compassion on him, and to our Gods, for he will abundantly pardon', 'Isaiah', 55, 7) + '. But no man turns back by his own free will. "Can the Ethiopian change his skin, or the leopard his spots? Then you also can do good, who are accustomed to do bad" (' + r('Jeremiah', 13, 23) + '). Moses said the turning would be God\'s work:')
Q(darwin('Deuteronomy', 30, 6))
P('So it is prayed, ' + sq('Bring us back, Yehvah, to you, and we will return', 'Lamentations', 5, 21) + ', and God heard Ephraim say, ' + sq('Turn me back, and I will turn back, for you are Yehvah my Gods', 'Jeremiah', 31, 18) + '.')

H('IV', '"It\'s Not Of God, It\'s Of Men"')
P('Singer says,')
Q(fs('I do not believe in the Christian Bible. I don\'t believe it\'s the Word of God', 'Tovia Singer'))
P('and of the New Testament,')
Q(fs('I believe the core tenets of the New Testament are opposed by the Hebrew Scriptures, and therefore it\'s not of God, it\'s of men.', 'Tovia Singer'))
P('He compares it to the Book of Mormon, and says, ' + fq('do we follow what the Bible says, or do we follow what Paul said? And if we\'ve got to choose between the two, we\'re going with Moses, Daniel, and Abraham every time.') + ' But there is no such choice. The Hebrew Scriptures themselves promise more to come: a prophet like Moses, of whom God says, ' + sq('the man who does not listen to my word that he speaks in my name, I myself will seek it from him', 'Deuteronomy', 18, 18, 19) + ', and ' + sq('a new covenant with the house of Israel and with the house of Judah', 'Jeremiah', 31, 31) + '. To go with Moses is to hear that prophet. Jesus said, "if you were believing Moses, you would be believing me, for he wrote concerning me" (' + r('John', 5, 46) + '), and the righteousness Paul preached is ' + sq('witnessed by the law and the prophets', 'Romans', 3, 21) + '. See ' + FS('gerson', 'Moses Wrote Of Another') + '.')

H('V', '"The True Messiah"')
P('Singer says, ' + fq('I believe in Christ, meaning I believe in the coming of the Messiah.') + ' and he wants Jews who believe in Jesus ' + fq('to believe in the true Messiah that, please God, will come very, very soon') + '. But Daniel, whom he says he follows every time, told when the Messiah would come: before the city and the sanctuary were destroyed.')
Q(S('Daniel', 9, 26))
P('The sanctuary was destroyed in AD 70.' + fn('This date is not recorded in Scripture. The temple was destroyed at some point, for it is not there today, but we cannot know with certainty when it happened.') + ' A Messiah who has not yet come has missed the time Daniel gave. Singer says that if Jesus is not God in the flesh, ' + fq('then it would be idolatry to believe in him') + '. He is right about what is at stake. And the son whom the nations are told to kiss, the child called Mighty God, and the servant crushed for the iniquity of us all are in his own Bible.')

H('VI', 'Conclusion')
P('Singer does not believe the Scriptures he says he follows. Moses gave blood to atone for the soul, and Singer calls it cruel. Moses said the form of man\'s heart is bad from his youth, and Singer says we are intrinsically good. Daniel said the Messiah would be cut off before the sanctuary was destroyed, and Singer says he has not come. Singer rejects the New Testament, and so he must also reject the servant whom "Yehvah was pleased to crush," the son whom the nations must kiss, the prophet like Moses, and the God who circumcises the heart. He turns Jews away from the only one who was "pierced for our transgressions."')

finish('tovia-singer', 'Pierced For His Own Transgressions: Rabbi Tovia Singer On The Fallen State', 'Pierced For His Own Transgressions',
       'How Tovia Singer Does Not Believe Moses And The Prophets')
