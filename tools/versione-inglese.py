"""Genera la versione inglese del sito (docs/en/) dalle pagine italiane.

    python3 -I tools/versione-inglese.py

Le pagine in docs/en/ non si modificano a mano: si cambia l'italiano, si aggiorna qui sotto la traduzione e si rilancia.
Se una frase italiana è cambiata e la sua traduzione non la trova più, lo script si ferma e dice quale.
"""
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / 'docs'

COMUNI = [
    ('<html lang="it">', '<html lang="en">'),
    ('content="it_IT"', 'content="en_GB"'),
    ('PhotoLab4Kids, laboratorio di fotografia e creatività per le scuole: il titolo e il serpente metà fotografia e metà disegno.',
     'PhotoLab4Kids, photography and creativity workshop for schools: the title and the snake, half photograph and half drawing.'),
    ('Vai al contenuto', 'Skip to content'),
    ('aria-label="Sezioni"', 'aria-label="Sections"'),
    ('>Il laboratorio</a>', '>The workshop</a>'),
    ('>Le opere</a>', '>The artworks</a>'),
    ('>Percorsi</a>', '>Programmes</a>'),
    ('>Contatti</a>', '>Contact</a>'),
    ('>Sostieni un percorso</a>', '>Support a programme</a>'),
    ('· laboratorio di fotografia e creatività di Vittoria Lorenzetti', '· photography and creativity workshop by Vittoria Lorenzetti'),
]

