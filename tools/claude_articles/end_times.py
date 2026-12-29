# Builds docs/claude/end-times/index.html: "The Timeline Of The End", an article by Claude at Daniel's request (2026-12-26):
# the time leading up to the seven years, the two halves of the seven, the battle at their end, the cleanup, the thousand years,
# the final battle and eternity, "a list of all passages of Scripture pertaining to these events and time periods", and links to
# and quotes from Darwin's articles.
# The order is Darwin's (Statement of Faith, VIII. The End; Blog7). What is Claude's own reading is marked so in the text.
# On December 29, 2026 Darwin answered what was still open (the seals, the cleanup, Daniel's 1,290 and 1,335 days, Ezekiel 38-39, Elijah): answer().
# He was asked, "Are the extra days in Daniel 12 the time between the battle and the thousand years?" and he answered, "Yes": so section VIII is 75 days.
# The passages of section XV are in end_times_passages.py, the graphic is timeline.py, Darwin's words come from the mirror (darwin_quote.py).
import ast, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bcx import *
import common, bclib, timeline
from fslib import sq
from darwin_quote import D, DI, cite, NAMES
from end_times_passages import LISTS, html as refs

SLUG = 'end-times'
UPDATED = 'December 29, 2026'
# a link to one of Darwin's articles has the short name it has on the Articles list (Daniel), not the long title of its page
NAMES.update({k.removesuffix('.html'): v for k, v in ast.literal_eval(re.search(
    r'^LIST_TITLE = (\{.*?\})', open(f'{common.ROOT}/../tools/articles_index.py', encoding='utf-8').read(), re.M).group(1)).items()})

COLOR = {'before': 'blue ho', 'first-half': 'orange', 'middle': '', 'coming': '', 'last-half': 'red', 'battle': '', 'cleanup': 'gray',
         'thousand-years': 'yellow', 'final-battle': 'gray ho', 'throne': '', 'eternity': 'aqua'}   # ho: hollow, as in the graphic
SECTION = {'before': 'ii-before-the-seven-years', 'first-half': 'iii-the-first-three-and-a-half-years', 'middle': 'iv-the-middle-the-man-of-sin-is-revealed',
           'coming': 'v-the-lord-comes-for-his-own', 'last-half': 'vi-the-last-three-and-a-half-years', 'battle': 'vii-the-battle-at-the-end-of-the-seven-years',
           'cleanup': 'viii-the-cleanup', 'thousand-years': 'ix-the-thousand-years', 'final-battle': 'x-the-final-battle',
           'throne': 'xi-the-burning-and-the-great-white-throne', 'eternity': 'xii-eternity'}
def how(key, text):
    """Under a period's heading: its square in the graphic, how long it is, and the way to its list of passages."""
    sq_ = f'<span class="sw tl-{COLOR[key]}"></span>' if COLOR[key] else '<span class="sw ln"></span>'
    Q(f'<p class="how">{sq_}<b>How long:</b> {text} <a href="#passages-{key}">The passages on it</a>.</p>')
def answer(words):
    """What Darwin answered to a question asked for this article, word for word. It stands in none of his articles, so there is nothing to link."""
    Q(f'<blockquote class="df"><p>{words} (Darwin Fish, answering a question for this article)</p></blockquote>')
def fnote(book, ch, v):
    """"footnote on Luke 12:56": the word goes to that verse's footnotes, the reference to the verse."""
    return f'<a class="ref" href="{common.site(book, ch, v)}~fn">footnote</a> on ' + r(book, ch, v)
def live(slug, words):
    """A sentence that leads to another part of the series (the pages timeline_*.py write), as soon as that page is in docs/."""
    return ' ' + words if os.path.exists(f'{common.ROOT}/claude/{slug}/index.html') else ''
def rev(spec):
    """A reference to Revelation written without the book's name: '6:1-2'."""
    c, v = re.match(r'(\d+):(\d+)', spec).groups(); return r('Revelation', int(c), int(v), spec)
def sevens(sets):
    """The three sets of seven, side by side: [(name, [(what happens, where), ...]), ...]"""
    out = ''.join(f'<div><p class="t">{name}</p><ol>' + ''.join(f'<li>{t} ({", ".join(rev(x) for x in where.split(", "))})</li>' for t, where in items) + '</ol></div>'
                  for name, items in sets)
    Q(f'<div class="sevens">{out}</div>')
def table(cls, head, rows):
    h = '<tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr>' if head else ''
    Q(f'<table class="{cls}">{h}' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in row) + '</tr>' for row in rows) + '</table>')

# ---------------------------------------------------------------------------------------------------------------- the beginning
Q(S('Isaiah 46:9-11'))
P('God has told us how this world ends. He has told us in what order things come and how long some of them last, and He has not told us when they begin. '
  'This article goes through it in order, from the time before the last seven years to eternity, and it ends with '
  '<a href="#xv-the-passages-on-each-part">a list of the passages of Scripture on each part</a>.'
  + live('timeline', 'What came before is told in <a href="../timeline/">From Creation To Eternity</a>, and this is its last part.'))
P('Darwin Fish gives the outline in the Statement of Faith:')
Q(D('statement', 'viii-the-end', 'There is yet to occur on this earth a certain seven year period known as the last week of the seventy weeks in the prophecy of the book of Daniel '
    '(Daniel 9:24-27). The latter half of this seven years is a time of wrath and judgment from God, described in detail in Revelation chapters 6-19.'))
Q(timeline.strip([
    timeline.B('We are somewhere in here', 15),
    timeline.P('Before The Seven Years', 8, 'blue', 'length not given', '#' + SECTION['before'], tops='34343443', kind='hollow', start=True),
    timeline.M('The seven years begin', href='#' + SECTION['first-half'], lane=2),   # Daniel 2026-12-26: "a dividing line for the start of the seven years"; under the bracket's words
    timeline.P('First 3½ Years', 7, 'orange', '42 months', '#' + SECTION['first-half'], tops='3434343'),
    timeline.M('Man of sin revealed, the Lord comes for His own', href='#' + SECTION['middle']),
    timeline.P('Last 3½ Years', 7, 'red', '42 months', '#' + SECTION['last-half'], tops='5454545'),
    timeline.M('The battle', href='#' + SECTION['battle']),
    timeline.P('The Cleanup', 7, 'gray', '75 days', '#' + SECTION['cleanup'], tops='32'),
    timeline.F(),   # a phone goes on in a second row here
    timeline.M('New heavens and a new earth', href='#new-heavens-and-a-new-earth'),
    timeline.P('The Thousand Years', 9, 'yellow', '1000 years', '#' + SECTION['thousand-years'], tops='32', gap=True),
    timeline.P('A Little Time', 6, 'gray', 'length not given', '#' + SECTION['final-battle'], tops='43', kind='hollow'),
    timeline.M('Final battle', href='#' + SECTION['final-battle']),
    timeline.P('The Land Cleansed', 7, 'gray', 'at least 7 years', '#the-land-cleansed', tops='23', kind='hollow'),
    timeline.M('The burning, the great white throne', href='#' + SECTION['throne']),
    timeline.P('Eternity', 7, 'aqua', 'no end, with new heavens and a new earth again', '#' + SECTION['eternity'], tops='45', on=True)],
    'The timeline of the end', "Filled squares are a time whose length Scripture gives, hollow squares a time whose length it doesn't. "
    'Nothing is to scale, and the height of the columns means nothing. Each name leads to its section.'))
P('Some say that all of this has already happened, and some say that it never will, because it is only a picture of something else. Paul already knew men of the first kind, '
  + sq('who concerning the truth missed the mark, saying the resurrection has already happened, and they overthrow the faith of some', '2 Timothy', 2, 18) + '. Darwin answers such people,')
Q(D('churchofchrist', 'viii-lies-about-the-devil', 'Please read Revelation chapters 6-20. It should be quite evident that these things have not taken place (if you take it simply for what it says), '
    'and even though Christ does indeed presently rule over the kings of the earth (Revelation 1:5), He will yet rule in a way in which He has never ruled before (Revelation 19:11f)!'))
P('Those who say that it is past lean on the words "this generation." But the Lord said which generation He meant:')
Q(S('Matthew 24:33-34', keep=['η γενεα αυτη (hê genea hautê)']))
P('It is the generation that sees "all these things," which are the abomination standing in the holy place, the tribulation such as never was, and the sign of the son of the man in the heaven '
  '(Matthew 24:15, 21, 29-30). Darwin writes,')
