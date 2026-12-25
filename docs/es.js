// The words that the page scripts show, in Spanish. The Spanish pages (holygods.org/spanish/, tools/spanish.py) load this
// file before the others; app.js, mine.js, orig.js and pagebar.js ask it for each English phrase and keep the English
// where it has none. {0} and {1} stand for what a script puts into a phrase.
window.GHW_T = {
  // app.js: footnote popovers
  'Show in notes': 'Ver en las notas',
  // pagebar.js
  'Back to the top': 'Volver arriba',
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
  'This browser did not let the site save it. Private browsing or a storage setting may be blocking it.':
    'Este navegador no dejó que el sitio lo guardara. Puede impedirlo la navegación privada o un ajuste de almacenamiento.',
  ', footnotes': ', notas',
  // orig.js: the Hebrew or Greek beside the text
  'Hebrew': 'hebreo', 'Aramaic': 'arameo', 'Greek': 'griego', 'Hebrew and Aramaic': 'hebreo y arameo',
  'Tap a word in either language to see which words belong together.':
    'Toca una palabra en cualquiera de los dos idiomas para ver qué palabras van juntas.',
  'Tap a word of the {0} to learn about it.':
    'Toca una palabra del {0} para saber más de ella: cómo se lee, su forma y cómo la traduce Darwin Fish al inglés.',
  'This verse isn’t in the {0} text used here.': 'Este versículo no está en el texto {0} usado aquí.',
  'The {0} is the Westminster Leningrad text. What is said here about the form of each word is from the ':
    'El {0} es el texto de Leningrado (Westminster Leningrad Codex). Lo que se dice aquí de la forma de cada palabra, en inglés, es del ',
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
  'In {0} books: ': 'En los libros de {0}, en inglés: ', 'Darwin’s': 'Darwin Fish', 'Claude’s': 'Claude',
  'no word of its own': 'sin palabra propia', 'other ways': 'de otros modos',
  ' and {0} more': ' y {0} más', 'and {0} more': 'y {0} más',
  'Footnote {0}': 'Nota {0}', 'Footnotes on this word: ': 'Notas sobre esta palabra (en inglés): ',
  ', Aramaic': ', arameo',
};
// the look of what only these pages have: the translator's lettered notes, and words that say nothing when tapped
document.head.append(Object.assign(document.createElement('style'), {textContent:
  '.notes ol+h3.tn{margin-top:22px}sup.fn.tn a,.notes ol.tn li>a.n{font-style:italic}.pairs.unmatched .pr .w{cursor:inherit}'}));
