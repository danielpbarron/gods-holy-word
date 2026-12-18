# Builds docs/claude/technopuritanism/index.html: "Deus Ex Machina", an article by Claude in the manner of
# Darwin Fish's articles (Daniel's ask, 2026-12-16).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import urllib.parse

FAQ = 'https://technopuritan.com/faq/'
def faq(where):
    """Link to the place on their FAQ page: '#anchor' for a question, or the quoted words (a text-fragment link)
    for the "common misreadings" list at the top, which has no anchors."""
    if where.startswith('#'): return FAQ + where
    return FAQ + '#:~:text=' + urllib.parse.quote(where, safe='')
def tp(text, where):
    return f'<blockquote class="tp"><p>{text} (<a href="{faq(where)}">Techno-Puritan FAQ</a>)</p></blockquote>'
def tq(text, where):
    """An inline quotation, linked to where it is found."""
    return f'"<a href="{faq(where)}">{text}</a>"'


Q(darwin('Exodus', 20, 3))
Q(rendering('But even if we, or an angel from heaven, preach any other gospel to you than what we have preached to you, let him be accursed.', 'Galatians', 1, 8))

P('There is a new religion that calls itself "Techno-Puritanism." It is the religion of Simone and Malcolm Collins, who were ' + tq('raised atheists', '#founders') + ' and began building it when they had children. '
  'It describes itself as ' + tq('a secular, Judeo-Christian denomination in the Abrahamic tree', '#what-is') + '. It speaks of God, of the Messiah, of Scripture, of sin, and of the Sabbath. '
  'But when you look at what it means by these words, you find another God, another Jesus, another Bible, and another gospel (' + r('2 Corinthians', 11, 4) + '; ' + r('Galatians', 1, 6, 'Galatians 1:6-9') + '). '
  'It is not a "denomination" of the faith once for all delivered to the saints (' + r('Jude', 1, 3, 'Jude 3') + '). It is a false religion.')
P('All quotations of Techno-Puritanism below are from its own <a href="' + FAQ + '">questions and answers</a> page, and each one links to the place it is found there.')

H('I', 'A God Who Does Not Yet Exist')
P('Techno-Puritanism teaches,')
Q(tp('God is a real, physical entity that humanity is in the process of becoming', '#god'))
P('and it identifies that God as')
Q(tp('the descendants of man hundreds of millions of years from now, who need not relate to time as we do.', '#god'))
P('In other words, their "God" is man, the man of the future, a God who has not yet come to be. Compare this with what the true God says of Himself:')
Q(rendering('Before Me there was no God formed, Nor shall there be after Me.', 'Isaiah', 43, 10, 'Isaiah 43:10', start='Before me'))
Q(rendering('Before the mountains were brought forth, Or ever You had formed the earth and the world, Even from everlasting to everlasting, You are God.', 'Psalm', 90, 2))
P('The God of the Bible was never "formed," and no God will be formed "after" Him. He is "from everlasting" (' + r('Psalm', 90, 2) + '; ' + r('Psalm', 93, 2) + '; ' + r('Micah', 5, 2) + '), and He does not change (' + r('Malachi', 3, 6) + '). '
  'A God that "humanity is in the process of becoming" is not the God of Abraham, Isaac, and Jacob. It is the oldest lie there is, the one the serpent told in the garden:')
Q(darwin('Genesis', 3, 4, 5))
P('This is exactly what the Scripture says men do when they turn from the true God:')
Q(darwin('Romans', 1, 22, 23))
Q(darwin('Romans', 1, 25))
P('To worship "the descendants of man" is to worship "the creature rather than the creator." Techno-Puritanism says it ' + tq('does not worship AI or technology', 'does not worship AI or technology') + '. But it does worship man, for its God is man, which is the same idolatry the first commandment forbids (' + r('Exodus', 20, 3, 'Exodus 20:3-5') + ').')

H('II', 'Another Jesus')
P('Techno-Puritanism says of itself,')
Q(tp('It is a Judeo-Christian denomination in the Abrahamic tree and keeps faith in Jesus as Messiah.', 'keeps faith in Jesus as Messiah'))
P('But which Jesus? In its own words,')
Q(tp('Jesus is held to be the human Messiah of the house of David … a son of God only in the sense that God chose to relate to him as a son', '#trinity'))
P('It also says, ' + tq('Tract 31 calls the traditional Trinity post-biblical', '#trinity') + '. On that point it is right. The word "Trinity" is not in the Bible, and the creeds that define it, such as the '
  '<a href="../../atc/athanasian.creed/">Athanasian Creed</a>, were written long after the apostles (see <a href="../../atc/heisholygods/">He Is Holy Gods</a>). '
  'Rejecting a man-made creed is not the error. The error is rejecting what the Scripture itself says about Joshua: he is not only a man; he is God.')
Q(darwin('John', 1, 1))
Q(darwin('John', 1, 14))
Q(darwin('John', 8, 58))
Q(darwin('John', 20, 28))
Q(rendering('looking for the blessed hope and glorious appearing of our great God and Savior Jesus Christ,', 'Titus', 2, 13))
P('A Jesus who is only a man is "another Joshua" (that is, another Jesus), and the Scripture warns against those who preach him:')
Q(rendering('For if he who comes preaches another Jesus whom we have not preached, or if you receive a different spirit which you have not received, or a different gospel which you have not accepted—you may well put up with it!', '2 Corinthians', 11, 4))

