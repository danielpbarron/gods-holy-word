# The first article on what has changed: December 26, 2026, to January 2, 2027 (see changeslib.py and tools/changes.py)
import glob
from changeslib import *
import changeslib as C
begin('2027-01-02')

P('This is the first of these articles. It tells what has changed on this website and in the translation from December 26, 2026, to January 2, 2027. From now on one is written when there is enough to tell, and it comes out on a Saturday, when the sun sets in Jerusalem.')

H('I', "Darwin's Books")
P(f'''Darwin corrected his translation. In his 18 books {count('verses', True)} verses have other words than before, and in {count('small', True)} more only a comma, an apostrophe, or a space changed. He was given lists of places where a word of the Hebrew or the Greek had no English word, or where a number or a name did not agree with the original, and he answered what each should say. Every word that changed in his books was changed at his word.''')
P('Many of these verses only had a word or a name misspelled, or the same word printed twice. In others a word had been left out:')
was_now(('Genesis 3:2', 'From the trees of the garden', 'From the fruit of the trees of the garden'),
        ('Mark 12:27', 'God is not of the dead, but of the living', 'God is not of the dead, but God of the living'),
        ('Judges 1:6', 'they pursued after him', 'they pursued after him and seized him'),
        ('Acts 7:4', 'with the death his father', 'after the death of his father'))
P('The last sentence of Genesis 39:20 was missing altogether: "<b>And he was there in the prison house.</b>" In others the number was not the one in the Hebrew:')
was_now(('1 Kings 9:10', 'at the end of ten years', 'at the end of twenty years'),
        ('2 Kings 6:25', "a donkey's head was at eight silver", "a donkey's head was at eighty silver"),
        ('2 Kings 17:6', 'In the tenth year of Hoshea', 'In the ninth year of Hoshea'),
        ('Exodus 37:25', 'a cubit its height', 'two cubits its height'))
P('And some now tell of another person, or another direction:')
was_now(('1 Samuel 12:6', 'who brought up our fathers', 'who brought up your fathers'),
        ('2 Samuel 4:11', 'killed Man of Shame in his house', 'killed a righteous man in his house'),
        ('Joshua 1:17', 'just as we listened to him', 'so we will listen to you'),
        ('John 7:8', 'You go down to this feast', 'You go up to this feast'),
        ('Acts 16:19', 'seizing the Paul and the Barnabus', 'seizing the Paul and the Silas'))
P('In Genesis 42:30 Joseph\'s brothers now say, "<b>The man who is lords of the land spoke with us harshly</b>." The Hebrew has "lords" there, though it speaks of one man, and a new footnote says so. In several verses "lord" now has a small letter because it is said to a man (Genesis 31:35), or a capital letter because it is said to God (Joshua 7:7).')
P(f"Of his footnotes, {count('notes', True)} were changed, added, or taken out. Most of the changes are to spelling, references, and spaces. The years of the kings are now counted as 429 and not 427, so the years that he counts before Christ, from the creation to the birth of Moses, are two years earlier than they were. By his count the creation was in the year 4260 BCL, \"years Before Christ, that is, Lunar years\" ({L('genesis/5/#5~fn', 'his footnote')} for Genesis 5:5), the Flood was in 2604 BCL ({L('genesis/7/#11~fn', 'his footnote')} for Genesis 7:11), and Moses was born in 1542 BCL ({L('exodus/2/#2~fn', 'his footnote')} for Exodus 2:2).")
P('<a href="#v-every-changed-verse-in-darwin-s-books">Every changed verse in his books</a> is listed at the end of this article.')

H('II', "Claude's Books")
top = most(False, 4)
P(f"The other 48 books are Claude's. They were read again beside the Hebrew, the Aramaic, and the Greek, and beside what Darwin has written, and {count('verses', False)} of their verses have other words than before. The most are in {top[0][0]} ({top[0][1]}), {top[1][0]} ({top[1][1]}), {top[2][0]} ({top[2][1]}), and {top[3][0]} ({top[3][1]}).")
P('Some now stand closer to the original:')
was_now(('James 2:14', 'Is the faith able to save him?', 'The faith is not able to save him, is it?'),
        ('Philippians 2:10', 'at the name of Joshua every knee should bow', 'in the name of Joshua every knee should bow'),
        ('Revelation 20:10', 'tormented day and night forever and ever', 'tormented day and night unto the ages of the ages'))
P('Where Darwin has worded a verse himself, in a footnote or in an article, it now has his words:')
was_now(('Psalms 14:1', 'There is no Gods', 'There are no Gods'),
        ('1 Timothy 3:2', 'a man of one woman', 'a one-woman man'),
        ('1 Timothy 6:10', 'the love of money', 'the love of silver'))