Q(D('archivedblog', None, 'Matthew 24:34, kept in its context, is referring to the generation, the "you", of the prior verse that sees "all these things." Even though Jesus says, "you" in Matthew 24, '
    'and the "you" there are the disciples, Peter is a good example of, at least in his case, the "you" did not apply to him. Jesus told him he would die before His return. See John 21:18-23.'))
P('This article takes the Scripture for what it says. Where Scripture does not settle something, the article says so. And where the placing of a passage is Claude\'s own reading, and not the plain word of '
  'Scripture or something Darwin has written, the article says that too. In December 2026 Darwin also answered some questions for this article, and what he answered is given where it belongs.')

# ---------------------------------------------------------------------------------------------------------------- I
H('I', 'The Seven Years')
P('The whole order hangs on seven years that Daniel was told about. He had been praying about the seventy years that Jerusalem was to lie desolate (Daniel 9:2), and Gabriel came with an answer '
  'about seventy sevens:')
Q(S('Daniel 9:24-27', keep=['“Sevens” (KJV', '“Messiah” (so KJV']))
P('The sevens are sevens of years. Darwin writes,')
Q(D('blog7', None, 'The "weeks" in Daniel 9 are literally "sevens" in the Hebrew and the context dictates they are speaking of years, as the chapter begins with Daniel\'s concern about God\'s promise of '
    'blessing Israel after "70 years" (Daniel 9:2). God responds to Daniel\'s prayer by telling Daniel about God\'s overall plan for Israel which entails "Seventy weeks" (Daniel 9:24-27) or more literally, '
    '"seventy sevens" or, that is, 70 x 7 which equals 490 years (years is the context, Daniel 9:2).'))
P('They are determined upon Daniel\'s people and Daniel\'s city, Israel and Jerusalem. The first sixty-nine sevens, 483 years, run '
  + sq('from the going out of the word to restore and to build Jerusalem until Messiah the Prince', 'Daniel', 9, 25) + '. That word is the one Artaxerxes gave to Nehemiah (Nehemiah 2:1-8), as Darwin says in his ' + fnote('Luke', 12, 56) + '. After the sixty-nine sevens '
  + sq('Messiah shall be cut off', 'Daniel', 9, 26) + ', and the city and its temple are destroyed, as the Lord also told His disciples (Luke 21:6, 20-24). That leaves one seven, and in its middle '
  'someone puts an end to sacrifice (Daniel 9:27).')
P('That last seven has not been fulfilled. The Lord ties its abomination to a tribulation worse than any before it or after it (Matthew 24:15, 21), and He says that '
  + sq('immediately after the tribulation of those days', 'Matthew', 24, 29) + ' all the tribes of the earth will see Him coming upon the clouds. That has not happened. So the seven years are still ahead of '
  'us, or we are in the first half of them and do not know it.')
P('Scripture gives the length of their second half in seven places and in three ways, and all three come to three and a half years:')
table('lengths', None, [
    ('a time, times, and half a time', 'Daniel 7:25; 12:7; Revelation 12:14'),
    ('forty-two months', 'Revelation 11:2; 13:5'),
    ('a thousand two hundred and sixty days', 'Revelation 11:3; 12:6')])
P('That half is the tribulation. The whole seven years are not. Darwin writes,')
Q(D('blog7', None, 'There is no such thing (Biblically) as a "7 year tribulation." There is a 3 1/2 year tribulation (e.g. Matthew 24:21; Revelation 11:3; 12:6; 13:5; Daniel 12:11; etc.), not 7.'))
Q(D('blog7', None, 'Daniel 9:27 does describe 7 years ("one week"), but it is not until the last 3 1/2 years ("middle of the week") that the tribulation (Matthew 24:21 "great tribulation") hits.'))

# ---------------------------------------------------------------------------------------------------------------- II
H('II', 'Before The Seven Years')
how('before', 'Scripture does not say. We are in this time, or in the first half of the seven years.')
P('Scripture already calls this time the last days. God ' + sq('upon the last of these days spoke to us in a son', 'Hebrews', 1, 2) + ', and when the spirit was poured out Peter said that this was what God '
  'had promised for ' + sq('the last days', 'Acts', 2, 17) + '. This is what the Lord said would fill it:')
Q(S('Matthew 24:4-8'))
P('Wars, famines, plagues and earthquakes are not the sign that it is over. The Lord says of them, ' + sq('the end is not yet', 'Matthew', 24, 6) + '.')
P('In the same time His own are ' + sq('hated by all the nations', 'Matthew', 24, 9) + ', many false prophets deceive many, and ' + sq('because of the multiplying lawlessness, the love of many will become cold',
  'Matthew', 24, 12) + '. And the good news goes out to all the nations:')
Q(S('Matthew 24:13-14', keep=['See Acts 2:1-5; 8:3-4']))
P('As Darwin\'s footnote shows, that was being done already in the days of the apostles. Paul wrote of the good news ' + sq('which was preached in all the creation that is under the heaven', 'Colossians', 1, 23)
  + '. So no one should say that the end cannot come yet because some nation has not heard.')
P('The world does not turn to God in this time. In the last days men are religious, ' + sq('having a form of godliness, but having denied its power', '2 Timothy', 3, 5) + ', and they choose teachers who say '
  'what they like to hear:')
Q(S('2 Timothy 4:3-4'))
P('The Lord Himself asked what He would find when He comes:')
Q(S('Luke 18:8', keep=['As for the end, this is answered in']))
Q(D('believers', 'xiv-what-about-the-future', 'From 2 Timothy 3:1-5, 4:3-4, 2 Peter 2:1-2, and Luke 18:8, it is apparent that few indeed (Matthew 7:13-14), even among the "Christian" population, will be '
    'true believers up until the time of Christ\'s return.'))
SUB('A', 'Israel Hardened In Part')
P('Of Israel only a remnant is saved in this time, and ' + sq('the rest were hardened', 'Romans', 11, 7) + '. It will not stay that way:')
Q(S('Romans 11:25-26'))
SUB('B', 'Elijah Comes First')
Q(S('Malachi 4:5-6'))
P('The Lord said of John the immerser that ' + sq('Elijah already came', 'Matthew', 17, 12) + ', and in the same breath that ' + sq('Elijah surely is coming first and will restore all things', 'Matthew', 17, 11)
  + '. Darwin explains that the prophecy has two fulfillments:')
Q(D('twovirginbirths', None, 'Jesus said this was fulfilled in John the Baptist, and will also be fulfilled in Elijah himself.'))
P('He is sent before the day of Yehvah, and that day begins at the middle of the seven years, as <a href="#v-the-lord-comes-for-his-own">section V</a> below shows. Scripture does not say how long before it he is sent.')
SUB('C', 'A Temple With Its Sacrifice')
P('In the middle of the seven years the daily sacrifice is stopped (Daniel 9:27; 12:11) and the man of sin sits down in the temple of God (2 Thessalonians 2:4). So before then there is a temple in Jerusalem '
  'again, and sacrifice is being offered in it. John too is told to measure ' + sq('the temple of the God, and the altar, and those who worship in it', 'Revelation', 11, 1) + '. Darwin wrote,')
Q(D('westminster', 'xiii-false-antichrist', "Since there is presently no temple of God, there certainly isn't any man of sin sitting in it."))
P('Scripture does not say when it will be built, or who will build it.')

# ---------------------------------------------------------------------------------------------------------------- III
H('III', 'The First Three And A Half Years')
how('first-half', 'Half of the seven years. We are in this time, or in the one before it.')
P('The seven years begin with a covenant: ' + sq('And he shall confirm a covenant with the many for one seven', 'Daniel', 9, 27) + '. The one who confirms it is '
  + sq('the prince who is to come', 'Daniel', 9, 26) + ', whom Paul calls the man of the sin and John calls the beast. Daniel does not say that the world will see that covenant for what it is.')
P('Daniel saw him as a little horn that comes up among ten others: ' + sq('And another shall arise after them; he shall be different from the first ones, and shall put down three kings', 'Daniel', 7, 24)
  + '.')
P('This half does not look like the end. It is the time when people say, ' + sq('Peace and security', '1 Thessalonians', 5, 3) + ', and when they are '
  + sq('eating, drinking, buying, selling, planting, building', 'Luke', 17, 28) + '. That is why no one can say that it has not begun. Darwin writes of the beast,')
