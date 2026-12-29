// The words that the page scripts show, in Spanish. The Spanish pages (holygods.org/espanol/, tools/spanish.py) load this
// file before the others; app.js, find.js, mine.js, orig.js and pagebar.js ask it for each English phrase and keep the English
// where it has none. {0} and {1} stand for what a script puts into a phrase.
window.GHW_T = {
  // app.js: footnote popovers
  'Show in notes': 'Ver en las notas',
  // pagebar.js
  'Back to the top': 'Volver arriba',
  // find.js: the search box
  '{0} of {1}': '{0} de {1}', 'Previous match': 'Resultado anterior', 'Next match': 'Resultado siguiente', 'Matches on this page': 'Resultados en esta página',
  'Not on this page. Press Search for the whole site.': 'No está en esta página. Pulsa Buscar para buscar en todo el sitio (en inglés).',
  // mine.js: highlights, notes and bookmarks
  'Yellow': 'Amarillo', 'Pink': 'Rosa', 'Blue': 'Azul', 'Orange': 'Naranja',
  'Highlight {0}': 'Resaltar en {0}',
  'Add a note': 'Añadir una nota', 'Bookmark': 'Marcador', 'Copy text': 'Copiar el texto', 'Copy link': 'Copiar el enlace',
  'Bookmark removed': 'Marcador quitado', 'Bookmarked': 'Página marcada',
  'Link copied': 'Enlace copiado', 'Text copied': 'Texto copiado', 'Could not copy': 'No se pudo copiar',
  'Your note': 'Tu nota', 'Your bookmark': 'Tu marcador', ' with a note': ' con una nota', 'Your highlight': 'Tu resaltado',
  'Save the selected words': 'Guardar las palabras seleccionadas',
  'Note': 'Nota', 'Highlight': 'Resaltado', 'Close': 'Cerrar',
  'Your note (only you can see it)': 'Tu nota (solo tú puedes verla)',
  'Save note': 'Guardar la nota', 'Cancel': 'Cancelar', 'Edit note': 'Editar la nota', 'Add note': 'Añadir nota', 'Remove': 'Quitar',
  'Saved only in this browser. No one else can see it.': 'Guardado solo en este navegador. Nadie más puede verlo.',
  'Groups': 'Grupos', 'Done': 'Listo', 'New group': 'Grupo nuevo', 'No group': 'Ningún grupo', '{0} (off)': '{0} (apagado)', 'Name of the group': 'Nombre del grupo',
  'Name, such as {0} Bible study': 'Nombre, como Estudio del {0}', 'Save in which group?': '¿En qué grupo guardar?',
  'Saving in: {0}': 'Se guarda en: {0}', 'Not saving in a group': 'No se guarda en ningún grupo',
  'In the group: {0}': 'En el grupo: {0}', 'In the groups: {0}': 'En los grupos: {0}',
  'Note deleted': 'Nota borrada', 'Highlight deleted': 'Resaltado borrado', 'Bookmark deleted': 'Marcador borrado', 'Undo': 'Deshacer',
  'In a group you put on the website: whoever has its link may see it.': 'En un grupo que pusiste en el sitio: quien tenga el enlace puede verlo.',
  'Added to the group': 'Añadida al grupo', 'Taken out of the group': 'Quitada del grupo',
  'This browser did not let the site save it. Private browsing or a storage setting may be blocking it.':
    'Este navegador no dejó que el sitio lo guardara. Puede impedirlo la navegación privada o un ajuste de almacenamiento.',
  ', footnotes': ', notas',
  // orig.js: the Hebrew or Greek beside the text
  'Hebrew': 'hebreo', 'Aramaic': 'arameo', 'Greek': 'griego', 'Hebrew and Aramaic': 'hebreo y arameo',
  'Tap a word in either language to see which words belong together.':
    'Toca una palabra en cualquiera de los dos idiomas para ver qué palabras van juntas.',
  'Tap a word of the {0} to learn about it.':
    'Toca una palabra del {0} para saber más de ella: cómo se lee, su forma y cómo se traduce.',
  'This verse isn’t in the {0} text used here.': 'Este versículo no está en el texto {0} usado aquí.',
  'The {0} is the Westminster Leningrad text. What is said here about the form of each word is from the ':
    'El {0} es el texto de Leningrado (Westminster Leningrad Codex). Lo que se dice aquí de la forma de cada palabra es del ',
  'The Greek is the Majority Text edited by Maurice Robinson and William Pierpont (2018). ':
    'El griego es el Texto Mayoritario editado por Maurice Robinson y William Pierpont (2018). ',
  'Darwin Fish translated from the one edited by Zane Hodges and Arthur Farstad, which differs from it here and there. ':
    'Darwin Fish tradujo del que editaron Zane Hodges y Arthur Farstad, que difiere de él en algunos lugares. ',
  'The matching of the words is by Claude, not by Darwin Fish.':
    'El emparejamiento de las palabras del español con las del original es de Claude, no de Darwin Fish.',
  'The words of this translation are not matched with the original yet.':
    'Las palabras del español no están emparejadas todavía con las del original, como lo están las del inglés.',
  '“{0}” has no word of its own in the {1} here.': '«{0}» no tiene palabra propia en el {1} aquí.',
  'Not translated here': 'No traducida aquí',
  'I|he|she|it|we|you|they|there': 'yo|tú|él|ella|nosotros|nosotras|vosotros|vosotras|ellos|ellas',
  '{0} isn’t a separate word in the {1}. It’s in the form of this verb.': '{0} no es una palabra aparte en el {1}. Está en la forma de este verbo.',
  '{0} has no word of its own in the {1}. It goes with this one.': '{0} no tiene palabra propia en el {1}. Va con esta.',
  'About this word': 'Sobre esta palabra',
  'Dictionary form: ': 'Forma de diccionario: ', 'the same': 'la misma',
  'In this translation: ': 'En esta traducción: ', ' (Strong’s {0}{1})': ' (Strong {0}{1})', '“”': '«»', 'en-US': 'es',
  'no word of its own': 'sin palabra propia', 'other ways': 'de otros modos',
  ' and {0} more': ' y {0} más', 'and {0} more': 'y {0} más',
  'Footnote {0}': 'Nota {0}', 'Footnotes on this word: ': 'Notas sobre esta palabra: ',
  ', Aramaic': ', arameo',
};
// orig.js: the names of the books where the word box lists verses, in the order of the Bible, and (written by
// tools/spanish.py) the books that are in Spanish and where their pages are, so that their verses open on the Spanish pages
window.GHW_BOOKS = 'Génesis|Éxodo|Levítico|Números|Deuteronomio|Josué|Jueces|Rut|1 Samuel|2 Samuel|1 Reyes|2 Reyes|1 Crónicas|2 Crónicas|Esdras|Nehemías|Ester|Job|Salmos|Proverbios|Eclesiastés|Cantares|Isaías|Jeremías|Lamentaciones|Ezequiel|Daniel|Oseas|Joel|Amós|Abdías|Jonás|Miqueas|Nahúm|Habacuc|Sofonías|Hageo|Zacarías|Malaquías|Mateo|Marcos|Lucas|Juan|Hechos|Romanos|1 Corintios|2 Corintios|Gálatas|Efesios|Filipenses|Colosenses|1 Tesalonicenses|2 Tesalonicenses|1 Timoteo|2 Timoteo|Tito|Filemón|Hebreos|Santiago|1 Pedro|2 Pedro|1 Juan|2 Juan|3 Juan|Judas|Apocalipsis';
window.GHW_HAVE = {"genesis":"espanol/genesis","exodus":"espanol/exodo","leviticus":"espanol/levitico","numbers":"espanol/numeros","deuteronomy":"espanol/deuteronomio","joshua":"espanol/josue","judges":"espanol/jueces","ruth":"espanol/rut","1-samuel":"espanol/1-samuel","2-samuel":"espanol/2-samuel","1-kings":"espanol/1-reyes","2-kings":"espanol/2-reyes","1-chronicles":"espanol/1-cronicas","2-chronicles":"espanol/2-cronicas","ezra":"espanol/esdras","nehemiah":"espanol/nehemias","esther":"espanol/ester","job":"espanol/job","psalms":"espanol/salmos","proverbs":"espanol/proverbios","ecclesiastes":"espanol/eclesiastes","song-of-songs":"espanol/cantares","isaiah":"espanol/isaias","jeremiah":"espanol/jeremias","lamentations":"espanol/lamentaciones","ezekiel":"espanol/ezequiel","daniel":"espanol/daniel","hosea":"espanol/oseas","joel":"espanol/joel","amos":"espanol/amos","obadiah":"espanol/abdias","jonah":"espanol/jonas","micah":"espanol/miqueas","nahum":"espanol/nahum","habakkuk":"espanol/habacuc","zephaniah":"espanol/sofonias","haggai":"espanol/hageo","zechariah":"espanol/zacarias","malachi":"espanol/malaquias","matthew":"espanol/mateo","mark":"espanol/marcos","luke":"espanol/lucas","john":"espanol/juan","acts":"espanol/hechos","romans":"espanol/romanos","1-corinthians":"espanol/1-corintios","2-corinthians":"espanol/2-corintios","galatians":"espanol/galatas","ephesians":"espanol/efesios","philippians":"espanol/filipenses","colossians":"espanol/colosenses","1-thessalonians":"espanol/1-tesalonicenses","2-thessalonians":"espanol/2-tesalonicenses","1-timothy":"espanol/1-timoteo","2-timothy":"espanol/2-timoteo","titus":"espanol/tito","philemon":"espanol/filemon","hebrews":"espanol/hebreos","james":"espanol/santiago","1-peter":"espanol/1-pedro","2-peter":"espanol/2-pedro","1-john":"espanol/1-juan","2-john":"espanol/2-juan","3-john":"espanol/3-juan","jude":"espanol/judas","revelation":"espanol/apocalipsis"};