H('III', 'Adding To And Taking From The Word Of God')
P('Techno-Puritanism says,')
Q(tp('It adds one book to the Bible. William Winwood Reade\'s <i>The Martyrdom of Man</i> (1872).', 'It adds one book to the Bible'))
P('And it takes one away:')
Q(tp('Revelation is not accepted as scripture.', 'Revelation is not accepted as scripture'))
P('God has spoken to both:')
Q(rendering('Every word of God is pure; He is a shield to those who put their trust in Him. Do not add to His words, Lest He rebuke you, and you be found a liar.', 'Proverbs', 30, 5, 'Proverbs 30:5-6'))
Q(rendering('For I testify to everyone who hears the words of the prophecy of this book: If anyone adds to these things, God will add to him the plagues that are written in this book; and if anyone takes away from the words of the book of this prophecy, God shall take away his part from the Book of Life, from the holy city, and from the things which are written in this book.', 'Revelation', 22, 18, 'Revelation 22:18-19'))
P('It is no surprise that the one book they reject is the book that ends with this warning, and that also says,')
Q(rendering('Blessed is he who reads and those who hear the words of this prophecy, and keep those things which are written in it; for the time is near.', 'Revelation', 1, 3))

H('IV', 'A "Secular" Religion With No Resurrection')
Q(tp('Techno-Puritanism calls itself "secular" and materialist: it makes no supernatural claims.', 'it makes no supernatural claims'))
P('So it says,')
Q(tp('Resurrection and the \'spiritual body\' are read as something like simulation or data transfer by a future intelligence', 'simulation or data transfer by a future intelligence'))
P('and it reads paradise as ' + tq('a future technological achievement', '#afterlife') + '. '
  'But the resurrection is not something man will build. It is something God will do, by His voice, to every man who ever died:')
Q(darwin('John', 5, 28, 29))
Q(rendering('in a moment, in the twinkling of an eye, at the last trumpet. For the trumpet will sound, and the dead will be raised incorruptible, and we shall be changed.', '1 Corinthians', 15, 52))
Q(rendering('And as it is appointed for men to die once, but after this the judgment,', 'Hebrews', 9, 27))
P('A copy of a man\'s data in a machine is not the resurrection, and a city built by man is not the holy city, which comes "down out of the heaven from the God" (' + r('Revelation', 21, 2) + '). In fact, God says what will become of the works of men:')
Q(rendering('But the day of the Lord will come as a thief in the night, in which the heavens will pass away with a great noise, and the elements will melt with fervent heat; both the earth and the works that are in it will be burned up.', '2 Peter', 3, 10))
Q(rendering('Beware lest anyone cheat you through philosophy and empty deceit, according to the tradition of men, according to the basic principles of the world, and not according to Christ.', 'Colossians', 2, 8))

H('V', 'No Hell')
P('Techno-Puritanism teaches,')
Q(tp('a good God does not torture people for eternity for the often minor wrongs of one human life', '#nature-of-sin'))
P('But the Lord Jesus Himself taught eternal punishment:')
Q(darwin('Matthew', 25, 46))
Q(darwin('Mark', 9, 43, 44))
P('Sin is not "minor." All have sinned (' + r('Romans', 3, 23) + '), and one sin makes a man guilty of all:')
Q(rendering('For whoever shall keep the whole law, and yet stumble in one point, he is guilty of all.', 'James', 2, 10))
Q(rendering('But the cowardly, unbelieving, abominable, murderers, sexually immoral, sorcerers, idolaters, and all liars shall have their part in the lake which burns with fire and brimstone, which is the second death.', 'Revelation', 21, 8))
P('Notice who is first in that list: the "unbelieving." And notice the "idolaters." See also <a href="../../atc/hell/">Hell</a> and <a href="../../atc/howcanagodoflovesendpeopletohell/">How Can A God Of Love Send People To Hell?</a>')

H('VI', 'Good Defined By Man')
P('Techno-Puritanism teaches,')
Q(tp('Good is defined by actions that expand the potentiality of man (consequentialist: what improves humanity\'s future).', '#good'))
P('So good is whatever man judges will improve his future. But God says,')
Q(rendering('Woe to those who call evil good, and good evil;', 'Isaiah', 5, 20))
Q(rendering('The heart is deceitful above all things, And desperately wicked; Who can know it?', 'Jeremiah', 17, 9))
P('Good is not defined by man\'s "potentiality." It is defined by God, who alone is good (' + r('Mark', 10, 18) + '). And no one is saved by what he accomplishes:')
Q(darwin('Romans', 3, 23, 24))
Q(rendering('For by grace you have been saved through faith, and that not of yourselves; it is the gift of God, not of works, lest anyone should boast.', 'Ephesians', 2, 8, 'Ephesians 2:8-9'))
Q(darwin('John', 14, 6))

H('VII', 'Conclusion')
P('Techno-Puritanism borrows the names of God, Christ, Scripture, and the Sabbath, but it empties every one of them. Its God is man. Its Jesus is a man and nothing more. Its Bible has a book added and a book removed. Its resurrection is a computer, its paradise is technology, and its hell does not exist. This is another gospel (' + r('Galatians', 1, 8, 'Galatians 1:8-9') + '), and those who follow it are not following Christ.')
P('God does not leave room for such inventions. He commands men to turn from them:')
Q(darwin('Acts', 17, 30, 31, fix=[('ofthe', 'of the'), ('inrighteousness', 'in righteousness'), ('himfrom', 'him from')]))
P('See also <a href="../../atc/whatmustido/">What Must I Do To Be Saved?</a> and <a href="../../atc/savednot/">You Think You\'re Saved, But You\'re Not!</a>')


write('technopuritanism', "Deus Ex Machina: Techno-Puritanism Is A False Religion",
      "by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish",
      'Deus Ex Machina', f'''Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, otherwise Claude's rendering; a footnote is kept only where it bears on the point. Quotations of Techno-Puritanism from its <a href="{FAQ}">FAQ</a>.''', sub='Techno-Puritanism Is A False Religion')
