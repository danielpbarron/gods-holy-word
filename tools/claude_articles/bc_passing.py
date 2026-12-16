# Builds docs/claude/basedcamp/in-passing/index.html: one article collecting claims about the Bible
# made in passing in Based Camp episodes whose main topic is something else.
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *
import common

def ep(slug, title, date):
    u = episode(slug)
    return f'the episode <a href="{u}">{title}</a> ({date})'

Q(darwin('John', 10, 35))

P('Besides the episodes of <i>Based Camp</i> answered in their own articles (see <a href="#ix-the-other-articles">the list at the end</a>), many episodes about other subjects say something about the Bible in passing. This article collects the claims among them that are contrary to the Scripture, each with the Scripture that answers it. '
  'All quotations below are from the episodes\' own transcripts, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', '"Then I Just Wouldn\'t Believe The Bible"')
P('In ' + ep('og-atheist-youtube-split-why-did', '“OG Atheist Youtube Split”', 'April 2026') + ', Malcolm Collins says of those who write to correct him from the Bible,')
Q(bc('the problem is, is that if you could convince me that the Bible is saying that, then I just wouldn’t believe the Bible.', 'Malcolm Collins'))
P('This explains much of what is answered in the other articles. The Collinses do not submit their reason to the Scripture. They submit the Scripture to their reason. But "the writing is not able to be destroyed" (quoted at the top), and God looks to the one "who trembles at my word" (' + r('Isaiah', 66, 2) + ').')

H('II', 'Jesus Was Not A Traveling Magician')
P('In ' + ep('did-christians-outbreed-the-competition', '“Did Christians Outbreed the Competition?”', 'December 2024') + ', Malcolm Collins says Simon the sorcerer saw Jesus and')
Q(bc('he said, Hey, can I buy that trick from you?And Jesus got really mad about it.', 'Malcolm Collins', words='he said, Hey, can I buy that trick from you?'))
P('and that the miracles of Jesus ' + bq('We\'re not seen as uniquely spectacular or out of place when contrasted with the type of feeds performed by traveling magicians.') + ' '
  'But Simon never met Jesus. He offered money to the apostles, after Jesus had gone up into heaven, and it was Peter who rebuked him:')
Q(darwin('Acts', 8, 18, 20))
P('And the works of Jesus were not like the tricks of magicians. The man born blind said,')
Q(darwin('John', 9, 32, 33))
P('Peter told the crowd at Pentecost that Jesus was "a man attested from God unto you by powers and wonders and signs" (' + r('Acts', 2, 22) + '). John wrote the signs down "so that you may believe" (' + r('John', 20, 31) + ').')

H('III', 'Suicide')
P('In ' + ep('should-canada-be-allowed-to-kill', '“Should Canada Be Allowed to Kill Homeless People If They Are Sad?”', 'February 2025') + ', Malcolm Collins says,')
Q(bc('The Bible, Is, is it seems very clearly not against suicide, to be honest.', 'Malcolm Collins'))
P('and in ' + ep('did-woke-20-already-fail-an-evolutionary', '“Did Woke 2.0 Already Fail?”', 'August 2026') + ' he says the Bible ' + bq('extols and treats as heroes people like Samson who end up killing themselves', 'The Bible explicitly extols and treats as heroes people like Samson who end up killing themselves in an act to make the world a better place') + '. '
  'Samson did not take his life to end his suffering. He called on Yehvah to strengthen him to execute judgment on the Philistines, God\'s enemies, and died in doing it:')
Q(darwin('Judges', 16, 28, 30))
P('When the jailer in Philippi drew his sword to kill himself, Paul stopped him:')
Q(darwin('Acts', 16, 27, 28))
P('A man\'s life is not his own to take:')
Q(rendering('', '1 Corinthians', 6, 19, ref='1 Corinthians 6:19-20'))