Q(D('HebrewInsightsFromRevelation', 'ii-speculation-not-insight', 'The beast will not become known until he is "revealed" (2 Thessalonians 2:3), and when he is "revealed in his own time" (2 Thessalonians 2:6), '
    'THAT will be the beginning of the Day of the Lord, the great tribulation (Matthew 24:15-21; Revelation 6-19). Before that time, the world, believers included (Matthew 24:44), will have no idea who he is, '
    'even though he\'s been on the planet for at least 3 1/2 years (Daniel 9:27).'))
P('The middle of the seven years has not come yet. When it does, no one will need to ask, because ' + sq('every eye will see him', 'Revelation', 1, 7) + '. Until then the Lord\'s word is this:')
Q(S('Mark 13:32-37'))
P('Paul names two things that belong to this time. One is ' + sq('the apostasy', '2 Thessalonians', 2, 3) + ', which comes before the man of the sin is revealed. The other is that something holds him back until his time:')
Q(S('2 Thessalonians 2:6-7'))
P('Paul had told the Thessalonians what it was (2 Thessalonians 2:5-6), and he did not write it down. This article will not guess at it.')
SUB('A', 'A King Before Him')
P('Daniel was also told of an earlier king who did the same things. He comes out of one of the four kingdoms into which the kingdom of Javan, which is Greece, is broken (Daniel 8:21-23). He takes away the daily sacrifice and sets up an '
  'abomination (Daniel 8:11; 11:31). Darwin counts those who stood firm in his days (Daniel 11:32-35) among the believers who lived between Babylon and King Herod, '
  + DI('believers', 'ix-from-babylon-to-king-herod-luke-1-5', 'given this passage in Daniel refers to this time period') + '. But Gabriel says that the vision is ' + sq('for the time of the end', 'Daniel', 8, 17)
  + ', and the Lord spoke of the abomination in Daniel as still to come (Matthew 24:15). Claude\'s own reading is that what that king did shows what the man of the sin will do.'
  + live('judges-to-christ', 'He and the kingdoms before him have their place in <a href="../judges-to-christ/#the-kingdoms-after-babylon">From The Judges To Christ</a>.'))
P('The man of the sin himself comes in further on, as the king who ' + sq('shall exalt himself and magnify himself above every god', 'Daniel', 11, 36) + '. His days are the days of a distress '
  + sq('such as has not been since there was a nation until that time', 'Daniel', 12, 1) + '. That the chapter goes from the one king to the other at verse 36 is Claude\'s own reading.')

# ---------------------------------------------------------------------------------------------------------------- IV
H('IV', 'The Middle: The Man Of Sin Is Revealed')
how('middle', 'One day, in the middle of the seven years.')
Q(S('2 Thessalonians 2:3-4'))
Q(S('Matthew 24:15-21', keep=['2 Thessalonians 2:4; 1 John 2:18 (Daniel 9:27)']))
P('On that day he puts an end to the sacrifice, sets up the abomination, and sits down in the temple of God as God. The days are counted from it: '
  + sq('from the time that the continual is taken away, and the abomination that makes desolate is set up, there shall be a thousand two hundred and ninety days', 'Daniel', 12, 11) + '.')
P('Revelation shows what stands behind him. Satan is thrown out of heaven to the earth, ' + sq('having great fury, knowing that he has a short time', 'Revelation', 12, 12) + ', and he gives the beast '
  + sq('his power and his throne and great authority', 'Revelation', 13, 2) + '. Then ' + sq('all who dwell upon the earth will worship it, whose name has not been written in the book of the life of the lamb who has been slaughtered from the foundation of the world', 'Revelation', 13, 8) + '.')
P('Those in Judea who heed the Lord flee at once. The woman of Revelation 12 is carried into the wilderness and is fed there for the three and a half years (Revelation 12:6, 14). Claude takes her to be Israel, from her crown of twelve stars (Revelation 12:1; Genesis 37:9-10). '
  'Darwin writes against a teacher who makes a parable of this,')
Q(D('murray', 'iii-impregnation', 'In the context, Jesus is talking of literally fleeing to the mountains (Mark 13:14-19; see also Matthew 24:16-21; Zechariah 14:1-5; Revelation 12:6, 14).'))
P('And God is the one who sends him. It does not happen behind God\'s back, and it is not something He only puts up with:')
Q(D('deception', 'i-via-satan', 'In the future, consistent with His righteous and holy ways, the Lord will send "the man of sin" (2 Thessalonians 2:3) whose coming "is according to the working of Satan" '
    '(2 Thessalonians 2:9) so that people will "believe the lie."'))
P('Scripture does not give his name. It says that he ' + sq('was, and is not, and is about to come up out of the abyss', 'Revelation', 17, 8) + ', and it calls him '
  + sq('the son of the destruction', '2 Thessalonians', 2, 3) + ', which is what the Lord called Judas (John 17:12). Darwin once suggested that the man of the sin may be the earlier king of Daniel 8 himself. Since then Darwin has noted that Judas has this title, ' +
  DI('rejecttapes', None, 'although this is not conclusive') + '.')

# ---------------------------------------------------------------------------------------------------------------- V
H('V', 'The Lord Comes For His Own')
how('coming', 'The same day.')
Q(S('1 Thessalonians 4:16-17'))
P('Paul goes on without a break to say what day this is. It is the day of the Lord, which ' + sq('comes as a thief in night', '1 Thessalonians', 5, 2) + ', while they are saying, "Peace and security." '
  'And he says what must come before it. ' + 'Of ' + sq('our gathering together unto him', '2 Thessalonians', 2, 1) + ' he writes that it does not come ' +
  sq('unless the apostasy comes first, and the man of the sin is revealed', '2 Thessalonians', 2, 3) + '. The Statement of Faith puts it this way:')
Q(D('statement', 'viii-the-end', 'The Scriptures indicate that the Lord will return, be revealed (Luke 17:30; Revelation 1:7), and remove those who are faithful to Him at the beginning of the time of wrath and '
    'judgment (1 Thessalonians 4:13-5:3; Luke 21:34-36; Revelation 3:10), which occurs immediately after the man of sin is revealed, at the midpoint of the last seven years '
    '(Daniel 9:27; 2 Thessalonians 2:1-4; Matthew 24:15-44).'))
P('Many teach that He comes for His own before the seven years. Darwin once taught it too, and he threw those tapes away:')
Q(D('rejecttapes', None, 'It has since been learned that a Pre-tribulational Rapture (a Rapture at the very beginning of those last seven years) is contrary to what is revealed in 2 Thessalonians 2:1-4.'))
P('Others put it at the end of the tribulation. But the Lord says that the day He comes for His own is the day the abomination is set up:')
Q(D('blog7', None, '"That day" in Matthew 24:36 refers to the day spoken of in Matthew 24:15, and Jesus marks that day, not only as the beginning of the "great tribulation" (Matthew 24:21), but as the day of His '
    'return (Matthew 24:36-44). Thus, He returns at the beginning of those last 3 1/2 years, which is the beginning of the great tribulation.'))
P('The Lord\'s own words tie the two together in another way, which Claude adds here. When the abomination stands in the holy place, He says, '
  + sq('the one upon the roof, let him not go down to take things out of his house', 'Matthew', 24, 17) + '. And He gives the same command for the day when He is revealed:')
Q(S('Luke 17:28-31'))
P('On the day Lot came out, the fire fell. The Lord told him, ' + sq('I am not able to do anything until you arrive there', 'Genesis', 19, 22) + '. On the day Noah went into the ark, the flood came (Genesis 7:11-13; Luke 17:27). '
  'So it is on this day. His own are taken out of the way, and the wrath begins.')
P('Claude takes Paul the same way where he comforts the Thessalonians in their persecutions. It is righteous with God, he says, '
  + sq('to repay tribulation to those who bring tribulation on you, and to you who suffer tribulation, relief with us, in the revelation of the lord Joshua from heaven', '2 Thessalonians', 1, 6, 7)
  + '. The day that brings relief to His own brings the tribulation on the rest.')
P('It comes as a surprise to everyone, His own included: ' + sq('the hour you do not think, the son of the man comes', 'Matthew', 24, 44) + '. In the parable of the ten virgins all ten are asleep when the cry comes, and the door is '
  'shut on the five who are not ready (Matthew 25:1-13). ' + sq('The one is taken along and the one is left', 'Matthew', 24, 40) + '. And those who are left see Him:')