P('And where his own books have a word for the same Hebrew or Greek, Claude\'s books now have that word too, such as "<b>fury</b>" (Psalms 38:1), "<b>integrity</b>" (Job 1:1), and "<b>consuming fire</b>" (Isaiah 33:14). Where the plural "my Lords" stands with a singular verb, a "he" now stands between them, as Darwin asked: "<b>My Lords, he laughs at him</b>" (Psalms 37:13).')
P('Darwin has also begun to go over verses of these books himself. A verse that he has edited or approved counts as his translation, and its number stands in a blue box. So far there are two: Psalms 102:14 and 1 Timothy 2:5.')

H('III', 'New On This Website')
Q('<ul>' + ''.join(f'<li><b>{a}.</b> {b}</li>' for a, b in [
  ('RSS', f"This website has {L('about/#rss', 'an RSS file')} now, for those who use a feed reader. These articles are in it. Each new article of Darwin's will be in it too, and so will each article of Claude's, once Daniel and Darwin have both checked and edited it."),
  ('Room to read', 'The bars at the top leave the screen as you read on, and the row of icons comes back when you scroll up. In the header, the open book goes to the books, the newspaper to the articles, and the i in a circle to the page about this site.'),
  ('Search inside the page', 'The magnifying glass above a title marks the places on that page that have your words, in the footnotes too. The Search button beside it looks through the whole website.'),
  ('Search in one book or chapter', f'''Type the place with the words, such as "{L('search/?q=faith+in+hebrews', 'faith in Hebrews')}" or "{L('search/?q=faith+in+hebrews+11', 'faith in Hebrews 11')}".'''),
  ('My Notes', f"On the {L('home/', 'home page')}, your highlights, notes, and bookmarks can be kept in named groups. A group can be turned on or off, and it can be shared by a link or as a file. What you delete can be put back for 30 days. A passage that you name in a note becomes a link."),
  ('Hebrew and Greek', 'When you tap a word with the Hebrew or the Greek beside the English, its partner lights up. In thousands of verses a word lit up the wrong one, and those have been corrected.'),
  ('The tract', f"It can be had in {len(next(os.walk(common.ROOT + '/tract'))[1])} designs, each with a code to keep on your phone. For {len(glob.glob(common.ROOT + '/tract/*/IMG_*.pvt.zip'))} of them there is also {L('tracts/#live', 'a live version for iPhone')}, in which the picture around the code moves. {L('tracts/', 'See them all')}."),
  ('Pictures with links', 'When you send someone a link to a chapter, its picture is a Bible open to that chapter. The picture of an article is the front page of a newspaper.'),
  ('Recordings', "Where an article quotes a recording, the play button now stands before the quote, and the clip begins early enough to hear what it was about."),
  ('The look', "The text of the chapters and the articles has straight edges on both sides, and the website has a new icon, with God's bow in rings."),
  ('Thank you', f"{L('thanks/', 'A page of thanks')} names the people who suggested the features of this site."),
]) + '</ul>')

H('IV', 'Articles')
P(f"Three articles by Claude are new: {L('claude/swindoll/', 'The False Teaching Of Chuck Swindoll')}, {L('claude/tbn/', 'The False Teaching Of TBN')}, and {L('claude/cbn/', 'The False Teaching Of CBN')}.")
P(f"On December 27 Claude's articles were taken off the {L('atc/articles/', 'Articles page')}, until Daniel had checked every quotation in them against its source. By the end of the next day all 38 were back.")
article_now('atc/heisholygods', 'For a singular context, see Judges 3:25', 'For a singular context, see Genesis 40:1; Judges 3:25')
article_now('atc/heisholygods', 'Jerusalem Is God. The Seven Spirits Are God.', 'The Seven Spirits Are God. Jerusalem Is God.')
P('Darwin changed three of his own articles:')
Q('<ul>' + ''.join(f'<li>{x}</li>' for x in (
  f"{L('atc/believers/', 'Believers Of The Past')}: {article_now('atc/believers', 'Scripture records only a few for a period of about 400 years (Galatians 3:17)', 'Scripture records only a few')}.",
  f"{L('atc/heisholygods/', 'He Is Holy Gods')}: Genesis 40:1 is added to the verses in which the Hebrew says \"their lords\" of one man, and \"The Seven Spirits Are God\" now comes before \"Jerusalem Is God.\"",
  f"{L('atc/movieexodus/', 'Exodus: Gods and Kings (The Movie)')}: he took out the comparison that began, {article_gone('atc/movieexodus', 'Moses comes to Pharaoh by himself and warns him the firstborn are going to be killed.')}",
)) + '</ul>')
all_told('atc/believers', 'atc/heisholygods', 'atc/movieexodus')

H('V', "Every Changed Verse In Darwin's Books")
P('These are the verses that have other words than before.')
every_verse(True)

finish('What Has Changed', f"Darwin corrected {count('verses', True)} verses of his books and changed three of his articles, {count('verses', False)} verses of Claude's books have other words than before, and the website has an RSS file, search inside the page, and groups in My Notes.")