H('IV', '"The Bible\'s Not Against It"')
P('In ' + ep('the-effective-altruism-to-sx-work', '“The Effective Altruism to S*X Work Pipeline”', 'March 2025') + ', Simone Collins says, of having been a lesbian,')
Q(bc('If I was like, well, I was a lesbian. The Bible\'s not against it.', 'Simone Collins'))
P('Darwin\'s note says Romans 1:26 "is the only verse in the Bible that specifically addresses lesbianism." But it does address it:')
Q(darwin('Romans', 1, 26, 27))
P('"Dishonorable passions," "against nature." And in ' + ep('lgbtqia-captured-girl-scouts-how', '“LGBTQIA+ Captured Girl Scouts”', 'October 2026') + ', it says')
Q(bc('a plain reading of the bible by any reasonable person would have keeping the Sabbath be an infinitely bigger deal than not living a gay lifestyle.'))
P('But Paul names "men who lie with males" among those who "will not inherit God\'s kingdom," and says of the Corinthians, "these things some of you were. But you were washed":')
Q(rendering('', '1 Corinthians', 6, 9, ref='1 Corinthians 6:9-11'))

H('V', 'Feasts, Sabbaths, And Halloween')
P('In ' + ep('halloween-and-the-colonization-of', '“Halloween &amp; The Colonization of Christian Holidays”', 'October 2026') + ', Malcolm Collins says,')
Q(bc('you’re actually explicitly allowed celebrations like Halloween in the bible.', 'Malcolm Collins'))
P('citing "Galatians two sixteen." The verse he quotes is Colossians 2:16, and it speaks of the feasts, new moons, and Sabbaths of the law, which were "a shadow of the things about to be":')
Q(rendering('', 'Colossians', 2, 16, ref='Colossians 2:16-17'))
P('(This also answers the Sabbath claim above.) The verse does not permit Christians to take up the customs of the nations. God says,')
Q(rendering('', 'Jeremiah', 10, 2))
Q(darwin('Deuteronomy', 12, 30, 31, ref='Deuteronomy 12:30-31', fix=[('[32H13:1] Everything that I command you, it you shall be careful to do. Do not add upon it and do not withdraw from it.”', '')]))
P('See ' + BC('christmas', 'In Spirit And Truth') + '.')

H('VI', 'Men And Beasts')
P('In ' + ep('jews-will-replace-you-but-why', '“Jews Will Replace You ... But Why?”', 'July 2025') + ', Malcolm Collins says that')
Q(bc('Ecclesiastes three 18 to 21 pretty clearly says the exact opposite, that we are, , tested by God , to make sure that we do not think of ourselves as, , different from animals.', 'Malcolm Collins'))
P('Ecclesiastes 3 speaks of what man sees "under the sun": man and beast both die. But the same passage asks,')
Q(rendering('', 'Ecclesiastes', 3, 21))
P('and the book answers at its end:')
Q(rendering('', 'Ecclesiastes', 12, 7))
P('The beast was not made in the image of God. Man was (' + r('Genesis', 1, 27) + '), and that is why the murderer of a man must die and the slayer of a beast need not (' + r('Genesis', 9, 6) + ').')

H('VII', 'The Soul')
P('In ' + ep('beyond-lindsey-if-women-are-not-responsible', '“Beyond Lindsey”', 'September 2026') + ', Simone Collins says,')
Q(bc('Well, because the Bible doesn’t even have the word for soul anyway.', 'Simone Collins'))
P('But the Hebrew word for soul is נֶפֶשׁ (nephesh), and it is all through the Bible. Many translations hide it, writing "life" where the Hebrew says "soul," as in this verse:')
Q(darwin('Deuteronomy', 12, 23, fix=[('“Only', 'Only')]))
P('"The blood is the soul" (see also ' + r('Genesis', 9, 4) + '; ' + r('Leviticus', 17, 14) + '). And God Himself has a soul:')
Q(rendering('', 'Psalms', 11, 5))
P('See also ' + r('Isaiah', 42, 1) + '. So God has blood, "the assembly of the Lord and God, which he obtained through his own blood" (' + r('Acts', 20, 28) + '), and man was made in His image: "because in the image of Gods he made the Adam" (' + r('Genesis', 9, 6) + '). See <a href="../../atc/lordisaman/#vii-god-s-soul-god-s-blood">The Lord Is A Man, section VII, "God\'s Soul, God\'s Blood"</a>.')
P('Nor does the soul end when the body dies. Jesus said, "do not fear those who can kill the body, but are not able to kill the soul" (' + r('Matthew', 10, 28) + '). See ' + BC('hell', 'Their Worm Does Not End') + ', section II.')