PRINCIPALE = COMUNI + [
    ('PhotoLab4Kids — laboratorio di fotografia e creatività per le scuole', 'PhotoLab4Kids — photography and creativity workshop for schools'),
    ('Un laboratorio sperimentale di fotografia per la scuola primaria e secondaria di primo grado: non per imparare a usare la macchina fotografica, ma per imparare a guardare e a leggere le immagini. Ideato da Vittoria Lorenzetti.',
     'An experimental photography workshop for primary and lower secondary schools: not to learn how to use a camera, but to learn how to look at images and read them. Created by Vittoria Lorenzetti.'),
    ('Laboratorio di fotografia e creatività per le scuole. Imparare a guardare, una fotografia alla volta.',
     'Photography and creativity workshop for schools. Learning to look, one photograph at a time.'),
    ("PhotoLab4Kids, torna all'inizio", 'PhotoLab4Kids, back to the top'),
    # copertina
    ('Laboratorio di fotografia &amp; creatività<br>per la scuola primaria e secondaria', 'Photography &amp; creativity workshop<br>for primary and secondary schools'),
    ('Non impariamo a usare la macchina fotografica. <strong>Impariamo a guardare.</strong>', "We don't learn how to use a camera. <strong>We learn how to look.</strong>"),
    ('Un serpente: la testa è una fotografia, il corpo è stato disegnato e colorato da un bambino.', 'A snake: its head is a photograph, its body was drawn and coloured by a child.'),
    ('metà fotografia,<br>metà fantasia', 'half photograph,<br>half imagination'),
    ('Comincia guardando', 'Start by looking'),
    # guarda
    ('Ogni giorno ci scorrono davanti più immagini di quante riusciamo a guardarne.', 'Every day, more images pass before our eyes than we can ever really look at.'),
    ("Le notiamo per un secondo, poi passiamo oltre. Anche quelle che raccontano il mondo, le notizie, l'attualità.", 'We notice them for a second, then move on. Even the ones that tell us about the world, the news, the times we live in.'),
    ('Proviamo a fare il contrario: <em>fermiamoci su una sola.</em>', "Let's try the opposite: <em>let's stop at just one.</em>"),
    ("Una foresta fitta; in fondo a una radura di terra rossa, piccola, c'è una persona in piedi.", 'A dense forest; at the far end of a clearing of red earth stands a person, very small.'),
    ('Hai visto la persona in mezzo alla radura?', 'Did you see the person in the middle of the clearing?'),
    ("Due bambini l'hanno disegnata così.", 'This is how two children drew it.'),
    ('Disegno a matite colorate della radura: tronchi rossi, chiome verdi e la persona al centro.', 'Coloured pencil drawing of the clearing: red trunks, green treetops and the person in the centre.'),
    ('Un secondo disegno della radura, a pastelli a cera e pennarello: la persona in piedi al centro di una grande macchia arancione, tra alberi scuri e foglie verdi.', 'A second drawing of the clearing, in wax crayon and felt-tip: the person stands at the centre of a large orange patch, among dark trees and green leaves.'),
    # 01
    ('</span> Il laboratorio</p>', '</span> The workshop</p>'),
    ('La fotografia non è soltanto una tecnica. È un linguaggio.', 'Photography is not just a technique. It is a language.'),
    ('PhotoLab4Kids è un laboratorio sperimentale di fotografia e creatività per la scuola primaria e la scuola secondaria di primo grado.', 'PhotoLab4Kids is an experimental photography and creativity workshop for primary and lower secondary schools.'),
    ("Attraverso fotografie, disegni, collage, osservazione e narrazione, bambine e bambini vengono accompagnati in un percorso che li aiuta a guardare il mondo con più attenzione, curiosità e consapevolezza. Le attività si adattano all'età: con i più piccoli si parte dalle basi creative della fotografia, con i più grandi si lavora anche con attrezzatura fotografica professionale.",
     'Through photographs, drawing, collage, observation and storytelling, children are guided along a path that helps them look at the world with more attention, curiosity and awareness. Activities are adapted to their age: with the youngest we start from the creative basics of photography, with the older ones we also work with professional photographic equipment.'),
    ('<h3>Soffermarsi</h3>', '<h3>Pausing</h3>'),
    ("Rallentare lo sguardo. Un'immagine merita più di un secondo: chi la guarda a lungo ci trova sempre qualcosa in più.", 'Slowing down our gaze. An image deserves more than a second: look at it for longer and you will always find something more.'),
    ('<h3>Leggere le immagini</h3>', '<h3>Reading images</h3>'),
    ('Capire che cosa mostra una fotografia, che cosa lascia fuori, quale storia racconta e chi la sta raccontando.', 'Understanding what a photograph shows, what it leaves out, which story it tells and who is telling it.'),
    ('Distinguere il vero dal falso', 'Telling real from fake'),
    ("Riconoscere una fotografia autentica da una costruita o manipolata: un'abilità che oggi serve a tutti, a qualsiasi età.", 'Recognising an authentic photograph from a staged or manipulated one: a skill everyone needs today, at any age.'),
    ('<h3>Immaginare</h3>', '<h3>Imagining</h3>'),
    ('La fotografia come rappresentazione: copiarla, completarla, reinventarla. E scoprire che ognuno la vede a modo suo.', 'Photography as representation: copying it, completing it, reinventing it. And discovering that everyone sees it in their own way.'),
    # 02
    ('Esercizio · La metà che manca', 'Exercise · The missing half'),
    ("Una fotografia tagliata a metà. <em>E l'altra metà? Esiste?</em>", 'A photograph cut in half. <em>And the other half? Does it exist?</em>'),
    ('Metà sinistra: fotografia di una ragazza con una corona di fiori rossi. Metà destra: la stessa figura completata a pennarello da un bambino.', 'Left half: photograph of a girl wearing a crown of red flowers. Right half: the same figure completed in felt-tip by a child.'),
    ("In basso, la fotografia in bianco e nero del volto di un uomo; in alto, il resto della testa disegnato a matita, con capelli ricci.", "Below, a black and white photograph of a man's face; above, the rest of his head drawn in pencil, with curly hair."),
    ("A destra, metà di un volto fotografato in bianco e nero; a sinistra, l'altra metà disegnata a matita.", 'On the right, half of a face photographed in black and white; on the left, the other half drawn in pencil.'),
    ('La ragazza con la corona di fiori, completata a destra con un disegno a matita leggero.', 'The girl with the crown of flowers, completed on the right with a light pencil drawing.'),
    ('Il volto fotografato in basso e, sopra, occhi e fronte disegnati a matita.', 'The photographed face below and, above it, eyes and forehead drawn in pencil.'),
    ('<span class="solo-tocco">Scorri</span><span class="solo-mouse">Trascina</span>', '<span class="solo-tocco">Swipe</span><span class="solo-mouse">Drag</span>'),
    ("Scopri l'altra metà", 'Reveal the other half'),
    ('<span class="solo-tocco">Scorri verso destra sulla foto</span><span class="solo-mouse">Trascina la forbice verso destra</span>: il foglio bianco si taglia via e compare la metà disegnata.', '<span class="solo-tocco">Swipe right on the photo</span><span class="solo-mouse">Drag the scissors to the right</span>: the white sheet is cut away and the drawn half appears.'),
    ('Esiste. <em>Nella fantasia dei bambini.</em>', "It exists. <em>In the children's imagination.</em>"),
    ("Scegli un'altra opera", 'Choose another artwork'),
    ('<span class="sr">Opera ', '<span class="sr">Artwork '),
    ('La fantasia completa ciò che la fotografia non mostra', 'Imagination completes what the photograph does not show'),
    ('Fotografia di una donna con una gonna di frange arancioni; intorno, un bambino ha disegnato un prato verde, il cielo e gli aquiloni.', 'Photograph of a woman in a skirt of orange fringes; around her, a child has drawn a green meadow, the sky and kites.'),
    ('La stessa fotografia, con un mare azzurro e due fulmini gialli disegnati intorno.', 'The same photograph, with a blue sea and two yellow lightning bolts drawn around it.'),
    ('La stessa figura, completata con un volto, una maglia a quadri e un albero, su un cielo dipinto a tempera.', 'The same figure, completed with a face, a checked top and a tree, against a sky painted in tempera.'),
    # 03
    ('Esercizio · Dalla fotografia al disegno', 'Exercise · From photograph to drawing'),
    ('Io la vedo <em>così!</em>', 'This is how <em>I see it!</em>'),
    ("Abbiamo iniziato seguendo i contorni di una fotografia. Ciascuno ha creato un disegno, un dipinto, un'interpretazione.", 'We began by following the outlines of a photograph. Each child created a drawing, a painting, an interpretation.'),
    ("Due mani: una tiene un foglio trasparente sopra una fotografia, l'altra ne ricalca i contorni a matita.", 'Two hands: one holds a transparent sheet over a photograph, the other traces its outlines in pencil.'),
    ('Fotografia: una bambina seduta per terra accanto a una tartaruga.', 'Photograph: a little girl sitting on the ground next to a tortoise.'),
    ('Il disegno a matite colorate della stessa scena.', 'The same scene drawn in coloured pencil.'),
    ('Imparare a guardare, a osare, a fidarsi della propria immaginazione.', 'Learning to look, to dare, to trust your own imagination.'),
    ('Fotografia: un uomo in mezzo alla vegetazione regge un grande grappolo di frutti scuri.', 'Photograph: a man among the vegetation holds a large bunch of dark fruit.'),
    ("Il disegno: l'uomo davanti a un cielo azzurro, con il grappolo che diventa una gonna di linee.", 'The drawing: the man in front of a blue sky, with the bunch of fruit turned into a skirt of lines.'),
    ('La fotografia è stata il punto di partenza. <em>La creatività dei bambini ha fatto tutto il resto.</em>', "The photograph was the starting point. <em>The children's creativity did all the rest.</em>"),
    ('I bambini hanno smesso di dire «è troppo difficile». Hanno iniziato a dire: <strong>io la vedo così!</strong>', 'The children stopped saying “it’s too hard”. They started saying: <strong>this is how I see it!</strong>'),
    ('Fotografia: il dorso di una mano su cui camminano tante piccole formiche.', 'Photograph: the back of a hand with many small ants walking across it.'),
    ('Il disegno della mano a matita, con le formiche come piccoli ovali e un ramo verde accanto.', 'The hand drawn in pencil, with the ants as little ovals and a green branch beside it.'),
    ('Ciascuno di loro ci ha restituito un mondo diverso. <em>Provare, pensare, osservare, interpretare, conoscersi.</em>', 'Each of them gave us back a different world. <em>Trying, thinking, observing, interpreting, getting to know yourself.</em>'),
    ('Fotografia: un uomo nella foresta guarda in alto tra grandi foglie.', 'Photograph: a man in the forest looks up among large leaves.'),
    ('Il disegno: grandi foglie azzurre e tronchi sottili.', 'The drawing: large blue leaves and slender trunks.'),
    ("L'immaginazione non è semplicemente creare qualcosa di nuovo. <em>Forse è imparare a pensare oltre quello che c'è già.</em>", 'Imagination is not simply creating something new. <em>Perhaps it is learning to think beyond what is already there.</em>'),
    ('Fotografia: una ragazza con la mano sul viso, in penombra.', 'Photograph: a girl with her hand on her face, in half-light.'),
    ('Il disegno della ragazza, con lo sfondo a righe verdi e gialle.', 'The drawing of the girl, on a background of green and yellow stripes.'),
    ('Fotografia: persone su una barca lungo un fiume, tra la vegetazione.', 'Photograph: people in a boat on a river, among the vegetation.'),
    ('Il disegno della scena con colori caldi: rosso, arancione e verde.', 'The scene drawn in warm colours: red, orange and green.'),
    ('Fotografia: il tronco di un albero con la corteccia incisa.', 'Photograph: a tree trunk with carved bark.'),
    ('Il disegno del tronco marrone tra due fasce di verde.', 'The drawing of the brown trunk between two bands of green.'),
    # 04
    ('Esercizio · Collage visivo', 'Exercise · Visual collage'),
    ('Tagliare, scegliere, <em>creare!</em>', 'Cutting, choosing, <em>creating!</em>'),
    ('Esplorare le relazioni tra immagini ed emozioni. Ogni collage racconta una storia unica: ogni composizione è un racconto personale.', 'Exploring the links between images and emotions. Every collage tells a unique story: every composition is a personal tale.'),
    ('Collage dei bambini, scorri per vederli tutti', "The children's collages, scroll to see them all"),
    ('Collage di ritagli in bianco e nero e rosa: una figura di donna, nuvole, tessuti, frammenti di volti.', "Collage of cuttings in black, white and pink: a woman's figure, clouds, fabrics, fragments of faces."),
    ('Collage scuro con ritagli rossi e figure in bianco e nero.', 'Dark collage with red cuttings and figures in black and white.'),
    ('Collage di paesaggi: un albero contorto, lampioni al tramonto, la Via Lattea.', 'Collage of landscapes: a twisted tree, street lamps at sunset, the Milky Way.'),
    ('Collage in toni viola e rosa: un volto di donna, una luna, petali e un occhio.', "Collage in purple and pink: a woman's face, a moon, petals and an eye."),
    ('Collage sulla fotografia: un obiettivo, una macchina fotografica, una mostra, una città di notte.', 'Collage about photography: a lens, a camera, an exhibition, a city at night.'),
    ('Collage con un martin pescatore, un pallone, un obiettivo e un cielo stellato.', 'Collage with a kingfisher, a ball, a lens and a starry sky.'),
    ('Frammento di collage rosa e nero con una luna sottile.', 'Fragment of a pink and black collage with a thin moon.'),
    ('Collage con un grande teleobiettivo, un bambino, la scritta Paris e una finestra illuminata.', 'Collage with a large telephoto lens, a child, the word Paris and a lit window.'),
    ('Collage di montagne, città, luci e oggetti fotografici.', 'Collage of mountains, cities, lights and photographic objects.'),
    ('Collage in bianco e nero con una macchina fotografica e la scritta Applica la tua passione.', 'Black and white collage with a camera and the Italian words for “Apply your passion”.'),
    # 05
    ('Esercizio · Autoritratto', 'Exercise · Self-portrait'),
    ('Io sono. <em>Noi siamo.</em>', 'I am. <em>We are.</em>'),
    ("Disegnando il proprio ritratto, ogni linea diventa un'occasione per conoscersi un po' di più.", 'As you draw your own portrait, every line becomes a chance to know yourself a little better.'),
    ('Non facce perfette. Non copie. Ma facce piene di <span class="c1">colori</span>, <span class="c2">emozioni</span>, <span class="c3">immaginazione</span>, <span class="c4">memorie</span>, <span class="c5">curiosità</span> e <span class="c6">possibilità</span>.',
     'Not perfect faces. Not copies. But faces full of <span class="c1">colours</span>, <span class="c2">emotions</span>, <span class="c3">imagination</span>, <span class="c4">memories</span>, <span class="c5">curiosity</span> and <span class="c6">possibilities</span>.'),
    ('Autoritratto: un volto viola con grandi orecchie e un sorriso.', 'Self-portrait: a purple face with big ears and a smile.'),
    ('Autoritratto: una bambina con i capelli grigi, la maglia rossa e la gonna gialla.', 'Self-portrait: a girl with grey hair, a red top and a yellow skirt.'),
    ('Autoritratto: un volto giallo sorridente con la maglia rossa.', 'Self-portrait: a smiling yellow face and a red top.'),
    ('Autoritratto: una bambina bionda, in piedi, con i jeans.', 'Self-portrait: a blonde girl, standing, in jeans.'),
    ('Autoritratto: un viso con lo chignon castano.', 'Self-portrait: a face with a brown bun.'),
    ('Autoritratto: un viso rosa con un cappello.', 'Self-portrait: a pink face with a hat.'),
    ('Autoritratto: un bambino con la testa rosa e la maglia arancione.', 'Self-portrait: a boy with a pink head and an orange top.'),
    ('Autoritratto: una bambina con i capelli castani e la maglia rosa.', 'Self-portrait: a girl with brown hair and a pink top.'),
    ('Autoritratto: un viso rosa su un corpo nero, scuro come un sasso.', 'Self-portrait: a pink face on a black body, dark as a stone.'),
    ('Autoritratto: una bambina con i capelli arancioni e la maglia verde chiaro.', 'Self-portrait: a girl with orange hair and a light green top.'),
    # 06 — il titolo a gesso è un'immagine scritta a mano: resta in italiano, con la traduzione sotto
    ('Laboratorio ritratto · sfondo nero', 'Portrait workshop · black background'),
    ('height="341" alt="Dentro di me c\'è…">', 'height="341" alt="«Dentro di me c\'è…», handwritten in chalk." lang="en">\n          <span class="dentro__traduzione">Inside me there is…</span>'),
    ('Per le classi più grandi abbiamo usato attrezzatura fotografica professionale e allestito un vero set di ritratto, con lo sfondo nero. Ogni alunno è diventato protagonista.', 'For the older classes we used professional photographic equipment and set up a real portrait studio, with a black background. Every pupil took centre stage.'),
    ("Un'occasione per osservarsi, conoscersi e scegliere come raccontarsi agli altri. Intorno al proprio ritratto, ciascuno ha completato la frase «Dentro di me c'è…» scegliendo liberamente le parole capaci di rappresentarlo. Il ritratto diventa così un'immagine di ciò che vediamo e, insieme, un racconto di ciò che siamo.",
     'A chance to observe themselves, get to know themselves and choose how to tell others who they are. Around their own portrait, each of them completed the sentence “Inside me there is…”, freely choosing the words that could represent them. The portrait becomes an image of what we see and, at the same time, a story of who we are.'),
    ("Il ritratto di una bambina stampato su un cartoncino nero, circondato dalle parole scritte a gesso: «Dentro di me c'è…».", 'The portrait of a girl printed on black card, surrounded by words written in chalk: “Inside me there is…”.'),
    ('Il ritratto di un bambino circondato da parole a gesso: simpatia, gentile, coraggioso, felicità, bellezza, orgoglio, amore.', 'The portrait of a boy surrounded by words in chalk: friendliness, kind, brave, happiness, beauty, pride, love.'),
    ('Alcune delle parole scritte dai bambini', 'Some of the words written by the children'),
    ('>libertà</li>', '>freedom</li>'), ('>felicità</li>', '>happiness</li>'), ('>coraggioso</li>', '>brave</li>'), ('>simpatia</li>', '>friendliness</li>'),
    ('>gentile</li>', '>kind</li>'), ('>bellezza</li>', '>beauty</li>'), ('>orgoglio</li>', '>pride</li>'), ('>amore</li>', '>love</li>'),
    ('Ritratto su sfondo nero, fotogramma', 'Portrait on a black background, frame'),
    ('Il provino del set con lo sfondo nero', 'The contact sheet from the black background set'),
    # 07
    ('Laboratorio ritratto · sfondo bianco', 'Portrait workshop · white background'),
    ('Ogni sogno <em>merita spazio!</em>', 'Every dream <em>deserves space!</em>'),
    ("Con lo sfondo bianco il set fotografico è diventato uno spazio dedicato all'immaginazione e alle possibilità.", 'With the white background, the photo set became a space for imagination and possibility.'),
    ('Ciascuno ha costruito il proprio ritratto, diventando per qualche istante astronauta, artista, scienziata, veterinario, fotografa, atleta o qualsiasi altra cosa desiderasse essere. Dopo lo scatto, ogni bambino ha completato il ritratto con parole e frasi scritte da lui, raccontando qualcosa del futuro che immagina per sé.',
     'Each child built their own portrait, becoming for a few moments an astronaut, an artist, a scientist, a vet, a photographer, an athlete or anything else they wished to be. After the shot, every child completed the portrait with words and sentences of their own, telling us something about the future they imagine for themselves.'),
    ('Un bambino vestito da esploratore, con cappello e giacca nera, fa il saluto; intorno ha scritto «Voglio esplorare il mondo» e disegnato una montagna con una bandiera.', 'A boy dressed as an explorer, with a hat and a black jacket, salutes; around him he has written “I want to explore the world” and drawn a mountain with a flag.'),
    ('Una bambina vestita da dottoressa, con camice e stetoscopio; accanto ha scritto «Dottoressa, voglio far stare bene gli altri» e disegnato fiori colorati.', 'A girl dressed as a doctor, with a white coat and a stethoscope; beside her she has written “Doctor, I want to make others feel well” and drawn colourful flowers.'),
    ('Un bambino con camice, stetoscopio e cartellina blu, circondato da disegni e frasi sui mestieri che immagina.', 'A boy with a white coat, a stethoscope and a blue folder, surrounded by drawings and sentences about the jobs he imagines.'),
    ('Scritta a mano su fondo nero: «Voglio aiutare le persone a stare meglio», con due stelle dorate.', 'Handwritten on black: “I want to help people feel better”, with two golden stars.'),
    ('La parola «fisioterapista» scritta in rosso sotto un mezzo sole dorato, con due stelle.', 'The word “physiotherapist” written in red under half a golden sun, with two stars.'),
    ('Ritratto in costume su sfondo bianco, fotogramma', 'Portrait in costume on a white background, frame'),
    ('Il provino del set con lo sfondo bianco', 'The contact sheet from the white background set'),
    # 08
    ('Il libro rilegato, con il dorso in tela verde: in copertina «Laboratorio di fotografia e creatività per bambini» e il serpente metà foto e metà disegno.', 'The bound book, with a green cloth spine: on the cover, “Photography and creativity workshop for children” in Italian and the snake, half photo and half drawing.'),
    ("Il libro aperto: a sinistra «Una fotografia tagliata a metà. E l'altra metà? Esiste?», a destra la ragazza con la corona di fiori, metà fotografia e metà disegno.", 'The open book: on the left “A photograph cut in half. And the other half? Does it exist?” in Italian, on the right the girl with the crown of flowers, half photograph and half drawing.'),
    ('Alla fine del percorso', 'At the end of the journey'),
    ('La fotografia è stata un punto di partenza per <em>creare, immaginare e raccontare.</em>', 'Photography was a starting point for <em>creating, imagining and telling stories.</em>'),
    ('I bambini hanno osservato, disegnato, ritagliato, colorato e reinventato ogni immagine, trasformandola in qualcosa di nuovo e personale. Il percorso si chiude con un libro che raccoglie le loro opere: un viaggio creativo fatto di curiosità, dubbi, scoperte e tanta fantasia.',
     'The children observed, drew, cut out, coloured and reinvented every image, turning it into something new and personal. The programme ends with a book that gathers their artworks: a creative journey made of curiosity, doubts, discoveries and plenty of imagination.'),
    ('Perché ogni fotografia può essere osservata in modi diversi, e ogni bambino, con il proprio sguardo, è capace di darle un significato unico.', 'Because every photograph can be looked at in different ways, and every child, with their own gaze, can give it a unique meaning.'),
    # 09
    ('</span> Percorsi</p>', '</span> Programmes</p>'),
    ('Non un anno intero: <em>un rullino alla volta.</em>', 'Not a whole year: <em>one roll of film at a time.</em>'),
    ("Il laboratorio entra a scuola per il tempo che serve, senza occupare tutto l'anno scolastico. Tre formati, da scegliere con la scuola.", 'The workshop comes into school for as long as it needs, without taking up the whole school year. Three formats, to be chosen together with the school.'),
    ('Ogni percorso ha un costo, e tante strade per sostenerlo. <a href="#sostieni">Scopri quali</a>', 'Every programme has a cost, and many ways to support it. <a href="#sostieni">Discover them</a>'),
    ('<span>pose</span>', '<span>exposures</span>'),
    ('Percorso lungo', 'Long programme'), ('>6 mesi<', '>6 months<'),
    ('Tutti gli esercizi, dalla fotografia tagliata a metà al set di ritratto, fino al libro finale.', 'All the exercises, from the photograph cut in half to the portrait set, through to the final book.'),
    ('Numero di incontri e durata da definire', 'Number and length of sessions to be defined'),
    ('Percorso breve', 'Short programme'), ('>3 mesi<', '>3 months<'),
    ('Un percorso più compatto, costruito sulla classe e sulla sua età.', 'A more compact programme, built around the class and its age.'),
    ('Esercizi inclusi e numero di incontri da definire', 'Exercises included and number of sessions to be defined'),
    ('Laboratorio intensivo', 'Intensive workshop'), ('>Un weekend<', '>One weekend<'),
    ('Due giornate per fermarsi davanti alle immagini e trasformarle.', 'Two days to pause in front of images and transform them.'),
    ('Programma e luogo da definire', 'Programme and venue to be defined'),
    # 10
    ('</span> Sostieni un percorso</p>', '</span> Support a programme</p>'),
    ('Ogni laboratorio comincia <em>da qualcuno che ci crede.</em>', 'Every workshop begins <em>with someone who believes in it.</em>'),
    ('Portare PhotoLab4Kids in classe ha un costo: dietro ogni percorso ci sono tempo, materiali e cura. Ma le strade per farlo arrivare ai bambini sono tante, e quella giusta la cerchiamo insieme.',
     "Bringing PhotoLab4Kids into the classroom has a cost: behind every programme there are time, materials and care. But there are many ways to bring it to the children, and we'll look for the right one together."),
    ('<h3>La scuola</h3>', '<h3>The school</h3>'),
    ("Lo sceglie per le sue classi e lo sostiene con i propri fondi, nell'offerta formativa o in un progetto d'istituto.", 'It chooses the workshop for its classes and supports it with its own funds, as part of the curriculum or of a school project.'),
    ('<h3>Un bando</h3>', '<h3>A public grant</h3>'),
    ('Il laboratorio può diventare parte di un progetto più grande, con i bandi nazionali ed europei come Agenda Nord. Vi aiutiamo noi a raccontarlo.', "The workshop can become part of a bigger project, through national and European grants such as Italy's Agenda Nord. We'll help you tell its story."),
    ('<h3>Uno sponsor</h3>', '<h3>A sponsor</h3>'),
    ("Una fondazione, un'azienda o un ente del territorio prende a cuore il progetto e lo offre a una o più classi.", 'A foundation, a company or a local organisation takes the project to heart and offers it to one or more classes.'),
    ('I genitori, e chi ci vuole bene', 'Parents, and friends of the project'),
    ("Un gruppo di mamme e papà che lo vorrebbe nella scuola dei propri figli, un'azienda, chiunque ci creda: ogni donazione, piccola o grande, ci avvicina a una classe.", "A group of mums and dads who would love it in their children's school, a company, anyone who believes in it: every donation, big or small, brings us closer to a class."),
    ('Ti piacerebbe vederlo nella tua scuola? Raccontaci della tua classe: al resto pensiamo insieme.', "Would you like to see it in your school? Tell us about your class: we'll work out the rest together."),
    ('PhotoLab4Kids%20nella%20mia%20scuola', 'PhotoLab4Kids%20in%20my%20school'),
    ('Chiedi informazioni e costi', 'Ask for details and costs'),
    ('Fai una donazione', 'Make a donation'),
    ('Il laboratorio di fotografia e creatività presso la scuola Rigutini di Novara è realizzato grazie al sostegno di', 'The photography and creativity workshop at the Rigutini school in Novara, Italy, is made possible by the support of'),
    # 11
    ('Ritratto in bianco e nero di Vittoria Lorenzetti, capelli ricci e braccia incrociate, su fondo scuro.', 'Black and white portrait of Vittoria Lorenzetti, curly hair and crossed arms, against a dark background.'),
    ('Chi lo ha ideato', 'Who created it'),
    ('Il laboratorio è stato ideato e progettato da Vittoria Lorenzetti, fotografa professionista specializzata in fotografia documentaria e reportage.', 'The workshop was conceived and designed by Vittoria Lorenzetti, a professional photographer specialising in documentary photography and reportage.'),
    ('Dopo la laurea in Scienze Politiche si è dedicata alla fotografia: dal 2017 al 2019 ha lavorato in India con ONG e organizzazioni locali, raccontando storie di violenza di genere e diritti umani. Dal 2020 il suo lavoro si concentra sul dialogo tra ambiente ed esseri umani e, dal 2022, documenta in Amazzonia il rapporto dei popoli indigeni con la foresta, al confine tra Colombia, Brasile e Perù.',
     'After a degree in Political Science she devoted herself to photography: from 2017 to 2019 she worked in India with NGOs and local organisations, telling stories of gender-based violence and human rights. Since 2020 her work has focused on the dialogue between the environment and human beings and, since 2022, she has been documenting the relationship between indigenous peoples and the forest in the Amazon, on the border between Colombia, Brazil and Peru.'),
    ("Ha vinto l'Italian Sustainability Photo Award ed è stata finalista al Julia Margaret Cameron Award 2023. I suoi lavori sono stati pubblicati da Vanity Fair, BBC Science Focus e Harvard Business Manager.", 'She won the Italian Sustainability Photo Award and was a finalist at the Julia Margaret Cameron Award 2023. Her work has been published by Vanity Fair, BBC Science Focus and Harvard Business Manager.'),
    # piede
    ('Portiamolo nella <em>tua</em> scuola.', "Let's bring it to <em>your</em> school."),
    ("Sei un insegnante, un dirigente scolastico, una fondazione o un'azienda? Scrivici: costruiamo insieme il percorso giusto per la classe.", "Are you a teacher, a head teacher, a foundation or a company? Write to us: we'll build the right programme for the class together."),
    ('Le opere sono dei bambini e delle bambine che hanno partecipato al laboratorio.', 'The artworks are by the children who took part in the workshop.'),
    ('Scuola e anno da indicare', 'School and year to be added'),
]