Q(S('Revelation 1:7'))
Q(D('blog7', None, 'When Christ comes back, very very few will go to be with Him, and the world will see Him, which helps explain the massive amount of believers on the planet immediately after this during the '
    '"great tribulation" (Revelation 7:14).'))
P('The heavens show it. The sun is turned to darkness and the moon to blood ' + sq('before the coming of the great and awesome day of Yehvah', 'Joel', 2, 31) + '. The great and the small hide in the caves and say to '
  'the mountains and the rocks, ' + sq('Fall on us and hide us from the face of the one sitting upon the throne, and from the anger of the lamb! Because the great day of his anger has come, and who is able to stand?',
  'Revelation', 6, 16, 17) + '. His feet stand on the Mount of Olives, the mountain splits, and those in Jerusalem flee through the valley it leaves (Zechariah 14:3-5), so that He comes back to the mountain He went up from '
  '(Acts 1:9-12). Darwin writes,')
Q(D('blog7', None, '1 Thessalonians 4:15-5:3 describes the very beginning of the "Day of the Lord" (1 Thessalonians 5:2), that is, when Christ physically and literally returns to the earth (e.g. Zechariah 14).'))
SUB('A', 'Two Comings')
P('He comes at the middle of the seven years, and He comes again at the end of them. Much confusion on this subject comes from making the two into one:')
Q(D('blog7', None, 'Note: Scripture describes Christ coming at both the beginning of the "great tribulation" (Matthew 24:36-44; Luke 17:24-30; Revelation 6:12-17) and at the end of it (Matthew 24:29; '
    'Revelation 19:11-21). The first coming is in the context of "Peace and safety" (1 Thessalonians 5:3), life as normal (Matthew 24:36-44; Luke 17:24-30). The second coming is in the context of utter chaos and '
    'turmoil (Matthew 24:29; Luke 21:25-27). The first coming comes as an utter surprise to everyone, even believers (Matthew 24:44 "you do not expect"; Luke 21:34-36). The second coming is expected, anticipated '
    '(Matthew 24:32-33), and comes as no surprise to both believers and the world (Mark 13:28-29).'))
table('two', ['', 'At the middle', 'At the end'], [
    ('<b>When</b>', 'The man of the sin is revealed (2 Thessalonians 2:1-3)', '"Immediately after the tribulation" (Matthew 24:29)'),
    ('<b>Who expects Him</b>', 'No one (Matthew 24:36, 44)', 'Those who see "all these things" (Matthew 24:33), and the armies gathered against Him (Revelation 19:19)'),
    ('<b>The world</b>', 'Eating, drinking, marrying (Matthew 24:38), saying, "Peace and security" (1 Thessalonians 5:3)', 'In distress, "men becoming cold from fear" (Luke 21:25-26)'),
    ('<b>His own</b>', 'Taken up to meet Him in the air (1 Thessalonians 4:17)', 'Come with Him from heaven (Revelation 17:14; 19:14)'),
    ('<b>The trumpet</b>', 'When it sounds, the dead in Christ rise (1 Thessalonians 4:16; 1 Corinthians 15:52)', 'When it sounds, His elect are gathered from the four winds (Matthew 24:31)'),
    ('<b>What follows</b>', 'The great tribulation (Matthew 24:21)', 'The thousand years (Revelation 20:4)')])
P('The trumpets are often made into one too. Darwin\'s footnote on the second of them tells the two apart:')
Q(S('Matthew 24:31', keep=['σαλπιγγος (salpingos)']))
P('And neither of them is said to be the seventh trumpet of Revelation, which sounds between them, in the tribulation. Darwin writes that ' +
  DI('murray', 'iv-seventh-trumpet', 'just because a trumpet is mentioned, this does not mandate it is the seventh trumpet of Revelation 11:15-19') + '.')

# ---------------------------------------------------------------------------------------------------------------- VI
H('VI', 'The Last Three And A Half Years')
how('last-half', 'Forty-two months, or 1,260 days (Revelation 11:2-3; 13:5).')
Q(S('Isaiah 13:9-12'))
P('This is the great tribulation, ' + sq('such as has not been from the beginning of the world until the now, no, nor shall ever be', 'Matthew', 24, 21) + '. If God had not cut it short, no one would live through it (Matthew 24:22). '
  'Revelation 6-19 tells it in detail, in three sets of seven. The lamb opens seven seals. The seventh seal brings seven trumpets. After the seventh trumpet come seven bowls, '
  + sq('the last ones, because in them the fury of the God was finished', 'Revelation', 15, 1) + '.')
sevens([
    ('The seven seals', [
        ('A white horse, whose rider goes out overcoming', '6:1-2'), ('Peace taken from the earth', '6:3-4'), ('A quart of wheat for a day\'s wage', '6:5-6'),
        ('Death over a fourth of the earth', '6:7-8'), ('Those slaughtered for the word cry out for vengeance', '6:9-11'), ('An earthquake, the sun black, the great day of His anger', '6:12-17'),
        ('Silence, and seven trumpets given', '8:1-6')]),
    ('The seven trumpets', [
        ('Hail, fire and blood, a third of the earth burned', '8:7'), ('A third of the sea turned to blood', '8:8-9'), ('A third of the waters made bitter', '8:10-11'),
        ('A third of the sun, moon and stars darkened', '8:12'), ('Locusts that torment men five months', '9:1-12'), ('A third of men killed', '9:13-21'),
        ('The kingdom of the world becomes our Lord\'s', '11:15-19')]),
    ('The seven bowls', [
        ('Sores on those with the mark', '16:2'), ('The sea turned to blood, everything in it dead', '16:3'), ('The rivers and springs turned to blood', '16:4-7'), ('The sun scorches men', '16:8-9'),
        ('The beast\'s kingdom darkened', '16:10-11'), ('The Euphrates dried up, the kings gathered', '16:12-16'), ('The greatest earthquake, the cities fall', '16:17-21')])])
P('Darwin puts all of Revelation 6-19 in this half. Asked when in it the first six seals are opened, he answered,')
answer('The six seals are opened at some point near the beginning, because they are in succession; and the seventh seal kicks in the coming of the trumpets (' + r('Revelation', 8, 1) + ').')
P('His note under <a href="#two-comings">Two Comings</a> above ties the sixth seal to the day the Lord comes for His own. (His ' + fnote('Matthew', 24, 30) + ', quoted in <a href="#vii-the-battle-at-the-end-of-the-seven-years">section VII</a>, names it beside the coming at '
  'the end as well. The signs are alike, for the sun is darkened and the stars fall both times: Revelation 6:12-13; Matthew 24:29.) What a seal brings does not have to end when the next one is opened. Under the fifth, those who have been slaughtered are told to rest until '
  'those who are still to be killed have been killed as they were (Revelation 6:11).')
SUB('A', 'The Beast And His Mark')
P('The beast has his authority forty-two months, ' + sq('over every tribe and people and tongue and nation', 'Revelation', 13, 7) + '. A second beast, the false prophet, does great signs before him, has an image made of him, '
  'and has those killed who will not worship it (Revelation 13:11-15; 19:20). Then comes the mark:')
Q(S('Revelation 13:16-18'))
P('No one who takes it can be saved:')
Q(S('Revelation 14:9-11'))
Q(D('laurie', 'ii-a-false-god', 'Moreover, in the future, the antichrist, the son of perdition (2 Thessalonians 2:3-4) and his false prophet (Revelation 13:11-17), and all who worship the beast, will lie beyond the '
    'forgiveness of God as they walk upon the earth (Revelation 13:8; 14:9-11; 17:8; 19:20).'))
P('Some say that he was Nero, and that this is long past. Darwin answers,')
Q(D('hank', None, 'Revelation 19 reveals the Beast\'s demise comes when Christ returns with His army from heaven (see also Daniel 2:44; 2 Thessalonians 2:8).'))
SUB('B', 'The Lie')
P('The world does not follow him against its will. It believes him, because God sends it a deception to believe:')
Q(S('2 Thessalonians 2:9-12', keep=['πέμψει (pempsei)']))
Q(D('adventists', 'ix-false-way', 'The mark of the beast will come with a "strong delusion" (2 Thessalonians 2:11). They will "believe the lie" (2 Thessalonians 2:11). They will all "honestly" believe it '
    '(Revelation 13:3-4). Nonetheless, they will be tormented day and night forever and ever (Revelation 14:9-11).'))