H('VIII', 'Holy Gods')
P('In ' + ep('is-religion-the-answer-to-ai-alignment', '“Is Religion the Answer to AI Alignment?”', 'February 2026') + ', it rightly says')
Q(bc('the Bible actually refers to God in both the plural and the singular at different points.'))
P('That is true. "He is holy Gods" (' + r('Joshua', 24, 19) + '); "Let us make man in our image" (' + r('Genesis', 1, 26) + '). And in ' + ep('racism-through-history-get-a-phd', '“Racism Through History”', 'June 2026') + ', Malcolm Collins says,')
Q(bc('the Trinity, for example, is just not that well-supported by the Bible as a concept.', 'Malcolm Collins'))
P('Here he is right. "Trinity" is not a word of the Bible, and the creed that defines it says of the father, son, and holy spirit, "they are not three Gods, but one God." The Scripture never says that (' + r('Proverbs', 30, 6, 'Proverbs 30:5-6') + '). It says He is Gods. The son is God ("the word was God," ' + r('John', 1, 1) + '), and He has a God: "the God, your God, anointed you" (' + r('Hebrews', 1, 9, 'Hebrews 1:8-9') + '; ' + r('John', 20, 17) + '). On the cross God was forsaken by God:')
Q(darwin('Matthew', 27, 46))
P('See ' + '<a href="../../atc/heisholygods/#v-an-unholy-creed">He Is Holy Gods, section V, "An Unholy Creed"</a>.')
P('But in ' + ep('rationalist-civil-war-god-is-real', '“Rationalist Civil War: God is Real After All?”', 'August 2025') + ', Malcolm Collins says,')
Q(bc('we know the God described in the Christian Bible does not have unity of thought because Satan exists and is can oppose God.', 'Malcolm Collins'))
P('But Satan is a creature, and he does nothing God has not purposed (' + r('Job', 1, 12) + '). God says,')
Q(rendering('', 'Isaiah', 46, 10))
P('See ' + BC('devil', 'The Father Of Lies') + '.')

H('IX', 'The Other Articles')
P('These episodes are answered in their own articles: '
  + ', '.join(BC(n, t) for n, t in [
      ('pre-adamites', 'One Blood'), ('abraham-isaac', 'Abraham Passed The Test'), ('genesis-numbers', 'The Flood Was Real'),
      ('adam-eve', 'What The Garden Says'), ('cartoon', 'Teach Them Diligently'), ('angels', 'The Messengers Ate'),
      ('marriage', 'What God Has Joined'), ('evolution', 'Six Days'), ('prophets', 'One Way'), ('amalek', 'Mercy And The Sword'),
      ('slavery', 'The Law Of Yehvah Is Perfect'), ('christmas', 'In Spirit And Truth'), ('lust', 'In His Heart'),
      ('cross', 'The Word Of The Cross'), ('religion', 'The Creature Rather Than The Creator'), ('generation', 'This Generation'),
      ('sins', 'The Greater Sin'), ('more-sins', 'Once For All Delivered'), ('tomboy', 'A Woman Who Fears Yehvah'),
      ('idolatry', 'A Jealous God'), ('devil', 'The Father Of Lies'), ('abrahamic-faith', 'No God Formed After Me'),
      ('fertility', 'In His Image'), ('martyrdom', 'To The Law And To The Testimony'), ('sacrifice', 'The Lamb Of God'),
      ('hell', 'Their Worm Does Not End'), ('judaism', 'Because Of Yehvah\'s Love')]) + '.')
P('Whatever the subject, the answer to every error is the same Scripture, and the same gospel. See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('in-passing', 'In Passing: Based Camp on the Bible', 'In Passing',
       'Claims About The Bible Made In Passing On Based Camp')
p = f'{common.ROOT}/claude/basedcamp/in-passing/index.html'
s = open(p, encoding='utf-8').read()
s = re.sub(r'Quotations of the episode from its <a href="[^"]+">transcript</a>\.', 'Quotations of each episode from its transcript, linked at each quotation.', s)
open(p, 'w', encoding='utf-8').write(s)
