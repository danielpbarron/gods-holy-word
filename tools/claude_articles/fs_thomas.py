# Builds docs/claude/fallenstate/curt-thomas/index.html, answering The Fallen State episode
# "\"We're Ending This RIGHT NOW!\" Pastor STORMS OFF Interview! (#131)" (2019-06-28).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('131')
MAN = '<a href="../../atc/lordisaman/#i-god-appears-as-a-man">The LORD Is A Man, section I, "God Appears As A Man"</a>'
NOTMAN = '<a href="../../atc/lordisaman/#iv-but-god-is-not-a-man">section IV, "But God Is Not A Man"</a>'
HOMO = '<a href="../../atc/homosexuality/#ii-homosexuality-is-evil">Homosexuality &amp; Marriage, section II</a>'

Q(S('1 Timothy', 3, 2, 2))

P('In 2019 Jesse Lee Peterson had Curt D. Thomas, senior pastor of the <a href="https://www.thercla.org/">Renewed Church of Los Angeles</a>,' + site('https://www.thercla.org/', 'The leadership page of the website names Overseer Curt D. Thomas as senior pastor of the Renewed Church of Los Angeles.') + ' on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 131</a>). '
  'Thomas says he is a homosexual pastor. Asked why God would call him and not change him, he answers that God can be whatever a person needs Him to be, even a woman, and that the Bible says God is neither male nor female. He walks off before the interview ends. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"God Can Be Whatever It Is That You Need Him To Be"')
P('Thomas says,')
Q(fs('So I don\'t think that God majors where we minor and so I think that what happens is I think that we put limitations on God that God doesn\'t have. For example, we could, if you go to seminary or something like that, you find out that there\'s a thought process that God could possibly be a woman or that God could be this or that God could be that. That God can be whatever it is that you need him to be.', 'Curt D. Thomas'))
P('He gives the novel <i>The Shack</i> as an analogy, where, as he tells it, God shows Himself as a black woman cooking in a kitchen. But God does not become what men need Him to be.' + fn('Alcoholics Anonymous teaches a similar doctrine: "When, therefore, we speak to you of God, we mean your own conception of God" (<i>Alcoholics Anonymous</i>, p. 47), and of the newcomer, "He can choose any conception he likes, provided it makes sense to him" (p. 93). Darwin Fish answers, "In other words, they come up with a god of their own idea, a god as they understand Him." See <a href="../../atc/aa/#iii-idolatry">Alcoholics Anonymous Is A False Religion</a>, section III.') + ' He says, "For I, Yehvah, do not change" (' + r('Malachi', 3, 6) + '). A god who becomes whatever a man needs is a god made in that man\'s image, and God rebukes exactly that:')
Q(rendering('', 'Psalms', 50, 21))
P('Thomas carries the same idea to the nations. When Peterson says that those who do not believe in the real God have a god of their own imagination, Thomas answers, ' + fq('I wouldn\'t say that. I would say that we experience God on the level that we know God.') + ' He speaks of an Indian who has never been told of ' + fq('the ideology of God that is created here in Western culture') + '. But the God of the Bible was not created in Western culture. Jesus said, ' + sq('the salvation is from the Jews', 'John', 4, 22) + '. And the man who has never been told is not without knowledge of Him: ' + sq('He is clearly seen, both his eternal power and divinity, so that they are without excuse', 'Romans', 1, 20) + '. What that man worships instead is not God at another level, for ' + sq('the things which the nations sacrifice, they sacrifice to demons and not to God', '1 Corinthians', 10, 20) + '. Paul says the nations were ' + sq('not having hope, and without God in the world', 'Ephesians', 2, 12) + ', and Peter says of Jesus Christ, ' + sq('the salvation is not in any other', 'Acts', 4, 12) + '. So ' + sq('the God now commands all men everywhere to repent', 'Acts', 17, 30) + '.')

H('II', '"The Bible Says That God Is Neither Male Nor Female"')
P('When Peterson asks whether God could be a homosexual too, Thomas says, ' + fq('the Bible says that God is neither male nor female') + '. There is no such verse. The Bible says, "Yehvah is a man of war" (' + r('Exodus', 15, 3) + '). When Yehvah appeared to Abraham, "behold, three men were standing by him" (' + r('Genesis', 18, 1, 'Genesis 18:1-2') + '). He is the Father, and His Son is "the second man ... the lord out of heaven" (' + r('1 Corinthians', 15, 47) + '). "God is not a man that he should lie" (' + r('Numbers', 23, 19) + ') means He is not a man like us, who lies and repents, not that He is no man at all. See ' + MAN + ', and ' + NOTMAN + '.')
P('Nor is He without the female. Scripture does not say God is neither male nor female. It shows Him to be both. ' + sq('Let us make man in our image according to our likeness and let them rule', 'Genesis', 1, 26) + ', and ' + sq('in image of Gods he created him, male and female he created them', 'Genesis', 1, 27) + '. The man and the woman were both made in His image. Yehvah overwhelmingly speaks of Himself in the masculine, and calls Himself a man, but He also speaks of Himself in the feminine: ' + sq('the sun of righteousness shall arise and healing in her wings', 'Malachi', 4, 2) + '. Christ is ' + sq('wisdom of God', '1 Corinthians', 1, 24) + ', and of wisdom it is written, ' + sq('she takes her stand', 'Proverbs', 8, 2) + '. See ' + A('GodFemale', 'God In The Feminine') + '.')

H('III', '"I Am A Homosexual Pastor"')
P('Asked plainly, Thomas says, ' + fq('I am a homosexual pastor, yes.') + ' But God has spoken about this:')
Q(darwin('Romans', 1, 26, 27))
P('"Do not be deceived. Neither sexually immoral ones, nor idolaters, nor adulterers, nor soft ones, nor men who lie with males ... will inherit God\'s kingdom" (' + r('1 Corinthians', 6, 9, '1 Corinthians 6:9-10') + '). God does change men from this: "And these things some of you were. But you were washed" (' + r('1 Corinthians', 6, 11) + '). And an overseer must be "a one-woman man" (quoted at the top), so a man who lies with males is no pastor of God\'s. See ' + HOMO + '.')

H('IV', '"If We Accept Christ Back Into Our Hearts"')
P('Asked whether a man can overcome his fallen state, Thomas says, ' + fq('It is possible to overcome that fallen state if we accept Christ back into our hearts.') + ' But a man who was never saved is ' + sq('without Christ', 'Ephesians', 2, 12) + ', so he has no Christ to accept back,' + fn('A saved man may wander from the truth and be turned back: ' + sq('Brethren, if anyone among you wanders from the truth, and someone turns him back', 'James', 5, 19, 20) + '. That is different from ' + sq('sinning willfully after receiving the full knowledge of the truth', 'Hebrews', 10, 26) + '.') + ' and no man comes by his own accepting:')
Q(S('John', 6, 44))

H('V', 'Conclusion')
P('Asked why God would call him and not change him, Thomas answers with a God who can be anything. But the God of the Bible is not shaped by what men need. "You thought that I was altogether like you. I will rebuke you and set it in order before your eyes."')

finish('curt-thomas', 'A Man Of One.. Man? Pastor Curt D. Thomas On The Fallen State', 'A Man Of One.. Man?',
       'The False Teaching Of Curt D. Thomas')