SUB('C', 'Those Who Turn To Christ')
P('Before the Lord is revealed few believe. After it there is ' + sq('a great crowd which no one was able to number, out of every nation and tribes and peoples and tongues', 'Revelation', 7, 9) + ':')
Q(S('Revelation 7:13-14'))
Q(D('believers', 'xiv-what-about-the-future', 'Yet, after He is revealed, we see things drastically change into a massive salvation of men (Revelation 7), which dictates a massive enlightening of men, who "come to '
    'the knowledge of the truth" (1 Timothy 2:4). The Truth (John 14:6) will be revealed to all (Revelation 1:7). Yet, amazingly not all will believe (Revelation 13:8).'))
P('They have come to Christ too late to be taken up at the middle, and they live or die under the beast. Many are killed (Revelation 6:11; 13:15; 20:4). Those who live suffer with the rest of the world. Darwin writes of the '
  'locusts of the fifth trumpet,')
Q(D('macstudybible', 'iii-adds-to-the-word', 'The only ones exempt from being tormented by the dreadful locust are the 144,000. The rest of mankind, which would include believers, are subject to this awful curse of the '
    'wrath of God.'))
SUB('D', 'Israel Turns')
P('The 144,000 are men of Israel, twelve thousand ' + sq('out of every tribe of the sons of Israel', 'Revelation', 7, 4) + ', sealed on their foreheads before the earth is harmed. In this time the hardness is taken from Israel, '
  'and they look on the one they pierced:')
Q(S('Zechariah 12:10'))
P('It is not without loss. In all the land ' + sq('two parts in it shall be cut off, they shall expire, but the third shall be left in it', 'Zechariah', 13, 8) + ', and that third says, '
  + sq('Yehvah is my Gods', 'Zechariah', 13, 9) + '. Darwin writes against a man who says that Israel is the great prostitute of Revelation 17,')
Q(D('hank', 'sdfootnote15', 'By Revelation 17 Israel is depicted as just the opposite, not apostate, but rather saved. See Romans 11:25-27; Zechariah 12:10; Revelation 1:7; 7:4-9; 12:1, 5-6 ("fled"), 13-16; '
    'Zechariah 14:1-5 ("flee").'))
SUB('E', 'The Two Witnesses')
P('For 1,260 days two witnesses prophesy in sackcloth in the city ' + sq('where also their lord was crucified', 'Revelation', 11, 8) + '. Fire from their mouth devours those who would harm them. They shut the heaven so that it does '
  'not rain, turn water to blood, and strike the earth with every plague as often as they want (Revelation 11:3-6). When they have finished, the beast kills them, and those who dwell upon the earth are merry and send each other gifts. '
  'After three and a half days they stand up, and they go up into the heaven while their enemies watch (Revelation 11:7-12). Darwin writes,')
Q(D('breese', 'ii-lies-revelation-21-8-22-15', 'In fact, Revelation 11 explicitly reveals that at least two more prophets are coming and they will prophesy (Revelation 11:3-10).'))
P('Scripture does not name them. Is one of them Elijah? He is still to come (Matthew 17:11), and at his prayer once before it did not rain for ' + sq('three years and six months', 'James', 5, 17) + '. Asked whether he takes Elijah to be one of the two, Darwin answered, "No." '
  'Claude notes that Elijah is sent before the great day of Yehvah comes (Malachi 4:5), and that these two prophesy in it.')
SUB('F', 'Babylon')
P('The great city that rules over the kings of the earth falls in this time (Revelation 17:18). The beast and his ten kings hate her and burn her with fire, ' + sq('For the God gave into their hearts to do his mind',
  'Revelation', 17, 17) + '. Those who grew rich from her stand far off and say, ' + sq('in one hour your judgment has come', 'Revelation', 18, 10) + '. Before it comes, God calls His own out of her: '
  + sq('Come out of her, my people, so that you may not share in her sins, and so that you may not receive of her plagues', 'Revelation', 18, 4) + '.')

# ---------------------------------------------------------------------------------------------------------------- VII
H('VII', 'The Battle At The End Of The Seven Years')
how('battle', 'Scripture does not say. It comes "immediately after the tribulation" (Matthew 24:29).')
P('God gathers the nations for this battle (Joel 3:2; Zephaniah 3:8). He does it by three unclean spirits, which go out to the kings of the whole inhabited world (Revelation 16:13-14) and gather them '
  + sq('to the place which is called in Hebrew Magedon', 'Revelation', 16, 16) + '. They come to fight Christ, and they know that He is coming:')
Q(D('blog7', None, 'In fact, the second coming is so anticipated and known that the Antichrist army is poised and ready for Christ and His army when He comes.'))
P('In heaven a great crowd says that ' + sq('the wedding of the lamb has come', 'Revelation', 19, 7) + '. And the earth sees Him come:')
Q(S('Matthew 24:29-30', keep=['Zechariah 14:6-7 (Jeremiah 31:35)', 'Isaiah 24:17-23', 'Revelation 6:12-17 (note also']))
Q(S('Revelation 19:11-16'))
P('The armies with Him are those He took up three and a half years before, along with the dead in Christ who were raised on that day. Darwin writes of them,')
Q(D('murray', 'iv-seventh-trumpet', ['In Revelation 19 the saints are already with Christ, already separated from the wicked and come back with Christ from heaven as part of His conquering victorious army.',
    'They are not gathered. They are already together with Him.']))
P('He consumes the lawless one ' + sq('with the spirit of his mouth', '2 Thessalonians', 2, 8) + ':')
Q(S('Revelation 19:19-21'))
P('No one helps Him, and He needs no help:')
Q(S('Isaiah 63:3-4'))
P('So the kingdoms of men come to their end. The stone cut out without hands strikes the image on its feet, breaks it in pieces, and becomes a mountain that fills the whole earth (Daniel 2:34-35):')
Q(S('Daniel 2:44'))
P('Zechariah 14 goes through these years from the one coming to the other and on into the kingdom. First the city is taken, the Lord\'s feet stand on the Mount of Olives, and His own flee (Zechariah 14:1-5). Then comes the day '
  + sq('not day and not night', 'Zechariah', 14, 7) + ', and the plague by which the flesh of those who fought against Jerusalem rots while they stand on their feet (Zechariah 14:12-15). And then '
  + sq('Yehvah shall be King over all the earth', 'Zechariah', 14, 9) + ', and those who are left of the nations come up every year to worship Him (Zechariah 14:16). Darwin ties the fleeing to the middle of the seven years, and '
  'verses 3-11 and 16-19 to the reign. Putting the dark day and the plague at this battle is Claude\'s own reading.')

# ---------------------------------------------------------------------------------------------------------------- VIII
H('VIII', 'The Cleanup')
how('cleanup', 'Seventy-five days, counted from the end of the tribulation (Daniel 12:11-12).')
P('The tribulation lasts 1,260 days (Revelation 11:3; 12:6), and the Lord comes immediately after it (Matthew 24:29-30). But Daniel was given two numbers that go further:')
Q(S('Daniel 12:11-12'))
P('Both are counted from the day the abomination is set up, in the middle of the seven years. The first is thirty days more than the 1,260, and the second is forty-five days more than that. Darwin answered about both,')
answer('These days are the 3 1/2 years of tribulation and following')
P('And asked whether the extra days are the time between the battle and the thousand years, he answered, "Yes." So seventy-five days pass after the tribulation, and then the thousand years begin, and happy is the one who reaches that day.')
P('Daniel is not told what is done in those days. Asked whether there is a time of cleanup before the thousand years begin, Darwin answered, "Scripture doesn\'t say." So the name of this section is not from Scripture. '
  'But when the battle is over there is a world to set in order, and Scripture tells of several things that are done, in this order or near it. Whether all of them are finished within the seventy-five days, or some go on into the thousand years, it does not tell.')
P('The beast and the false prophet are already in the lake of fire, alive, and the birds eat the armies (Revelation 19:20-21). Satan is shut away:')
Q(S('Revelation 20:1-3'))
Q(D('churchofchrist', 'viii-lies-about-the-devil', 'Being bound in a bottomless pit (abyss) with the lid shut and sealed renders Satan totally powerless to do anything upon this earth.'))
P('Then those who are still alive on the earth are gathered. The Lord ' + sq('will send his messengers with a trumpet of great sound, and they will gather his elect out of the four winds', 'Matthew', 24, 31)
  + ', and the rest with them:')
