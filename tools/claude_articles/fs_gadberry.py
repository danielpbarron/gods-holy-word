# Builds docs/claude/fallenstate/stephen-gadberry/index.html, answering The Fallen State episode
# "Father Stephen Gadberry Joins Jesse Lee Peterson! (#429)" (2025-11-07).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('429')

Q(darwin('Acts', 17, 30, 31))

P('In November 2025 Jesse Lee Peterson had Stephen Gadberry, a Catholic priest and Air Force veteran, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 429</a>). '
  'Peterson spends much of the hour on his own teaching: that God cannot forgive a man until he forgives his mother, that God does not judge, and that God told us not to think. Gadberry speaks for the Catholic Church: the pope, baptism, and a God who will not force Himself on anyone. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"God Cannot Forgive You Until You Forgive Your Mother"')
P('Peterson tells Gadberry,')
Q(fs('And so God cannot forgive you until you forgive your mother for recreating you in her image by making you angry and then forgive your father for not protecting you from your mother.', 'Jesse Lee Peterson'))
P('There is truth in part of this. Jesus said,')
Q(darwin('Matthew', 6, 14, 15))
P('But Peterson\'s forgiveness is not what Jesus meant. To Peterson, forgiving means confessing that you were wrong to be angry at your mother: ' + fq('But forgiveness is admitting that you\'re wrong for being angry, for judging, for being resentful.') + ' Forgiving is letting go of what another did against you, "just as the God also in Christ forgave us" (' + r('Ephesians', 4, 32) + '). And a man is not saved by doing it:')
Q(rendering('', 'Ephesians', 2, 8, ref='Ephesians 2:8-9'))
P('The man who forgives others does so because God has already forgiven him, not as a technique for getting God to change his heart. See ' + A('whatmustido', 'What Must I Do To Be Saved?') + '.')

H('II', '"God Doesn\'t Judge You"')
P('Peterson says, ' + fq('And God doesn\'t judge you.') + ' and ' + fq('And you believe in an illusion, and there is no you to judge you.') + ' But God "has fixed a day in which he is going to judge the inhabited world in righteousness by a man whom he determined" (quoted at the top). "It is appointed to men once to die, and after this judgment" (' + r('Hebrews', 9, 27) + '). A man is not an illusion, and the judgment is not.')

H('III', '"God Tell You Not To Think"')
P('Peterson asks Gadberry, ' + fq('God tell you not to think.') + ' and later,')
Q(fs('So why don\'t you stop thinking so you can recognize the voice of God and live by that?', 'Jesse Lee Peterson'))
P('He means Isaiah 55, "For my thoughts are not your thoughts." But read in its place, that verse does not tell a man to stop thinking. It tells the wicked to forsake his own thoughts and return to God:')
Q(rendering('', 'Isaiah', 55, 7, ref='Isaiah 55:7-9'))
P('God says, "Come now, and let us reason together" (' + r('Isaiah', 1, 18) + '). The first commandment is to love God "in your whole mind" (' + r('Matthew', 22, 37) + '), and Paul says, "whatever things are true... consider these things" (' + r('Philippians', 4, 8) + '). A man is to think God\'s thoughts after Him, from His word, not to empty his mind and wait for a voice. See ' + FS('christian-democrats', 'Born From Above') + '.')

H('IV', 'The Pope, Baptism, And "Father"')
P('Gadberry says the Catholic hierarchy shows the unity Christ prayed for in John 17, and ' + fq('And the Pope is this figurehead, the servant of the servants of God.') + ' He says that ' + fq('If you\'re alive as a human being and you\'re baptized in Christ, you have the indwelling of the Holy Spirit.') + ' and that God ' + fq('doesn\'t force himself') + '.')
P('But the Spirit is not given by the act of baptism. He is given to those whom God gives a new birth, "not of the will of man, but of God" (' + r('John', 1, 13) + '), and no one comes to Christ "unless the father who sent me drags him" (' + r('John', 6, 44) + '). Christ prayed for the unity of those the father gave Him (' + r('John', 17, 9, 'John 17:9-11') + '), not for a hierarchy under a pope. And Jesus said,')
Q(darwin('Matthew', 23, 9))
P('See ' + A('catholicism', 'Roman Catholicism Leads to Hell') + '.')

H('V', 'Conclusion')
P('Gadberry trusts a church that the Scripture does not describe, and Peterson trusts a method that the Scripture does not teach. God forgives by grace, He commands men to think on what is true, and He will judge the world by the man He raised from the dead.')

finish('stephen-gadberry', 'He Has Fixed A Day: Father Stephen Gadberry On The Fallen State', 'He Has Fixed A Day',
       'Peterson And Gadberry On Forgiveness, Judgment, Thinking, And The Pope')
