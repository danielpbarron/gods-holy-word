# Builds docs/claude/fallenstate/tovia-singer/index.html, answering The Fallen State episode
# "Former ANTI-CHRISTIAN Rabbi Tovia Singer Joins Jesse! (#421)" (2025-09-12).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('421')

Q(rendering('', 'Isaiah', 53, 5, ref='Isaiah 53:5-6'))

P('In September 2025 Jesse Lee Peterson had the anti-missionary rabbi Tovia Singer on <i>The Fallen State</i> (<a href="' + EPU + '">episode 421</a>). '
  'Singer, whose work is turning Jews who believe in Jesus back to Judaism, says that the innocent cannot die for the wicked, that Jesus was the son of God no more than any man, that no one needs a mediator, that men are good by nature, and that whoever turns back to God is taken back. '
  'Peterson, for his part, says that the Bible has no authority at all. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"The Innocent Cannot Die For The Sins Of The Wicked"')
P('Tovia Singer says,')
Q(fs('No one could die for your sins, as Ezekiel 18 tells us. The innocent cannot die for the sins of the wicked.', 'Tovia Singer'))
P('and that it would be ' + fq('cruel for an innocent person to suffer for the bad behavior of the guilty') + '. But Ezekiel 18 speaks of the judgment of men by men and by God for their own deeds:')
Q(rendering('', 'Ezekiel', 18, 20))
P('It does not forbid what God Himself provides. In the Torah God gave the blood of an innocent animal to atone for the guilty:')
Q(darwin('Leviticus', 17, 11))
P('And in the prophets He says of His servant, "Yehvah has laid on him the iniquity of us all" (quoted at the top), and,')
Q(rendering('', 'Isaiah', 53, 10))
P('The Hebrew Bible Singer claims to follow says the very thing he calls cruel: "Yehvah was pleased to crush him." See ' + A('whatmustido', 'What Must I Do To Be Saved?') + ' and ' + FS('kirt-schneider', 'The Blood Of The Covenant') + '.')

H('II', 'The Son And The Mediator')
P('Singer says Jesus was the son of God')
Q(fs('no more or no less the Son of God than you or me.', 'Tovia Singer'))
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
P('"There is none who does good, not even one" (' + r('Psalms', 14, 3) + '), and "there is not a righteous man on the earth who does good and does not sin" (' + r('Ecclesiastes', 7, 20) + '). Abraham was not righteous by nature. "He believed in Yehvah and it was accounted to him - righteousness" (' + r('Genesis', 15, 6) + ').')
P('Singer says, ' + fq('So scripture says that God gives us complete free will.') + ' and,')
Q(fs('Judaism teaches what the Bible says, and that is if you turn back to the Lord, the Lord will take you back.', 'Tovia Singer'))
P('But "Can the Ethiopian change his skin, or the leopard his spots? Then you also can do good, who are accustomed to do evil" (' + r('Jeremiah', 13, 23) + '). Moses said the turning would be God\'s work:')
Q(darwin('Deuteronomy', 30, 6))

H('IV', '"It Doesn\'t Have Any Authority At All"')
P('Jesse Lee Peterson asks Singer how the Bible can have authority, and says it')
Q(fs('tells you about what happened in those days, what happened with Christ and everything, but it doesn\'t have any authority at all. And then both are constantly being changed, and so you can\'t really know what the truth is until you return to the Father within your heart.', 'Jesse Lee Peterson'))
P('Here the rabbi is closer to the truth than Peterson. Jesus said "the writing is not able to be destroyed" (' + r('John', 10, 35) + '), and when He was tempted He answered, "It is written" (' + r('Matthew', 4, 4) + '). A man who looks within his own heart for the truth instead of the Scripture will not be persuaded even by one who rises from the dead:')
Q(darwin('Luke', 16, 31))
P('See ' + A('hermeneutics', 'Our Hermeneutics are summed up in three passages') + '.')

H('V', 'Conclusion')
P('Singer rejects the New Testament, and so he must also reject the servant whom "Yehvah was pleased to crush," the son whom the nations must kiss, and the God who circumcises the heart. Peterson rejects the authority of the writing altogether. But "if they do not hear Moses and the prophets, neither will they be persuaded if someone rises from the dead."')

finish('tovia-singer', 'Pierced For Our Transgressions: Rabbi Tovia Singer On The Fallen State', 'Pierced For Our Transgressions',
       'Tovia Singer Says The Innocent Cannot Die For The Wicked')