Q(S('Matthew 25:31-34'))
P('Those on the left are sent ' + sq('into the eternal fire that was prepared for the Devil and his messengers', 'Matthew', 25, 41) + '. This is a judgment of living people, and it is not the great white throne:')
Q(D('murray', 'iv-seventh-trumpet', 'Those judged there, along with the godly elect, are those left alive on the planet at the end of that time, "When the Son of Man comes in His glory" and sits "on the throne of His glory," '
    'and "all the nations" are "gathered before Him" (Matthew 25:31-32).'))
P('The parable of the weeds ends in the same place:')
Q(S('Matthew 13:41-43', keep=['Daniel 12:2-3', 'This gathering and judgment can be found']))
P('His servants are rewarded then. When He comes in the glory of His Father, ' + sq('he will render to each one according to his deed', 'Matthew', 16, 27) + '. In the parable of the minas the nobleman comes back with his kingdom, and he sets his '
  'faithful slaves over cities (Luke 19:12-19). Whether all of them are rewarded at one time Scripture does not say. The Lord also promises that some will be repaid ' + sq('in the resurrection of the righteous', 'Luke', 14, 14)
  + ', and the dead in Christ rise at the middle of the seven years.')
P('Israel is brought home and made clean, and the names of the idols are cut off from the land (Zechariah 13:1-2):')
Q(S('Ezekiel 36:24-25'))
P('Those who were beheaded for the testimony of Joshua and would not worship the beast are raised (Revelation 20:4). The dead in Christ were raised three and a half years before (1 Thessalonians 4:16). John calls the whole of it '
  + sq('the first resurrection', 'Revelation', 20, 5) + '. That it comes in more than one part is Claude\'s own reading of the two passages together.')
SUB('A', 'New Heavens And A New Earth')
P('By this time the earth is not the earth that anyone knew. A third of it has been burned, and all the green grass with it (Revelation 8:7). The sea has become blood and everything in it has died, and the rivers and the springs have become blood too '
  '(Revelation 16:3-4). At the last bowl ' + sq('every island fled, and mountains were not found', 'Revelation', 16, 20) + '. Isaiah says that Yehvah ' + sq('distorts its face', 'Isaiah', 24, 1) + ', and further on,')
Q(S('Isaiah 24:19-20'))
P('The heavens are broken along with it. The stars fall (Matthew 24:29), and the heaven departs like a book that is rolled up (Revelation 6:14; see also Isaiah 34:4). Then God makes both of them new:')
Q(S('Isaiah 65:17-25'))
P('Of the time when the thousand years begin Darwin answered,')
answer('There is a new heaven and new earth at that time, ' + r('Isaiah', 65, 17, 'Isaiah 65:17-20') + '.')
P('So this is the earth of the thousand years, and not yet eternity. Men still die on it, and a sinner a hundred years old is accursed (Isaiah 65:20). The prophets tell much about it. Yehvah makes the wilderness of Zion ' + sq('like Eden', 'Isaiah', 51, 3)
  + '. The dry land blossoms (Isaiah 35:1-2), the land around Jerusalem becomes a plain (Zechariah 14:10), a river goes out from the temple and heals the waters it comes to (Ezekiel 47:1-12), and '
  + sq('the light of the moon will be like the light of the sun', 'Isaiah', 30, 26) + '.')
P('After the thousand years there is another new heaven and another new earth, when everything has been burned up. <a href="#xii-eternity">Section XII</a> sets the two side by side.')

# ---------------------------------------------------------------------------------------------------------------- IX
H('IX', 'The Thousand Years')
how('thousand-years', 'A thousand years. Revelation 20 says it six times.')
Q(S('Revelation 20:4-6'))
P('Many who call themselves Christians do not believe it, or say that it does not matter. It is a literal thousand years, and it is on this earth:')
Q(D('hagee', 'ii-the-future', 'It has been made very clear in the Bible! It is not unclear. There will be "a literal thousand-year reign of Christ on earth." It is only unclear if you do not believe the Revelation of Jesus Christ '
    '(Revelation 1:1, see also Zechariah 14:3-11, 16-19).'))
P('The Son sits where His father David sat:')
Q(S('Luke 1:32-33', keep=['Daniel 2:44; 4:3']))
P('Those who overcame rule with Him (Revelation 2:26-27; 5:10), and the twelve sit on twelve thrones judging the twelve tribes of Israel (Matthew 19:28). Israel serves ' + sq('Yehvah their Gods, and David their king, whom I will raise up for them',
  'Jeremiah', 30, 9)[:-1] + '; see also Ezekiel 37:24-25). The nations come up to Jerusalem to be taught, and there is no war:')
Q(S('Isaiah 2:2-4'))
P('There is peace among the animals too:')
Q(S('Isaiah 11:6-9'))
Q(D('earlychurchfathers', 'i-clement', 'The Lord does not appoint such peace and harmony until He returns (Isaiah 11:1-9; 65:25).'))
P('There is a temple in those days, with priests and sacrifices, and Ezekiel was shown it down to the measurements (Ezekiel 40-48). Darwin explains how we know when it is:')
Q(D('hell2', 'ii-temple-shame-service', 'The time in which Ezekiel speaks is the 1000 year reign of Christ (Revelation 20). This is evident by the slaying of the burnt offering (Ezekiel 44:11), in which such death will not exist in the '
    'eternal state (Revelation 22:1-4). There is also no temple in the eternal state (Revelation 21:22), nor any sea (Revelation 21:1). But there is a sea in the Ezekiel context.'))
Q(D('statement', 'iii-controversial-issues', 'We believe during the 1000 year reign of Christ on earth (Revelation 20), God will bring back from the dead evil Levites of the past to serve in His temple (Ezekiel 44:10-14).'))
P('From Sabbath to Sabbath all flesh comes there to worship, and they go out and look on the bodies of those who transgressed against Him:')
Q(S('Isaiah 66:22-24', keep=['Joshua uses these words of Gehenna']))
P('Darwin quotes this passage to show that the Sabbath ' + DI('sabbath', None, 'still has its place in the future') + ', and he puts Ezekiel 44-46 beside it. That these are the new heavens and the new earth of the thousand years, and not the ones '
  'that come after, is Claude\'s own reading. There are priests and Levites here, new moons and Sabbaths (Isaiah 66:21-23).')
P('This is not yet eternity. Those who have been raised ' + sq('neither marry nor are given in marriage', 'Luke', 20, 35) + '. But those left alive from the tribulation (Zechariah 13:8-9; 14:16) marry (Ezekiel 44:22), have children (Ezekiel 47:22), '
  'grow old (Zechariah 8:4) and die, though the one who dies at a hundred dies young (Isaiah 65:20). There is still sin, and there is punishment for it: a nation that will not come up to worship gets no rain '
  '(Zechariah 14:17-19). Christ ' + sq('must reign until he puts all the enemies under his feet', '1 Corinthians', 15, 25) + ', and the last of them is death.')

# ---------------------------------------------------------------------------------------------------------------- X
H('X', 'The Final Battle')
how('final-battle', 'Satan is loose "a little time" (Revelation 20:3), and Scripture does not say how long that is. After the battle weapons are burned for seven years (Ezekiel 39:9).')
Q(S('Revelation 20:7-10'))
P('After a thousand years under the best King there could be, with no devil to blame, men without number follow Satan when he is let loose. There is no real fight. Fire comes down and devours them. And the beast and the false prophet are still in the '
  'lake of fire, where they were thrown alive a thousand years before. They have not been burned up, and they never will be. In the words of the Statement of Faith,')
Q(D('statement', 'viii-the-end', 'After a thousand year reign on the earth, a rebellion will break out against Christ, the then ruling King, but the rebels will not prevail (Revelation 20:7-10).'))
P('John calls those nations ' + sq('the Gog and the Magog', 'Revelation', 20, 8) + ', and Ezekiel 38 and 39 are a prophecy against ' + sq('Gog, of the land of Magog', 'Ezekiel', 38, 2) + '. Asked whether these two chapters belong at the end of the '
  'seven years or after the thousand, Darwin answered that they are after the thousand. Of the burying of the dead in Ezekiel 39 he said that it "appears to be after the thousand years, because of the context of Gog and Magog," '
  'and he named Ezekiel 38 and Revelation 20:8. So Ezekiel tells more of this same battle.')