SOSTIENI = COMUNI + [
    ('Sostieni un percorso — PhotoLab4Kids', 'Support a programme — PhotoLab4Kids'),
    ('Con una donazione libera puoi aiutare PhotoLab4Kids a portare i laboratori di fotografia e creatività in altre scuole, per un numero sempre maggiore di bambini.', 'With a donation of any amount you can help PhotoLab4Kids bring its photography and creativity workshops to more schools and more and more children.'),
    ('Ogni contributo, piccolo o grande, può fare la differenza: aiutaci a portare i laboratori in altre scuole.', 'Every contribution, big or small, can make a difference: help us bring the workshops to more schools.'),
    ('PhotoLab4Kids, torna alla pagina principale', 'PhotoLab4Kids, back to the main page'),
    ('Sostieni <em>un percorso</em>', 'Support <em>a programme</em>'),
    ('La fotografia è uno strumento per guardare il mondo, imparare a osservarlo e raccontarlo.', 'Photography is a tool for looking at the world, learning to observe it and telling its story.'),
    ('PhotoLab4Kids porta la fotografia e la creatività nelle scuole, offrendo ai bambini la possibilità di sperimentare, osservare la realtà da nuovi punti di vista e sviluppare il proprio linguaggio visivo.', 'PhotoLab4Kids brings photography and creativity into schools, giving children the chance to experiment, observe reality from new points of view and develop their own visual language.'),
    ("Ogni percorso è un'occasione per imparare a guardare con curiosità, esprimersi liberamente e scoprire nuove forme di creatività.", 'Every programme is a chance to learn to look with curiosity, express yourself freely and discover new forms of creativity.'),
    ('Con il tuo contributo puoi aiutarci a portare questi laboratori in altre scuole e renderli accessibili a un numero sempre maggiore di bambini.', 'With your contribution you can help us bring these workshops to more schools and make them accessible to more and more children.'),
    ('Ogni contributo, piccolo o grande, può fare la differenza.', 'Every contribution, big or small, can make a difference.'),
    ("Si apre PayPal: l'importo lo scegli tu.", 'This opens PayPal: you choose the amount.'),
    ('Insegni e vorresti il laboratorio nella tua classe? <a href="../#sostieni">Scopri come portarlo a scuola</a>.', 'Are you a teacher who would like the workshop in your class? <a href="../#sostieni">Discover how to bring it to your school</a>.'),
    ('Preferisci un bonifico, o vuoi sostenere un intero percorso per una classe? Scrivi a', 'Would you prefer a bank transfer, or to support a whole programme for a class? Write to'),
]