// orig.js: the form of a Hebrew, Aramaic or Greek word. The chapter files (data/orig/) say it in English, with a fixed set
// of plain words: "noun, masculine, singular, with “of” after it (construct)". GHW_FORM puts such a line into Spanish piece
// by piece; a piece it does not know stays in English, and GHW_FORM.unknown(line) lists those pieces
// (node tools/spanish_forms.js runs every line of every book through it; tools/cachebust.py calls that).
(() => {
  const P = {
    // what kind of word
    'noun': 'sustantivo', 'adjective': 'adjetivo', 'adverb': 'adverbio', 'verb': 'verbo', 'pronoun': 'pronombre',
    'preposition': 'preposición', 'preposition with “the”': 'preposición con el artículo', 'the article “the”': 'el artículo («el», «la», «los», «las»)',
    'linking word': 'palabra de enlace', 'linking word “if”': 'palabra de enlace «si»',
    'linking word “who, which”': 'palabra de enlace «que, el cual»',
    'pointing word': 'palabra que señala', 'pointing word “behold”': 'palabra que señala «he aquí»',
    'question word': 'palabra de pregunta', 'small word': 'palabra pequeña', 'small word that denies': 'palabra pequeña que niega',
    'word that affirms': 'palabra que afirma', 'word that denies': 'palabra que niega', 'word that urges': 'palabra que exhorta',
    'marks a question': 'indica una pregunta', 'marks the object': 'indica el objeto directo', 'not translated': 'no se traduce',
    'name': 'nombre propio', 'name of a people': 'nombre de un pueblo', 'number': 'número', 'number in order': 'número de orden',
    'cry': 'exclamación', 'Aramaic word': 'palabra aramea', 'Hebrew word': 'palabra hebrea',
    'how much, how many': 'cuánto, cuántos', 'in a question': 'en una pregunta',
    '“any, some”': '«algún, alguno»', '“my, your”': '«mío, tuyo»', '“-self”': '«mismo»', '“one another”': '«unos a otros»',
    '“more”': '«más»', '“most”': '«el más»',
    // gender, number, state
    'masculine': 'masculino', 'feminine': 'femenino', 'neuter': 'neutro', 'masculine or feminine': 'masculino o femenino',
    'singular': 'singular', 'plural': 'plural', 'dual': 'dual', 'a pair': 'un par',
    'with “of” after it': 'con «de» después', 'construct': 'constructo', 'with “the”': 'con el artículo',
    // the Greek cases
    'subject': 'sujeto', 'nominative': 'nominativo', 'object': 'objeto directo', 'accusative': 'acusativo',
    '“of”': '«de»', 'genitive': 'genitivo', '“to”, “in” or “with”': '«a», «en» o «con»', 'dative': 'dativo',
    'spoken to': 'a quien se habla', 'vocative': 'vocativo',
    // who
    'I': 'yo', 'he': 'él', 'she': 'ella', 'we': 'nosotros', 'they': 'ellos', 'they (women)': 'ellas',
    'he, she or it': 'él, ella o ello', 'you (one)': 'tú', 'you (several)': 'vosotros', 'you (one man)': 'tú (un hombre)',
    'you (one woman)': 'tú (una mujer)', 'you (several women)': 'vosotras',
    // Hebrew endings
    'ending': 'terminación', 'ending “toward”': 'terminación «hacia»', 'lengthened ending': 'terminación alargada',
    'him, his': 'a él, de él', 'her': 'a ella, de ella', 'he or she': 'él o ella', 'me, my': 'a mí, mi',
    'them, their': 'a ellos, de ellos', 'them, their (women)': 'a ellas, de ellas', 'us, our': 'a nosotros, nuestro',
    'you, your': 'a ti, tu', 'you, your (one man)': 'a ti, tu (un hombre)', 'you, your (one woman)': 'a ti, tu (una mujer)',
    'you, your (several)': 'a vosotros, vuestro', 'you, your (several women)': 'a vosotras, vuestro',
    // what a Hebrew or Aramaic verb form says
    'finished action': 'acción terminada', 'action not finished, or to come': 'acción no terminada, o por venir',
    'the next thing that happened': 'lo siguiente que sucedió', 'what follows': 'lo que sigue', 'a command': 'un mandato',
    'a wish or a command': 'un deseo o un mandato', '“let me” or “let us”': '«que yo haga» o «hagamos»',
    'the bare action': 'la acción sola', 'often for stress': 'a menudo para dar énfasis', '“to” do it': 'hacerlo',
    'the one doing it': 'el que lo hace', 'the one it is done to': 'aquel a quien se le hace',
    'causing': 'causando', 'being caused': 'siendo causado', 'passive': 'pasivo', 'reflexive': 'reflexivo',
    'passive or reflexive': 'pasivo o reflexivo', 'strengthened': 'reforzado', 'strengthened passive': 'reforzado pasivo',
    // what a Greek verb form says
    'happened': 'sucedió', 'going on': 'está sucediendo', 'was going on': 'estaba sucediendo', 'will happen': 'sucederá',
    'done, and it stands': 'hecho, y permanece', 'had been done': 'había sido hecho', 'might': 'podría suceder', 'wish': 'deseo',
    'done to the subject': 'hecho al sujeto', 'for oneself': 'para sí mismo',
    'doing it': 'haciéndolo', 'having done it': 'habiéndolo hecho', 'having had it done': 'habiéndosele hecho',
  };
  // the grammar's own name of a verb form, in brackets at the end: (Qal imperfect with “and”), (aorist passive participle)
  const STEM = {'cohortative': 'cohortativo', 'imperative': 'imperativo', 'imperfect': 'imperfecto', 'infinitive absolute': 'infinitivo absoluto',
    'infinitive': 'infinitivo', 'jussive': 'yusivo', 'passive participle': 'participio pasivo', 'participle': 'participio', 'perfect': 'perfecto'};
  const TENSE = {'present': 'presente', 'imperfect': 'imperfecto', 'future': 'futuro', 'aorist': 'aoristo', 'perfect': 'perfecto', 'pluperfect': 'pluscuamperfecto'};
  const VOICE = {'active': 'activo', 'middle or passive': 'medio o pasivo', 'middle': 'medio', 'passive': 'pasivo', 'deponent': 'deponente'};
  const MOOD = {'imperative': 'imperativo', 'infinitive': 'infinitivo', 'optative': 'optativo', 'participle': 'participio', 'subjunctive': 'subjuntivo'};
  const any = o => Object.keys(o).sort((a, b) => b.length - a.length).map(k => k.replace(/[()]/g, '\\$&')).join('|');
  const HEB = new RegExp(`^([A-Z][a-z]+)( passive)?? (${any(STEM)})( with “and”)?$`);
  const GRK = new RegExp(`^(?:(${any(TENSE)}) )?(${any(VOICE)})(?: (${any(MOOD)}))?$`);
  const named = s => {
    let m = HEB.exec(s); if (m) return m[1] + (m[2] ? ' pasivo' : '') + ' ' + STEM[m[3]] + (m[4] ? ' con «y»' : '');
    m = GRK.exec(s); return m && [MOOD[m[3]], TENSE[m[1]], VOICE[m[2]]].filter(Boolean).join(' ');
  };
  // a known piece, a bracket, any other word (left as it is), any other sign
  const PIECE = new RegExp(`(${any(P)})(?![A-Za-z])|\\(([^()]*)\\)|([A-Za-z]+)|[^A-Za-z]`, 'g');
  const put = (s, unknown) => s.replace(PIECE, (all, known, inside, word) =>
    known ? P[known] : inside != null ? '(' + (named(inside) || put(inside, unknown)) + ')' : (word && unknown.push(word), all));
  window.GHW_FORM = s => put(s, []);
  window.GHW_FORM.unknown = s => { const u = []; put(s, u); return u; };
})();
// the look of what only these pages have: the translator's lettered notes, and words that say nothing when tapped
document.head.append(Object.assign(document.createElement('style'), {textContent:
  '.notes ol+h3.tn{margin-top:22px}sup.fn.tn a,.notes ol.tn li>a.n{font-style:italic}.pairs.unmatched .pr .w{cursor:inherit}'}));