P('What he tells fits this time, and not the end of the seven years. Gog comes against a people already ' + sq('gathered from many peoples', 'Ezekiel', 38, 8) + '. They are at rest in open villages, ' + sq('all of them dwelling without walls', 'Ezekiel', 38, 11)
  + ', and that is how Israel lives in the thousand years (Ezekiel 34:28; Zechariah 2:4-5; 14:11). It is God who brings Gog against them, ' + sq('so that the nations may know me', 'Ezekiel', 38, 16) + '. And God rains fire and brimstone on him and on all who are with him (Ezekiel 38:22). '
  'This comparison is Claude\'s own.')
P('So there are two battles, with a thousand years between them:')
table('two', ['', 'At the end of the seven years', 'After the thousand years'], [
    ('<b>Who gathers them</b>', 'God, by three unclean spirits (Zephaniah 3:8; Revelation 16:13-16)', 'God, by Satan (Ezekiel 38:4; 39:2; Revelation 20:7-8)'),
    ('<b>Who comes</b>', 'The beast and the kings of the earth with their armies (Revelation 19:19)', 'Gog and the many peoples with him, as the sand of the sea (Ezekiel 38:2-6; Revelation 20:8)'),
    ('<b>Israel</b>', 'In "the time of Jacob\'s distress," and saved out of it (Jeremiah 30:7)', 'Dwelling securely, without walls (Ezekiel 38:8, 11)'),
    ('<b>How they fall</b>', 'By the sword that comes out of the Lord\'s mouth (Revelation 19:21)', 'By fire from God out of heaven (Ezekiel 38:22; Revelation 20:9)'),
    ('<b>Into the lake of fire</b>', 'The beast and the false prophet (Revelation 19:20)', 'Satan (Revelation 20:10)'),
    ('<b>What follows</b>', 'Satan is bound, and the thousand years begin (Revelation 20:1-4)', 'The land is cleansed (Ezekiel 39:12), and the earth and the heaven flee away (Revelation 20:11)')])
P('At both of them the birds are called to eat the slain (Revelation 19:17-18; Ezekiel 39:17-20). That does not make them one battle.')
SUB('A', 'The Land Cleansed')
P('When Gog has fallen his weapons and his dead lie all over the land:')
Q(S('Ezekiel 39:9-12'))
P('The fire that devours them leaves bodies to bury. It was the same with Nadab and Abihu. Fire from Yehvah ' + sq('consumed them and they died before Yehvah', 'Leviticus', 10, 2) + ', and their bodies were carried out of the camp in their tunics (Leviticus 10:4-5).')
P('If the weapons are burned for seven years after this battle, then the earth stands for at least seven years more before it is burned up itself. And what Ezekiel tells last, that God brings Israel back out of the lands of their enemies (Ezekiel 39:25-29), happens long before Gog comes, '
  'for he finds them already gathered (Ezekiel 38:8, 12). Both of these steps are Claude\'s own reading.')

# ---------------------------------------------------------------------------------------------------------------- XI
H('XI', 'The Burning, And The Great White Throne')
how('throne', 'Scripture does not say.')
Q(S('2 Peter 3:10'))
P('Peter says that this happens in the day of the Lord, which comes as a thief. Claude\'s own reading is that the day begins as a thief at the middle of the seven years (1 Thessalonians 5:2), and that the heavens pass away at its other end, after the thousand years. '
  'Darwin uses the name for both. He writes that the great tribulation is the day of the Lord (' + cite('blog7', None, 'Jesus is describing the "great tribulation" which equals the "Day of the Lord"') + '), and his ' + fnote('Luke', 12, 49)
  + ' gives this passage for the day of the Lord. '
  'Two verses before, Peter writes that ' + sq('one day with lord is as a thousand years', '2 Peter', 3, 8) + '. However that is, the Statement of Faith and Revelation 20 both put the burning here:')
Q(D('statement', 'viii-the-end', 'After this, the Lord will burn up the entire universe (2 Peter 3:7,10) and execute a final judgment on mankind (Revelation 20:11-15; 21:1).'))
Q(S('Revelation 20:11-15'))
P('This is more than the breaking of the earth in the tribulation. Then the mountains were not found (Revelation 16:20). Now no place is found for the earth and the heaven themselves. The Douay-Rheims, a Catholic Bible, has a note on Revelation 21:1 '
  'that they are gone by "being changed, not as to their substance, but in their qualities," and Darwin answers,')
Q(D('drb', None, ['The Bible says “gone.” The footnote says “changed.”', 'There “was no place found for them.” In other words, they were “gone.” They no longer exist. See 2 Peter 3:10-13.']))
P('Do not confuse this throne with the one in ' + r('Matthew', 25) + ':')
Q(D('harrybethel', 'iii-miscellaneous', 'The great white throne judgment happens after the 1000 years of Christ\'s reign on the earth. See Revelation 20:1-11. The judgment found in Matthew 25:31-46 takes place at the beginning of the 1000 years, '
    '"When the Son of Man comes in His glory" (Matthew 25:31), which is "Immediately after the tribulation" (Matthew 24:29).'))
P('There the living nations are judged. Here it is ' + sq('the dead, the great and the small', 'Revelation', 20, 12) + ', all who did not live again when the thousand years began (Revelation 20:5). The Lord spoke of both resurrections together, and Revelation 20 shows that a thousand years lie between them:')
Q(S('John 5:28-29'))

# ---------------------------------------------------------------------------------------------------------------- XII
H('XII', 'Eternity')
how('eternity', 'It has no end.')
Q(S('Revelation 21:1-4'))
Q(D('statement', 'viii-the-end', 'He will then make a new universe and a new earth (in perfection) where righteousness and holiness reigns, and all those of all the ages who walked with God will forever enjoy His presence and blessing '
    '(Psalm 16:11; 2 Peter 3:13; Revelation 21, 22).'))
P('This comes last of all. Against the Adventists, who have the city come down before Satan\'s last rebellion, Darwin writes that ' +
  DI('adventists', 'vii-false-prophecy', 'the Holy City does not descend until after Satan\'s final rebellion and after the unrighteous dead are resurrected (Revelation 20:7-21:1)') + '.')
P('The holy city is the wife of the lamb (Revelation 21:9-10), as Darwin points out:')
Q(D('polygamy', 'v-polygamy-today', 'Indeed, the assembly of believers is depicted as His wife (Ephesians 5:25-32; Revelation 19:7-8), but so is the Holy City, the New Jerusalem that comes down out of heaven (Revelation 21:9-27).'))
P('There is no temple in her, for God and the lamb are her temple (Revelation 21:22). There is no night and no curse. When all things have been subjected to the Son, He hands the kingdom to the Father, ' +
  sq('so that the God may be all things in all', '1 Corinthians', 15, 28) + '. And His servants reign without end:')
Q(S('Revelation 22:3-5'))
P('The lake of fire has no end either. Some teach that it is put out when the new heavens and the new earth are made. Darwin answers them,')
Q(D('blog', None, 'Scripture never says it will be quenched. It says just the opposite. Jesus said of hell (the lake of fire) "where the fire is not quenched" (e.g. Mark 9:44; etc.). The Bible even mentions the lake of fire after the creation of the '
    'new heavens and the new earth, after saying "There shall be no more death" (Revelation 21:4). It reveals the "unbelieving" etc. are in that context yet in the lake of fire. See Revelation 21:8.'))
Q(D('hell', 'i-the-place', 'Hell is the place where the vessels of wrath (Romans 9:22) will be on display before all of mankind (Isaiah 66:24) and before the holy angels and the Lord Himself (Revelation 14:10). It is where Christ will show His '
    'wrath and make His power known for all eternity (Romans 9:22; Revelation 20:10).'))