# le due pagine: sorgente, destinazione, traduzioni, percorsi e scelta della lingua
PAGINE = [
    ('index.html', 'en/index.html', PRINCIPALE, [
        ('"assets/', '"../assets/'),
        ('href="sostieni/"', 'href="support/"'),
        ('<b>IT</b><a href="en/" hreflang="en" lang="en" aria-label="English version">EN</a>', '<a href="../" hreflang="it" lang="it" aria-label="Versione italiana">IT</a><b>EN</b>'),
    ], 'https://photolab4kids.it/', 'https://photolab4kids.it/en/'),
    ('sostieni/index.html', 'en/support/index.html', SOSTIENI, [
        ('"../assets/', '"../../assets/'),
        ('<b>IT</b><a href="../en/support/" hreflang="en" lang="en" aria-label="English version">EN</a>', '<a href="../../sostieni/" hreflang="it" lang="it" aria-label="Versione italiana">IT</a><b>EN</b>'),
    ], 'https://photolab4kids.it/sostieni/', 'https://photolab4kids.it/en/support/'),
]

errori = []
for sorgente, destinazione, testi, percorsi, url_it, url_en in PAGINE:
    html = re.sub(r'[ \t]*<!--.*?-->\n?', '', (DOCS / sorgente).read_text(), flags=re.S)
    # prima le frasi lunghe, così una frase breve non ne spezza una che la contiene
    for italiano, inglese in sorted(testi, key=lambda t: -len(t[0])) + percorsi:
        if italiano not in html:
            errori.append(f'{sorgente}: non trovo «{italiano[:90]}»')
        html = html.replace(italiano, inglese)
    for prima in ('rel="canonical" href="', 'property="og:url" content="'):
        html = html.replace(f'{prima}{url_it}"', f'{prima}{url_en}"')
    html = html.replace('<head>\n', '<head>\n  <!-- Pagina generata da tools/versione-inglese.py: non modificarla a mano -->\n', 1)
    arrivo = DOCS / destinazione
    arrivo.parent.mkdir(parents=True, exist_ok=True)
    arrivo.write_text(html)

if errori:
    sys.exit('Traduzioni da aggiornare:\n' + '\n'.join(errori))
print('Versione inglese aggiornata in docs/en/')