SUB('A', 'New Heavens And A New Earth, Twice')
P('The new heavens and the new earth in Isaiah 65 and the ones that John saw are not the same. The first come after the tribulation, when the earth has been broken until no one would know it. The second come after the thousand years, when everything has been burned up:')
table('two', ['', 'For the thousand years', 'For eternity'], [
    ('<b>When</b>', 'After the tribulation, when "the former troubles are forgotten" (Isaiah 65:16-17)', 'After the thousand years, the last rebellion and the great white throne (Revelation 20:7-21:1)'),
    ('<b>What went before</b>', 'The earth broken, split apart and shaken (Isaiah 24:19-20)', 'The heavens and the earth burned up (2 Peter 3:10), and no place found for them (Revelation 20:11)'),
    ('<b>Death</b>', 'Men still die (Isaiah 65:20)', '"The death will be no more" (Revelation 21:4)'),
    ('<b>The sea</b>', 'It is there, with very many fish (Ezekiel 47:8-10)', '"The sea is no more" (Revelation 21:1)'),
    ('<b>The temple</b>', 'It stands, and sacrifices are offered in it (Ezekiel 43:18-27)', 'There is none (Revelation 21:22)'),
    ('<b>Sun and moon</b>', 'The moon shines like the sun, and the sun seven times as bright (Isaiah 30:26)', 'The city has no need of them, and there is no night (Revelation 21:23, 25)'),
    ('<b>Jerusalem</b>', 'Her people are a joy, and no weeping is heard in her (Isaiah 65:18-19)', 'She comes down out of the heaven from God (Revelation 21:2)')])

# ---------------------------------------------------------------------------------------------------------------- XIII
H('XIII', 'What We Are Not Told')
Q('<ul>' + ''.join(f'<li>{x}</li>' for x in (
    'The day and the hour (Matthew 24:36; Mark 13:32).',
    'Whether the seven years have begun.',
    'What holds the man of sin back, though the Thessalonians knew (2 Thessalonians 2:5-6).',
    'His name. Scripture gives its number, six hundred sixty-six, and says, ' + sq('He who has understanding, let him calculate the number of the beast', 'Revelation', 13, 18) + '. Darwin adds, ' +
    DI('hank', None, 'Who gives understanding? God (Job 38:36)') + '.',
    'What the seven thunders said, which John was told not to write (Revelation 10:4).',
    'Who the two witnesses are (Revelation 11:3).',
    'What happens on the 1,290th day (Daniel 12:11), and how much of what follows the battle is done before the thousand years begin.',
    'How long Satan is loose at the end (Revelation 20:3), and how long the earth stands after that.')) + '</ul>')
P('Daniel himself did not understand all that he wrote down, and he was told, ' + sq('the words are shut up and sealed till the time of the end', 'Daniel', 12, 9) + ', and that when the time comes '
  + sq('those who understand shall understand', 'Daniel', 12, 10) + '. Until then, "The secret things are Yehvah our Gods\', and the uncovered things are ours and our sons forever to do all the words of this law" (' + r('Deuteronomy', 29, 29) + ').')

# ---------------------------------------------------------------------------------------------------------------- XIV
H('XIV', 'Be Ready')
P('God did not tell us these things so that we would have a chart. He told us so that we would live as people who know what is coming:')
Q(S('Luke 21:34-36'))
P('Do not look forward to that day if you are not right with God. ' + sq('Woe to you who desire the day of Yehvah! Why would you have the day of Yehvah? It is darkness, and not light', 'Amos', 5, 18) + '. Most who call themselves Christians will be left, like the five '
  'virgins who came to a door already shut and heard, ' + sq('Truly I say to you, I do not know you', 'Matthew', 25, 12)[:-1] + '; see also Matthew 7:21-23). See ' + A('savednot', 'You Think You\'re Saved, But You\'re Not!') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?'))
P('His own do not know the hour either. But they are awake when He comes (Luke 12:37-40), and so that day is no thief to them:')
Q(S('1 Thessalonians 5:4-10'))
P('And Peter, having told how the heavens and the earth will burn, asks what kind of people that ought to make us:')
Q(S('2 Peter 3:11-13'))
P(sq('Amen. Yes, come, lord Joshua!', 'Revelation', 22, 20))

# ---------------------------------------------------------------------------------------------------------------- XV
H('XV', 'The Passages On Each Part')
P('These lists try to hold every passage of Scripture on each part, except that the many places which only mention eternal life or eternal fire in passing are not all here. '
  'A passage that speaks of more than one part is in more than one list. The prophets often speak of a judgment that was near to them and of the last day in the same words, so some passages have had one fulfillment '
  'already. Scripture does not always say which part a passage belongs to, and where it doesn\'t, the placing is Claude\'s and open to correction.')
DARWIN = {
    'before': [cite('believers', 'ix-from-babylon-to-king-herod-luke-1-5'), cite('believers', 'xiv-what-about-the-future'), cite('twovirginbirths')],
    'first-half': [cite('HebrewInsightsFromRevelation', 'ii-speculation-not-insight')],
    'middle': [cite('deception', 'i-via-satan'), cite('murray', 'iii-impregnation'), cite('westminster', 'xiii-false-antichrist')],
    'coming': [cite('statement', 'viii-the-end'), cite('blog7', None, 'Periodically, we are asked about the "Rapture" and the end times.'), cite('rejecttapes'), cite('rockwood', None, '7. The Rapture')],
    'last-half': [cite('archivedblog', None, 'What Jesus addresses in Matthew 24:15-51 is the time of the "great tribulation"'), cite('hank', None, "XV. Hank's 144,000"), cite('breese', 'ii-lies-revelation-21-8-22-15'), cite('believers', 'xiv-what-about-the-future'), cite('adventists', 'viii-false-mark')],
    'battle': [cite('murray', 'iv-seventh-trumpet'), cite('statement', 'viii-the-end')],
    'cleanup': [cite('murray', 'iv-seventh-trumpet'), cite('harrybethel', 'iii-miscellaneous')],
    'thousand-years': [cite('hagee', 'ii-the-future'), cite('hell2', 'ii-temple-shame-service'), cite('churchofchrist', 'vii-according-to-coc-don-t-believe-the-word'), cite('adventists', 'vii-false-prophecy')],
    'final-battle': [cite('statement', 'viii-the-end'), cite('adventists', 'vii-false-prophecy')],
    'throne': [cite('statement', 'vi-judgment'), cite('harrybethel', 'iii-miscellaneous')],
    'eternity': [cite('hell', 'i-the-place'), cite('polygamy', 'v-polygamy-today'), cite('statement', 'viii-the-end')]}
for key, heading, rows in LISTS:
    Q(f'<h3 id="passages-{key}" class="sub">{heading}</h3>')
    Q('<ul class="places">' + ''.join(f'<li><b>{what}</b> {refs(where)}</li>' for what, where in rows) + '</ul>')
    P('Darwin Fish on this: ' + '; '.join(DARWIN[key]) + '.')

# ---------------------------------------------------------------------------------------------------------------- the page
STYLE = '''<style>
.art h1.book,.art p.sub,.art .body .sec,.how{text-wrap:balance}.how a:last-child{white-space:nowrap}
.how,.sevens,.places,.places+p{-webkit-hyphens:manual;hyphens:manual}.places+p{text-align:left}
.how{font-family:var(--ui);color:var(--mute);text-align:center;margin-top:-6px}
.sw{display:inline-block;width:12px;height:12px;margin-right:8px;background:var(--c)}.sw.ho{background:none;border:1.5px solid var(--c)}.sw.ln{width:2px;height:16px;background:var(--ink);vertical-align:-3px}
.sevens{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:18px 0;text-align:left}
.sevens>div{background:var(--paper);border-radius:var(--r);padding:12px 14px;font-size:16px;line-height:1.4}
.sevens .t{font:600 16px var(--ui);margin:0 0 6px;text-align:center}.sevens ol{margin:0;padding-left:20px}.sevens li{margin:0 0 6px}.sevens a,.places a{white-space:nowrap}
@media(max-width:699px){.sevens{grid-template-columns:1fr}}
@media(min-width:700px){.art .body table a{white-space:nowrap}}
.art .body table.lengths,.art .body table.two{display:table;width:100%;font-size:16px;margin:16px 0}
.art .body table.two td:first-child{width:17%}
.places{padding-left:20px}.places li{margin:0 0 9px;font-size:16px;line-height:1.5;text-align:left}
</style>'''
common.write(SLUG, 'The Timeline Of The End', f"by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish · {UPDATED}",
             'The Timeline Of The End',
             "Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, otherwise Claude's rendering; "
             'a footnote is kept only where it bears on the point.', sub='What Must Come To Pass, In Order', head=timeline.HEAD + '\n' + STYLE)
p = f'{common.ROOT}/claude/{SLUG}/index.html'
s = common.whole_range(bclib.linkify(open(p, encoding='utf-8').read()))
import addresses
s = addresses.fix(s)
open(p, 'w', encoding='utf-8').write(s)
