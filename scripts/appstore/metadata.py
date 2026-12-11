"""Hadron 64's App Store listing, in every language the app ships. scripts/appstore/listing.py writes it.

Terms follow the app's own translations (scripts/l10n/translations.py, Localizable.xcstrings): mode names,
"set" and "dot" read the same here as in the game. Limits: subtitle 30, promotional text 170,
keywords 100 (comma-separated, no spaces needed), description 4000; tip name 30, description 55.
"""

MARKETING_URL = "https://hadron64.com/"
SUPPORT_URL = "https://hadron64.com/support/"
PRIVACY_URL = "https://hadron64.com/privacy/"
FEEDBACK_EMAIL = "hadron64@3pxh.com"
COPYRIGHT = "2026 Three Pixel Heart"

# App language (screenshot folder) -> App Store Connect locales.
LOCALES = {
    "en": ["en-US"], "de": ["de-DE"], "fr": ["fr-FR"], "es": ["es-ES", "es-MX"], "it": ["it"],
    "pt-BR": ["pt-BR"], "nl": ["nl-NL"], "pl": ["pl"], "ru": ["ru"], "uk": ["uk"], "tr": ["tr"],
    "vi": ["vi"], "id": ["id"], "th": ["th"], "ja": ["ja"], "ko": ["ko"], "zh-Hans": ["zh-Hans"],
    "zh-Hant": ["zh-Hant"], "hi": ["hi"], "ar": ["ar-SA"],
}

REVIEW_NOTES = (
    "Hadron 64 has no accounts or servers, and every mode is free without limits. The only purchases are three "
    "optional tips (consumables: com.hoqqanen.hadron64.tip1, tip3, tip5) on the Support sheet: tap \"Support the "
    "Game\" at the bottom of the home screen. They unlock nothing; they support the developer."
)

BETA_DESCRIPTION = (
    "A calm card game with one rule: find cards where every dot appears an even number of times. "
    "Try Free Play, the Time Trials, Training and pass-and-play Multiplayer."
)

TEXT = {
    "en": dict(
        subtitle="A quiet card game. One rule.",
        promo="Find cards where every dot appears an even number of times. Seven cards always hide a set. Can you see it?",
        keywords="puzzle,cards,set,pattern,logic,brain,match,dots,parity,math,focus,calm,offline,solitaire",
        description="""Hadron 64 is a calm card game with one rule: find cards where every dot appears an even number of times.

There are 64 cards and six dots, in three colors, solid and striped. Every combination appears once. Pick cards so that each dot shows up twice, four times or not at all, and you've found a set. Sets run from three to seven cards. Big ones are hard to see; small ones hide in plain sight.

Seven cards always hide at least one set, and every deck ends cleanly.

WAYS TO PLAY
• Free Play: clear the deck at your own pace. Hints only if you ask.
• Time Trial: Easy, Medium or Hard. Every set buys more time.
• Multiplayer: up to four players around one iPhone or iPad. Slide each set to whoever found it.
• Training: Simple Cards decks with fewer dots, the Remainder drill for reading the odd dots at a glance, and Extra Hard, with shaded backgrounds and eight cards.

EVERY FIND, TIMED
Statistics record every set: how long it took, how big it was, and how you improve deck after deck.

QUIET BY DESIGN
No ads, no accounts, no tracking. A wordless tutorial teaches the rule in four short steps. The colors come from a colorblind-safe palette, and every dot is also solid or striped, so color is never the only clue.

Every mode is free, with no limits and no ads. If you enjoy the game, an optional tip supports it.""",
    ),
    "de": dict(
        subtitle="Ein ruhiges Kartenspiel.",
        promo="Finde Karten, auf denen jeder Punkt gerade oft vorkommt. Sieben Karten verbergen immer ein Set. Siehst du es?",
        keywords="puzzle,karten,kartenspiel,set,muster,logik,denkspiel,punkte,parität,mathe,fokus,ruhig,offline",
        description="""Hadron 64 ist ein ruhiges Kartenspiel mit einer einzigen Regel: Finde Karten, auf denen jeder Punkt gerade oft vorkommt.

Es gibt 64 Karten und sechs Punkte in drei Farben, voll und gestreift. Jede Kombination kommt genau einmal vor. Wähle Karten so, dass jeder Punkt zweimal, viermal oder gar nicht auftaucht, und du hast ein Set gefunden. Sets haben drei bis sieben Karten. Große sind schwer zu sehen, kleine verstecken sich vor deinen Augen.

Sieben Karten verbergen immer mindestens ein Set, und jeder Stapel geht sauber auf.

SPIELWEISEN
• Freies Spiel: Räume den Stapel in deinem Tempo ab. Hinweise nur, wenn du fragst.
• Zeitrennen: Leicht, Mittel oder Schwer. Jedes Set bringt mehr Zeit.
• Mehrspieler: bis zu vier Spieler um ein iPhone oder iPad. Schiebt jedes Set zu dem, der es gefunden hat.
• Training: Einfache Karten mit weniger Punkten, die Rest-Übung, um die übrigen Punkte auf einen Blick zu lesen, und Extra schwer mit schattierten Hintergründen und acht Karten.

JEDER FUND GESTOPPT
Die Statistik erfasst jedes Set: wie lange es gedauert hat, wie groß es war und wie du Stapel für Stapel besser wirst.

BEWUSST RUHIG
Keine Werbung, keine Konten, kein Tracking. Ein Tutorial ohne Worte erklärt die Regel in vier kurzen Schritten. Die Farben stammen aus einer farbenblindfreundlichen Palette, und jeder Punkt ist zudem voll oder gestreift, sodass die Farbe nie der einzige Hinweis ist.

Alle Modi sind kostenlos, ohne Limits und ohne Werbung. Wenn dir das Spiel gefällt, unterstützt es ein freiwilliges Trinkgeld.""",
    ),
    "fr": dict(
        subtitle="Un jeu de cartes, une règle.",
        promo="Trouvez des cartes où chaque point apparaît un nombre pair de fois. Sept cartes cachent toujours un ensemble. Le verrez-vous ?",
        keywords="puzzle,cartes,jeu de cartes,ensemble,motif,logique,cerveau,points,parité,maths,calme,hors ligne",
        description="""Hadron 64 est un jeu de cartes calme avec une seule règle : trouvez des cartes où chaque point apparaît un nombre pair de fois.

Il y a 64 cartes et six points, en trois couleurs, pleins et rayés. Chaque combinaison apparaît une fois. Choisissez des cartes pour que chaque point apparaisse deux fois, quatre fois ou pas du tout : vous avez trouvé un ensemble. Un ensemble compte de trois à sept cartes. Les grands sont difficiles à voir ; les petits se cachent sous vos yeux.

Sept cartes cachent toujours au moins un ensemble, et chaque paquet se termine proprement.

MODES DE JEU
• Partie libre : videz le paquet à votre rythme. Des indices seulement si vous les demandez.
• Contre-la-montre : Facile, Moyen ou Difficile. Chaque ensemble rapporte du temps.
• Multijoueur : jusqu'à quatre joueurs autour d'un iPhone ou d'un iPad. Glissez chaque ensemble vers celui qui l'a trouvé.
• Entraînement : des Cartes simples avec moins de points, l'exercice Reste pour lire d'un coup d'œil les points impairs, et Extra difficile, avec fonds ombrés et huit cartes.

CHAQUE TROUVAILLE CHRONOMÉTRÉE
Les statistiques enregistrent chaque ensemble : le temps, la taille et vos progrès, paquet après paquet.

CALME PAR NATURE
Pas de pub, pas de compte, pas de pistage. Un tutoriel sans paroles enseigne la règle en quatre étapes courtes. Les couleurs viennent d'une palette adaptée aux daltoniens, et chaque point est aussi plein ou rayé : la couleur n'est jamais le seul indice.

Tous les modes sont gratuits, sans limite ni pub. Si le jeu vous plaît, un pourboire facultatif le soutient.""",
    ),
    "es": dict(
        subtitle="Un juego de cartas, una regla.",
        promo="Encuentra cartas donde cada punto aparezca un número par de veces. Siete cartas siempre esconden un conjunto. ¿Lo ves?",
        keywords="puzle,cartas,juego de cartas,conjunto,patrón,lógica,mente,puntos,paridad,mates,calma,sin conexión",
        description="""Hadron 64 es un juego de cartas tranquilo con una sola regla: encuentra cartas donde cada punto aparezca un número par de veces.

Hay 64 cartas y seis puntos, en tres colores, lisos y rayados. Cada combinación aparece una vez. Elige cartas de modo que cada punto salga dos veces, cuatro o ninguna, y habrás encontrado un conjunto. Los conjuntos tienen de tres a siete cartas. Los grandes cuestan de ver; los pequeños se esconden a plena vista.

Siete cartas siempre esconden al menos un conjunto, y cada mazo termina limpio.

FORMAS DE JUGAR
• Juego libre: vacía el mazo a tu ritmo. Pistas solo si las pides.
• Contrarreloj: Fácil, Medio o Difícil. Cada conjunto te da más tiempo.
• Multijugador: hasta cuatro jugadores alrededor de un iPhone o iPad. Desliza cada conjunto hacia quien lo encontró.
• Entrenamiento: mazos de Cartas simples con menos puntos, el ejercicio Resto para leer de un vistazo los puntos impares, y Extra difícil, con fondos sombreados y ocho cartas.

CADA HALLAZGO, CRONOMETRADO
Las estadísticas registran cada conjunto: cuánto tardaste, de qué tamaño era y cómo mejoras mazo tras mazo.

TRANQUILO POR DISEÑO
Sin anuncios, sin cuentas, sin rastreo. Un tutorial sin palabras enseña la regla en cuatro pasos cortos. Los colores vienen de una paleta apta para daltónicos, y cada punto además es liso o rayado, así que el color nunca es la única pista.

Todos los modos son gratis, sin límites ni anuncios. Si te gusta el juego, una propina opcional lo apoya.""",
    ),
    "it": dict(
        subtitle="Un gioco di carte, una regola.",
        promo="Trova le carte in cui ogni punto compare un numero pari di volte. Sette carte nascondono sempre un insieme. Riesci a vederlo?",
        keywords="puzzle,carte,gioco di carte,insieme,schema,logica,mente,punti,parità,matematica,calma,offline",
        description="""Hadron 64 è un gioco di carte rilassante con una sola regola: trova le carte in cui ogni punto compare un numero pari di volte.

Ci sono 64 carte e sei punti, in tre colori, pieni e a righe. Ogni combinazione compare una volta. Scegli le carte in modo che ogni punto compaia due volte, quattro volte o mai, e hai trovato un insieme. Un insieme va da tre a sette carte. Quelli grandi sono difficili da vedere; quelli piccoli si nascondono in bella vista.

Sette carte nascondono sempre almeno un insieme, e ogni mazzo finisce senza avanzi.

MODI DI GIOCARE
• Gioco libero: svuota il mazzo con calma. Suggerimenti solo se li chiedi.
• Contro il tempo: Facile, Medio o Difficile. Ogni insieme ti dà più tempo.
• Multigiocatore: fino a quattro giocatori intorno a un iPhone o iPad. Fai scorrere ogni insieme verso chi l'ha trovato.
• Allenamento: mazzi di Carte semplici con meno punti, l'esercizio Resto per leggere a colpo d'occhio i punti dispari, ed Extra difficile, con sfondi ombreggiati e otto carte.

OGNI SCOPERTA, CRONOMETRATA
Le statistiche registrano ogni insieme: quanto ci hai messo, quanto era grande e come migliori mazzo dopo mazzo.

SILENZIOSO PER SCELTA
Niente pubblicità, niente account, nessun tracciamento. Un tutorial senza parole insegna la regola in quattro brevi passi. I colori vengono da una palette adatta ai daltonici, e ogni punto è anche pieno o a righe, così il colore non è mai l'unico indizio.

Tutte le modalità sono gratis, senza limiti né pubblicità. Se il gioco ti piace, una mancia facoltativa lo sostiene.""",
    ),
    "pt-BR": dict(
        subtitle="Um jogo de cartas, uma regra.",
        promo="Encontre cartas em que cada ponto aparece um número par de vezes. Sete cartas sempre escondem um conjunto. Você consegue ver?",
        keywords="quebra-cabeça,cartas,baralho,conjunto,padrão,lógica,mente,pontos,paridade,matemática,calma,offline",
        description="""Hadron 64 é um jogo de cartas tranquilo com uma só regra: encontre cartas em que cada ponto aparece um número par de vezes.

São 64 cartas e seis pontos, em três cores, lisos e listrados. Cada combinação aparece uma vez. Escolha cartas para que cada ponto apareça duas vezes, quatro vezes ou nenhuma, e você encontrou um conjunto. Os conjuntos têm de três a sete cartas. Os grandes são difíceis de ver; os pequenos se escondem bem à vista.

Sete cartas sempre escondem pelo menos um conjunto, e todo baralho termina certinho.

MODOS DE JOGO
• Jogo livre: esvazie o baralho no seu ritmo. Dicas só se você pedir.
• Contra o relógio: Fácil, Médio ou Difícil. Cada conjunto rende mais tempo.
• Multijogador: até quatro jogadores em volta de um iPhone ou iPad. Deslize cada conjunto para quem o encontrou.
• Treino: baralhos de Cartas simples com menos pontos, o exercício Resto para ler os pontos ímpares num relance, e Extra difícil, com fundos sombreados e oito cartas.

CADA ACHADO, CRONOMETRADO
As estatísticas registram cada conjunto: quanto tempo levou, de que tamanho era e como você melhora a cada baralho.

CALMO POR NATUREZA
Sem anúncios, sem contas, sem rastreamento. Um tutorial sem palavras ensina a regra em quatro passos curtos. As cores vêm de uma paleta segura para daltônicos, e cada ponto também é liso ou listrado, então a cor nunca é a única pista.

Todos os modos são gratuitos, sem limites e sem anúncios. Se você gosta do jogo, uma gorjeta opcional o apoia.""",
    ),
    "nl": dict(
        subtitle="Een rustig kaartspel.",
        promo="Vind kaarten waarop elke stip een even aantal keer voorkomt. Zeven kaarten verbergen altijd een set. Zie jij hem?",
        keywords="puzzel,kaarten,kaartspel,set,patroon,logica,brein,stippen,pariteit,wiskunde,focus,rustig,offline",
        description="""Hadron 64 is een rustig kaartspel met één regel: vind kaarten waarop elke stip een even aantal keer voorkomt.

Er zijn 64 kaarten en zes stippen, in drie kleuren, effen en gestreept. Elke combinatie komt één keer voor. Kies kaarten zodat elke stip twee keer, vier keer of helemaal niet voorkomt, en je hebt een set gevonden. Sets tellen drie tot zeven kaarten. Grote zijn moeilijk te zien; kleine verstoppen zich in het volle zicht.

Zeven kaarten verbergen altijd minstens één set, en elke stapel gaat precies op.

SPELVORMEN
• Vrij spel: speel de stapel leeg in je eigen tempo. Hints alleen als je erom vraagt.
• Tijdrit: Makkelijk, Gemiddeld of Moeilijk. Elke set levert extra tijd op.
• Multiplayer: tot vier spelers rond één iPhone of iPad. Schuif elke set naar wie hem vond.
• Training: Eenvoudige kaarten met minder stippen, de Rest-oefening om de oneven stippen in één oogopslag te lezen, en Extra moeilijk, met gekleurde achtergronden en acht kaarten.

ELKE VONDST GETIMED
De statistieken houden elke set bij: hoe lang het duurde, hoe groot hij was en hoe je stapel na stapel beter wordt.

RUSTIG VAN OPZET
Geen advertenties, geen accounts, geen tracking. Een tutorial zonder woorden leert je de regel in vier korte stappen. De kleuren komen uit een kleurenblindvriendelijk palet, en elke stip is ook effen of gestreept, dus kleur is nooit de enige aanwijzing.

Alle spelvormen zijn gratis, zonder limieten en zonder advertenties. Vind je het spel leuk, dan steunt een vrijwillige fooi het.""",
    ),
    "pl": dict(
        subtitle="Spokojna gra w karty.",
        promo="Znajdź karty, na których każda kropka występuje parzystą liczbę razy. Siedem kart zawsze kryje zestaw. Widzisz go?",
        keywords="łamigłówka,karty,gra karciana,zestaw,wzór,logika,umysł,kropki,parzystość,matematyka,spokój,offline",
        description="""Hadron 64 to spokojna gra karciana z jedną zasadą: znajdź karty, na których każda kropka występuje parzystą liczbę razy.

Jest 64 karty i sześć kropek w trzech kolorach, pełnych i w paski. Każda kombinacja występuje raz. Wybierz karty tak, by każda kropka pojawiła się dwa razy, cztery razy albo wcale, i masz zestaw. Zestaw liczy od trzech do siedmiu kart. Duże trudno dostrzec; małe chowają się na widoku.

Siedem kart zawsze kryje co najmniej jeden zestaw, a każda talia kończy się bez reszty.

TRYBY GRY
• Gra swobodna: opróżnij talię we własnym tempie. Podpowiedzi tylko na życzenie.
• Na czas: Łatwy, Średni lub Trudny. Każdy zestaw daje więcej czasu.
• Multiplayer: do czterech graczy wokół jednego iPhone'a lub iPada. Przesuń każdy zestaw do tego, kto go znalazł.
• Trening: talie Proste karty z mniejszą liczbą kropek, ćwiczenie Reszta, by od razu odczytać nieparzyste kropki, oraz Bardzo trudny, z cieniowanym tłem i ośmioma kartami.

KAŻDE ZNALEZISKO NA CZAS
Statystyki zapisują każdy zestaw: ile trwał, jak był duży i jak poprawiasz się z talii na talię.

SPOKÓJ Z ZAŁOŻENIA
Bez reklam, bez kont, bez śledzenia. Samouczek bez słów uczy zasady w czterech krótkich krokach. Kolory pochodzą z palety przyjaznej daltonistom, a każda kropka jest też pełna lub w paski, więc kolor nigdy nie jest jedyną wskazówką.

Wszystkie tryby są darmowe, bez limitów i reklam. Jeśli gra ci się podoba, możesz ją wesprzeć dobrowolnym napiwkiem.""",
    ),
    "ru": dict(
        subtitle="Спокойная карточная игра",
        promo="Найдите карты, на которых каждая точка встречается чётное число раз. В семи картах всегда есть набор. Видите его?",
        keywords="головоломка,карты,карточная,набор,узор,логика,мозг,точки,чётность,математика,спокойно,офлайн",
        description="""Hadron 64 — спокойная карточная игра с одним правилом: найдите карты, на которых каждая точка встречается чётное число раз.

В колоде 64 карты и шесть точек трёх цветов, сплошных и полосатых. Каждое сочетание встречается один раз. Выберите карты так, чтобы каждая точка появилась дважды, четыре раза или ни разу, — и вы нашли набор. В наборе от трёх до семи карт. Большие трудно заметить, а маленькие прячутся на виду.

В семи картах всегда есть хотя бы один набор, и каждая колода заканчивается без остатка.

РЕЖИМЫ
• Свободная игра: разберите колоду в своём темпе. Подсказки — только по запросу.
• На время: легко, средне или сложно. Каждый набор даёт больше времени.
• Мультиплеер: до четырёх игроков вокруг одного iPhone или iPad. Отдайте каждый набор тому, кто его нашёл.
• Тренировка: Простые карты с меньшим числом точек, упражнение «Остаток», чтобы с одного взгляда видеть нечётные точки, и «Очень сложно» с затенённым фоном и восемью картами.

КАЖДАЯ НАХОДКА — С ВРЕМЕНЕМ
Статистика записывает каждый набор: сколько времени он занял, какого был размера и как вы растёте от колоды к колоде.

ТИШИНА КАК ПРИНЦИП
Без рекламы, без аккаунтов, без слежки. Обучение без слов объясняет правило за четыре коротких шага. Цвета взяты из палитры, удобной при дальтонизме, а каждая точка ещё и сплошная или полосатая, так что цвет никогда не единственная подсказка.

Все режимы бесплатны, без ограничений и рекламы. Если игра вам нравится, её можно поддержать чаевыми.""",
    ),
    "uk": dict(
        subtitle="Спокійна карткова гра",
        promo="Знайдіть карти, на яких кожна точка трапляється парну кількість разів. Сім карт завжди ховають набір. Бачите його?",
        keywords="головоломка,карти,карткова,набір,візерунок,логіка,мозок,точки,парність,математика,спокій,офлайн",
        description="""Hadron 64 — спокійна карткова гра з одним правилом: знайдіть карти, на яких кожна точка трапляється парну кількість разів.

У колоді 64 карти й шість точок трьох кольорів, суцільних і смугастих. Кожне поєднання трапляється один раз. Виберіть карти так, щоб кожна точка з'явилася двічі, чотири рази або жодного разу, — і ви знайшли набір. У наборі від трьох до семи карт. Великі важко помітити, а малі ховаються на видноті.

Сім карт завжди ховають щонайменше один набір, і кожна колода закінчується без залишку.

РЕЖИМИ
• Вільна гра: розберіть колоду у своєму темпі. Підказки — лише на прохання.
• На час: легко, середньо чи складно. Кожен набір дає більше часу.
• Мультиплеєр: до чотирьох гравців навколо одного iPhone чи iPad. Посуньте кожен набір тому, хто його знайшов.
• Тренування: Прості карти з меншою кількістю точок, вправа «Залишок», щоб з одного погляду бачити непарні точки, і «Дуже складно» із затіненим фоном і вісьмома картами.

КОЖНА ЗНАХІДКА — З ЧАСОМ
Статистика записує кожен набір: скільки часу він забрав, якого був розміру і як ви кращаєте від колоди до колоди.

ТИША ЯК ПРИНЦИП
Без реклами, без акаунтів, без стеження. Навчання без слів пояснює правило за чотири короткі кроки. Кольори взято з палітри, зручної при дальтонізмі, а кожна точка ще й суцільна чи смугаста, тож колір ніколи не єдина підказка.

Усі режими безкоштовні, без обмежень і реклами. Якщо гра вам до вподоби, її можна підтримати чайовими.""",
    ),
    "tr": dict(
        subtitle="Sakin bir kart oyunu.",
        promo="Her noktanın çift sayıda göründüğü kartları bul. Yedi kart her zaman bir set saklar. Görebilecek misin?",
        keywords="bulmaca,kart,kart oyunu,set,desen,mantık,zeka,nokta,parite,matematik,odak,sakin,çevrimdışı",
        description="""Hadron 64, tek kurallı sakin bir kart oyunu: her noktanın çift sayıda göründüğü kartları bul.

64 kart ve altı nokta var; üç renk, düz ve çizgili. Her kombinasyon bir kez yer alır. Kartları her nokta iki kez, dört kez ya da hiç görünmeyecek şekilde seç: bir set buldun. Setler üç ile yedi kart arasıdır. Büyükleri görmek zordur; küçükleri göz önünde saklanır.

Yedi kart her zaman en az bir set saklar ve her deste tam olarak biter.

OYUN BİÇİMLERİ
• Serbest Oyun: desteyi kendi hızında bitir. İpucu yalnızca istersen.
• Zamana Karşı: Kolay, Orta veya Zor. Her set daha fazla süre kazandırır.
• Çok Oyunculu: tek bir iPhone ya da iPad etrafında dört oyuncuya kadar. Her seti bulan kişiye kaydır.
• Antrenman: daha az noktalı Basit Kartlar desteleri, tek noktaları bir bakışta okumak için Kalan alıştırması ve gölgeli arka planlı, sekiz kartlı Ekstra Zor.

HER BULUŞ ÖLÇÜLÜR
İstatistikler her seti kaydeder: ne kadar sürdüğünü, ne kadar büyük olduğunu ve desteden desteye nasıl geliştiğini.

BİLİNÇLİ OLARAK SADE
Reklam yok, hesap yok, takip yok. Kelimesiz bir eğitim kuralı dört kısa adımda öğretir. Renkler renk körlüğüne uygun bir paletten gelir ve her nokta ayrıca düz ya da çizgilidir; renk asla tek ipucu değildir.

Tüm modlar ücretsiz; sınır yok, reklam yok. Oyunu beğendiysen isteğe bağlı bir bahşişle destekleyebilirsin.""",
    ),
    "vi": dict(
        subtitle="Trò chơi bài tĩnh lặng.",
        promo="Tìm các lá bài mà mỗi chấm xuất hiện một số chẵn lần. Bảy lá bài luôn ẩn một bộ. Bạn có thấy không?",
        keywords="giải đố,bài,trò chơi bài,bộ,mẫu,logic,trí tuệ,chấm,chẵn lẻ,toán,tập trung,thư giãn,ngoại tuyến",
        description="""Hadron 64 là trò chơi bài nhẹ nhàng với một luật duy nhất: tìm các lá bài mà mỗi chấm xuất hiện một số chẵn lần.

Có 64 lá bài và sáu chấm, ba màu, đặc và sọc. Mỗi tổ hợp xuất hiện một lần. Chọn các lá sao cho mỗi chấm xuất hiện hai lần, bốn lần hoặc không lần nào, và bạn đã tìm được một bộ. Mỗi bộ có từ ba đến bảy lá. Bộ lớn khó thấy; bộ nhỏ lại ẩn ngay trước mắt.

Bảy lá bài luôn ẩn ít nhất một bộ, và mỗi bộ bài đều kết thúc gọn gàng.

CÁCH CHƠI
• Chơi tự do: dọn hết bộ bài theo nhịp của bạn. Chỉ gợi ý khi bạn hỏi.
• Đua thời gian: Dễ, Vừa hoặc Khó. Mỗi bộ cho thêm thời gian.
• Nhiều người: tối đa bốn người quanh một iPhone hoặc iPad. Vuốt mỗi bộ về phía người đã tìm ra.
• Luyện tập: Bài đơn giản với ít chấm hơn, bài tập Phần dư để đọc các chấm lẻ trong nháy mắt, và Siêu khó với nền tô bóng và tám lá.

MỖI LẦN TÌM ĐỀU ĐƯỢC TÍNH GIỜ
Thống kê ghi lại mọi bộ: mất bao lâu, lớn cỡ nào và bạn tiến bộ ra sao qua từng bộ bài.

TĨNH LẶNG CÓ CHỦ ĐÍCH
Không quảng cáo, không tài khoản, không theo dõi. Hướng dẫn không lời dạy luật chơi trong bốn bước ngắn. Màu sắc lấy từ bảng màu thân thiện với người mù màu, và mỗi chấm còn đặc hoặc sọc, nên màu không bao giờ là manh mối duy nhất.

Mọi chế độ đều miễn phí, không giới hạn và không quảng cáo. Nếu bạn thích trò chơi, có thể ủng hộ bằng một khoản tip tùy ý.""",
    ),
    "id": dict(
        subtitle="Game kartu yang tenang.",
        promo="Temukan kartu yang setiap titiknya muncul dalam jumlah genap. Tujuh kartu selalu menyembunyikan satu set. Bisakah kamu melihatnya?",
        keywords="puzzle,kartu,permainan kartu,set,pola,logika,otak,titik,paritas,matematika,fokus,tenang,offline",
        description="""Hadron 64 adalah game kartu yang tenang dengan satu aturan: temukan kartu yang setiap titiknya muncul dalam jumlah genap.

Ada 64 kartu dan enam titik, dalam tiga warna, polos dan bergaris. Setiap kombinasi muncul sekali. Pilih kartu sehingga setiap titik muncul dua kali, empat kali, atau tidak sama sekali, dan kamu menemukan satu set. Satu set berisi tiga sampai tujuh kartu. Set besar sulit dilihat; set kecil bersembunyi di depan mata.

Tujuh kartu selalu menyembunyikan setidaknya satu set, dan setiap dek selesai dengan rapi.

CARA BERMAIN
• Main Bebas: habiskan dek dengan santai. Petunjuk hanya jika kamu minta.
• Lawan Waktu: Mudah, Sedang, atau Sulit. Setiap set menambah waktu.
• Multipemain: hingga empat pemain di sekitar satu iPhone atau iPad. Geser setiap set ke orang yang menemukannya.
• Latihan: dek Kartu Sederhana dengan lebih sedikit titik, latihan Sisa untuk membaca titik ganjil sekilas, dan Ekstra Sulit dengan latar berbayang dan delapan kartu.

SETIAP TEMUAN DIUKUR WAKTUNYA
Statistik mencatat setiap set: berapa lama, seberapa besar, dan bagaimana kamu makin cepat dari dek ke dek.

TENANG SEJAK AWAL
Tanpa iklan, tanpa akun, tanpa pelacakan. Tutorial tanpa kata mengajarkan aturannya dalam empat langkah singkat. Warnanya dari palet yang ramah buta warna, dan setiap titik juga polos atau bergaris, jadi warna tak pernah jadi satu-satunya petunjuk.

Semua mode gratis, tanpa batas dan tanpa iklan. Jika kamu suka game ini, tip opsional akan mendukungnya.""",
    ),
    "th": dict(
        subtitle="เกมการ์ดสงบ ๆ กติกาเดียว",
        promo="หาการ์ดที่ทุกจุดปรากฏเป็นจำนวนคู่ การ์ดเจ็ดใบซ่อนชุดไว้เสมอ คุณมองเห็นไหม?",
        keywords="ปริศนา,การ์ด,เกมการ์ด,ชุด,รูปแบบ,ตรรกะ,ฝึกสมอง,จุด,คู่คี่,คณิต,สมาธิ,ผ่อนคลาย,ออฟไลน์",
        description="""Hadron 64 เป็นเกมการ์ดสงบ ๆ ที่มีกติกาเดียว: หาการ์ดที่ทุกจุดปรากฏเป็นจำนวนคู่

มีการ์ด 64 ใบและจุดหกจุด สามสี แบบทึบและแบบลาย ทุกการผสมปรากฏครั้งเดียว เลือกการ์ดให้แต่ละจุดปรากฏสองครั้ง สี่ครั้ง หรือไม่ปรากฏเลย แล้วคุณก็พบชุดแล้ว ชุดหนึ่งมีการ์ดสามถึงเจ็ดใบ ชุดใหญ่มองเห็นยาก ชุดเล็กซ่อนอยู่ตรงหน้า

การ์ดเจ็ดใบซ่อนชุดไว้อย่างน้อยหนึ่งชุดเสมอ และทุกสำรับจบลงอย่างพอดี

วิธีเล่น
• เล่นอิสระ: เคลียร์สำรับตามจังหวะของคุณ มีคำใบ้เฉพาะเมื่อขอ
• แข่งกับเวลา: ง่าย ปานกลาง หรือยาก ทุกชุดที่พบได้เวลาเพิ่ม
• หลายผู้เล่น: สูงสุดสี่คนรอบ iPhone หรือ iPad เครื่องเดียว ปัดแต่ละชุดไปหาคนที่หาเจอ
• ฝึกซ้อม: สำรับการ์ดง่ายที่มีจุดน้อยลง แบบฝึกเศษเพื่ออ่านจุดที่เหลือในพริบตา และยากพิเศษที่มีพื้นหลังแรเงาและการ์ดแปดใบ

ทุกการค้นพบถูกจับเวลา
สถิติบันทึกทุกชุด: ใช้เวลาเท่าไร ใหญ่แค่ไหน และคุณพัฒนาขึ้นอย่างไรในแต่ละสำรับ

เงียบสงบโดยตั้งใจ
ไม่มีโฆษณา ไม่มีบัญชี ไม่มีการติดตาม บทสอนแบบไม่ใช้คำพูดสอนกติกาในสี่ขั้นสั้น ๆ สีมาจากชุดสีที่เป็นมิตรกับผู้ที่ตาบอดสี และทุกจุดยังเป็นแบบทึบหรือแบบลาย สีจึงไม่ใช่เบาะแสเดียว

ทุกโหมดเล่นฟรี ไม่มีขีดจำกัดและไม่มีโฆษณา ถ้าคุณชอบเกมนี้ สามารถสนับสนุนด้วยทิปได้ตามใจ""",
    ),
    "ja": dict(
        subtitle="ルールはひとつ。静かなカードゲーム",
        promo="どの点も偶数回ずつ現れるカードの組を見つけよう。7枚のカードには必ずセットがひそんでいます。見つけられますか？",
        keywords="パズル,カード,カードゲーム,セット,パターン,論理,脳トレ,点,偶数,数学,集中,癒し,オフライン",
        description="""Hadron 64 は、ルールがひとつだけの静かなカードゲームです。どの点も偶数回ずつ現れるカードの組を見つけましょう。

カードは64枚、点は6つ。3色で、塗りつぶしとしま模様があります。どの組み合わせも1枚ずつ。それぞれの点が2回、4回、または0回になるようにカードを選べば、セットの完成です。セットは3枚から7枚。大きいセットは見つけにくく、小さいセットは目の前に隠れています。

7枚のカードには必ずセットがひとつ以上あり、どのデッキもきれいに終わります。

遊び方
• フリープレイ：自分のペースでデッキを片づけよう。ヒントは頼んだときだけ。
• タイムアタック：かんたん、ふつう、むずかしい。セットを見つけるたびに時間が増えます。
• マルチプレイ：1台のiPhoneやiPadを囲んで最大4人。見つけた人のほうへセットをスライド。
• トレーニング：点の少ないシンプルカード、余りの点をひと目で読む「余り」ドリル、背景つきで8枚のエクストラハード。

すべての発見をタイム計測
統計はすべてのセットを記録します。かかった時間、セットの大きさ、デッキごとの上達ぶり。

静けさを大切に
広告なし、アカウントなし、トラッキングなし。言葉のないチュートリアルが4つの短いステップでルールを教えます。色は色覚の違いに配慮したパレットから選び、どの点も塗りつぶしかしま模様なので、色だけが手がかりになることはありません。

すべてのモードが無料で、制限も広告もありません。気に入ったら、任意のチップでゲームを応援できます。""",
    ),
    "ko": dict(
        subtitle="규칙은 하나. 조용한 카드 게임",
        promo="모든 점이 짝수 번씩 나오는 카드를 찾으세요. 카드 7장에는 항상 세트가 숨어 있습니다. 보이나요?",
        keywords="퍼즐,카드,카드게임,세트,패턴,논리,두뇌,점,짝수,수학,집중,힐링,오프라인",
        description="""Hadron 64는 규칙이 하나뿐인 차분한 카드 게임입니다. 모든 점이 짝수 번씩 나오는 카드를 찾으세요.

카드는 64장, 점은 여섯 개, 색은 세 가지이며 채운 점과 줄무늬 점이 있습니다. 모든 조합이 한 번씩 나옵니다. 각 점이 두 번, 네 번, 또는 한 번도 나오지 않도록 카드를 고르면 세트를 찾은 것입니다. 세트는 3장부터 7장까지. 큰 세트는 보기 어렵고, 작은 세트는 눈앞에 숨어 있습니다.

카드 7장에는 항상 세트가 하나 이상 있으며, 모든 덱은 깔끔하게 끝납니다.

플레이 방법
• 자유 플레이: 내 속도로 덱을 비우세요. 힌트는 원할 때만.
• 타임 어택: 쉬움, 보통, 어려움. 세트를 찾을 때마다 시간이 늘어납니다.
• 멀티플레이: iPhone이나 iPad 한 대를 두고 최대 4명. 세트를 찾은 사람 쪽으로 밀어 주세요.
• 훈련: 점이 적은 간단한 카드 덱, 남는 점을 한눈에 읽는 나머지 연습, 음영 배경에 카드 8장인 익스트림.

모든 발견을 시간으로
통계가 모든 세트를 기록합니다. 걸린 시간, 세트의 크기, 덱마다 나아지는 모습까지.

조용하게, 의도적으로
광고 없음, 계정 없음, 추적 없음. 말 없는 튜토리얼이 네 단계로 규칙을 알려 줍니다. 색은 색각 이상을 배려한 팔레트에서 골랐고, 모든 점은 채운 점이나 줄무늬 점이기도 해서 색만이 단서가 되는 일은 없습니다.

모든 모드가 무료이며 제한도 광고도 없습니다. 게임이 마음에 드셨다면 선택적인 팁으로 응원할 수 있습니다.""",
    ),
    "zh-Hans": dict(
        subtitle="一条规则，一款安静的卡牌游戏",
        promo="找出每个点都出现偶数次的一组卡牌。七张牌中总藏着一组。你能看出来吗？",
        keywords="益智,卡牌,纸牌,组,图案,逻辑,烧脑,点,奇偶,数学,专注,放松,离线,解谜",
        description="""Hadron 64 是一款只有一条规则的安静卡牌游戏：找出每个点都出现偶数次的一组卡牌。

共有 64 张牌和六个点，三种颜色，实心和条纹。每种组合恰好出现一次。选出卡牌，让每个点出现两次、四次或一次都不出现，你就找到了一组。每组有三到七张牌。大的组难以发现，小的组就藏在眼前。

七张牌中总有至少一组，每副牌都会干净利落地结束。

玩法
• 自由模式：按自己的节奏清空牌堆。只在你需要时才给提示。
• 计时赛：简单、中等或困难。每找到一组都能多得时间。
• 多人：最多四人围着一台 iPhone 或 iPad。把每组滑给找到它的人。
• 训练：点更少的简单卡牌、一眼读出剩余单数点的余数练习，以及带阴影背景、八张牌的超难模式。

每次发现都计时
统计记录每一组：用了多久、有多大，以及你如何一副比一副更快。

刻意的安静
没有广告，没有账号，没有追踪。无文字教程用四个简短步骤教会规则。颜色来自对色盲友好的配色，每个点还分实心或条纹，颜色从来不是唯一线索。

所有模式全部免费，没有限制，也没有广告。如果你喜欢这款游戏，可以自愿打赏支持。""",
    ),
    "zh-Hant": dict(
        subtitle="一條規則，一款安靜的卡牌遊戲",
        promo="找出每個點都出現偶數次的一組卡牌。七張牌中總藏著一組。你看得出來嗎？",
        keywords="益智,卡牌,紙牌,組,圖案,邏輯,燒腦,點,奇偶,數學,專注,放鬆,離線,解謎",
        description="""Hadron 64 是一款只有一條規則的安靜卡牌遊戲：找出每個點都出現偶數次的一組卡牌。

共有 64 張牌和六個點，三種顏色，實心和條紋。每種組合恰好出現一次。選出卡牌，讓每個點出現兩次、四次或一次都不出現，你就找到了一組。每組有三到七張牌。大的組難以發現，小的組就藏在眼前。

七張牌中總有至少一組，每副牌都會乾淨俐落地結束。

玩法
• 自由模式：按自己的節奏清空牌堆。只在你需要時才給提示。
• 計時賽：簡單、中等或困難。每找到一組都能多得時間。
• 多人：最多四人圍著一台 iPhone 或 iPad。把每組滑給找到它的人。
• 訓練：點更少的簡單卡牌、一眼讀出剩餘單數點的餘數練習，以及帶陰影背景、八張牌的超難模式。

每次發現都計時
統計記錄每一組：用了多久、有多大，以及你如何一副比一副更快。

刻意的安靜
沒有廣告，沒有帳號，沒有追蹤。無文字教學用四個簡短步驟教會規則。顏色來自對色盲友善的配色，每個點還分實心或條紋，顏色從來不是唯一線索。

所有模式全部免費，沒有限制，也沒有廣告。如果你喜歡這款遊戲，可以自願打賞支持。""",
    ),
    "hi": dict(
        subtitle="एक नियम, एक शांत कार्ड गेम",
        promo="ऐसे कार्ड ढूँढें जिनमें हर बिंदु सम संख्या में आए। सात कार्डों में हमेशा एक सेट छिपा होता है। क्या आप उसे देख सकते हैं?",
        keywords="पहेली,कार्ड,कार्ड गेम,सेट,पैटर्न,तर्क,दिमाग,बिंदु,सम,गणित,ध्यान,शांत,ऑफ़लाइन",
        description="""Hadron 64 एक शांत कार्ड गेम है जिसमें एक ही नियम है: ऐसे कार्ड ढूँढें जिनमें हर बिंदु सम संख्या में आए।

इसमें 64 कार्ड और छह बिंदु हैं, तीन रंगों में, भरे हुए और धारीदार। हर संयोजन एक बार आता है। कार्ड ऐसे चुनें कि हर बिंदु दो बार, चार बार या एक बार भी न आए, और आपको एक सेट मिल गया। सेट में तीन से सात कार्ड होते हैं। बड़े सेट देखना मुश्किल है; छोटे सेट आँखों के सामने छिपे रहते हैं।

सात कार्डों में हमेशा कम से कम एक सेट होता है, और हर डेक साफ़-सुथरे ढंग से ख़त्म होता है।

खेलने के तरीके
• फ़्री प्ले: अपनी रफ़्तार से डेक ख़ाली करें। संकेत सिर्फ़ माँगने पर।
• टाइम ट्रायल: आसान, मध्यम या कठिन। हर सेट से और समय मिलता है।
• मल्टीप्लेयर: एक iPhone या iPad के चारों ओर चार खिलाड़ी तक। हर सेट उसी की ओर खिसकाएँ जिसने उसे ढूँढा।
• अभ्यास: कम बिंदुओं वाले सरल कार्ड, बचे हुए विषम बिंदुओं को एक नज़र में पढ़ने के लिए शेष अभ्यास, और छायांकित पृष्ठभूमि व आठ कार्डों वाला अति कठिन।

हर खोज का समय दर्ज
आँकड़े हर सेट दर्ज करते हैं: कितना समय लगा, वह कितना बड़ा था, और आप डेक दर डेक कैसे बेहतर हो रहे हैं।

सोच-समझकर शांत
कोई विज्ञापन नहीं, कोई खाता नहीं, कोई ट्रैकिंग नहीं। बिना शब्दों का ट्यूटोरियल चार छोटे चरणों में नियम सिखाता है। रंग रंग-दृष्टि-दोष के अनुकूल पैलेट से लिए गए हैं, और हर बिंदु भरा हुआ या धारीदार भी है, इसलिए रंग कभी अकेला संकेत नहीं होता।

सभी मोड मुफ़्त हैं, बिना किसी सीमा और विज्ञापन के। अगर आपको गेम पसंद आए, तो आप चाहें तो टिप देकर इसका साथ दे सकते हैं।""",
    ),
    "ar": dict(
        subtitle="لعبة بطاقات هادئة بقاعدة واحدة",
        promo="اعثر على بطاقات تظهر فيها كل نقطة عددًا زوجيًا من المرات. سبع بطاقات تخفي دائمًا مجموعة. هل تراها؟",
        keywords="ألغاز,بطاقات,لعبة ورق,مجموعة,نمط,منطق,ذكاء,نقاط,زوجي,رياضيات,تركيز,هدوء,بدون إنترنت",
        description="""Hadron 64 لعبة بطاقات هادئة بقاعدة واحدة: اعثر على بطاقات تظهر فيها كل نقطة عددًا زوجيًا من المرات.

هناك 64 بطاقة وست نقاط بثلاثة ألوان، مصمتة ومخططة. تظهر كل تركيبة مرة واحدة. اختر بطاقات بحيث تظهر كل نقطة مرتين أو أربع مرات أو لا تظهر أبدًا، وتكون قد وجدت مجموعة. تتكون المجموعة من ثلاث إلى سبع بطاقات. الكبيرة يصعب رؤيتها، والصغيرة تختبئ أمام عينيك.

تخفي سبع بطاقات دائمًا مجموعة واحدة على الأقل، وتنتهي كل رزمة دون بقايا.

طرق اللعب
• لعب حر: أفرغ الرزمة على مهلك. لا تلميحات إلا إذا طلبت.
• ضد الساعة: سهل أو متوسط أو صعب. كل مجموعة تمنحك وقتًا إضافيًا.
• عدة لاعبين: حتى أربعة لاعبين حول iPhone أو iPad واحد. اسحب كل مجموعة نحو من وجدها.
• تدريب: رزم البطاقات البسيطة بنقاط أقل، وتمرين الباقي لقراءة النقاط الفردية بنظرة واحدة، وصعب جدًا بخلفيات مظللة وثماني بطاقات.

كل اكتشاف بتوقيته
تسجل الإحصاءات كل مجموعة: كم استغرقت، وما حجمها، وكيف تتحسن من رزمة إلى أخرى.

هادئة عن قصد
بلا إعلانات ولا حسابات ولا تتبع. شرح بلا كلمات يعلّم القاعدة في أربع خطوات قصيرة. الألوان من لوحة مناسبة لعمى الألوان، وكل نقطة أيضًا مصمتة أو مخططة، فلا يكون اللون الدليل الوحيد أبدًا.

كل الأوضاع مجانية، بلا حدود ولا إعلانات. إن أعجبتك اللعبة، يمكنك دعمها ببقشيش اختياري.""",
    ),
}

LIMITS = {"subtitle": 30, "promo": 170, "keywords": 100, "description": 4000}

# Tips: (product id suffix, US price, reference name). Names and descriptions per language, cheapest first.
TIP_PRODUCTS = [("tip1", "1.0", "Tip $1"), ("tip3", "3.0", "Tip $3"), ("tip5", "5.0", "Tip $5")]
TIP_LIMITS = {"name": 30, "description": 55}
TIPS = {
    "en": (("A Small Set", "A Big Set", "A Full Deck"), ("A small tip to support the game.", "A generous tip to support the game.", "A big tip to support the game.")),
    "de": (("Ein kleines Set", "Ein großes Set", "Ein volles Deck"), ("Ein kleines Trinkgeld für das Spiel.", "Ein großzügiges Trinkgeld für das Spiel.", "Ein großes Trinkgeld für das Spiel.")),
    "fr": (("Un petit ensemble", "Un grand ensemble", "Un paquet complet"), ("Un petit pourboire pour soutenir le jeu.", "Un pourboire généreux pour soutenir le jeu.", "Un gros pourboire pour soutenir le jeu.")),
    "es": (("Un conjunto pequeño", "Un conjunto grande", "Un mazo completo"), ("Una pequeña propina para apoyar el juego.", "Una propina generosa para apoyar el juego.", "Una gran propina para apoyar el juego.")),
    "it": (("Un piccolo insieme", "Un grande insieme", "Un mazzo completo"), ("Una piccola mancia per sostenere il gioco.", "Una mancia generosa per sostenere il gioco.", "Una grande mancia per sostenere il gioco.")),
    "pt-BR": (("Um conjunto pequeno", "Um conjunto grande", "Um baralho completo"), ("Uma pequena gorjeta para apoiar o jogo.", "Uma gorjeta generosa para apoiar o jogo.", "Uma grande gorjeta para apoiar o jogo.")),
    "nl": (("Een kleine set", "Een grote set", "Een volle stapel"), ("Een kleine fooi om het spel te steunen.", "Een royale fooi om het spel te steunen.", "Een grote fooi om het spel te steunen.")),
    "pl": (("Mały zestaw", "Duży zestaw", "Pełna talia"), ("Mały napiwek na wsparcie gry.", "Hojny napiwek na wsparcie gry.", "Duży napiwek na wsparcie gry.")),
    "ru": (("Маленький набор", "Большой набор", "Полная колода"), ("Небольшие чаевые в поддержку игры.", "Щедрые чаевые в поддержку игры.", "Большие чаевые в поддержку игры.")),
    "uk": (("Малий набір", "Великий набір", "Повна колода"), ("Невеликі чайові на підтримку гри.", "Щедрі чайові на підтримку гри.", "Великі чайові на підтримку гри.")),
    "tr": (("Küçük Bir Set", "Büyük Bir Set", "Tam Bir Deste"), ("Oyunu desteklemek için küçük bir bahşiş.", "Oyunu desteklemek için cömert bir bahşiş.", "Oyunu desteklemek için büyük bir bahşiş.")),
    "vi": (("Một bộ nhỏ", "Một bộ lớn", "Cả bộ bài"), ("Một khoản tip nhỏ để ủng hộ trò chơi.", "Một khoản tip hào phóng để ủng hộ trò chơi.", "Một khoản tip lớn để ủng hộ trò chơi.")),
    "id": (("Set Kecil", "Set Besar", "Dek Penuh"), ("Tip kecil untuk mendukung game ini.", "Tip murah hati untuk mendukung game ini.", "Tip besar untuk mendukung game ini.")),
    "th": (("ชุดเล็ก", "ชุดใหญ่", "สำรับเต็ม"), ("ทิปเล็ก ๆ เพื่อสนับสนุนเกม", "ทิปใจดีเพื่อสนับสนุนเกม", "ทิปก้อนใหญ่เพื่อสนับสนุนเกม")),
    "ja": (("小さなセット", "大きなセット", "フルデッキ"), ("ゲームを応援する小さなチップ。", "ゲームを応援する気前のいいチップ。", "ゲームを応援する大きなチップ。")),
    "ko": (("작은 세트", "큰 세트", "풀 덱"), ("게임을 응원하는 작은 팁.", "게임을 응원하는 넉넉한 팁.", "게임을 응원하는 큰 팁.")),
    "zh-Hans": (("小小一组", "大大一组", "整副牌"), ("一点小打赏，支持这款游戏。", "一份慷慨的打赏，支持这款游戏。", "一份大大的打赏，支持这款游戏。")),
    "zh-Hant": (("小小一組", "大大一組", "整副牌"), ("一點小打賞，支持這款遊戲。", "一份慷慨的打賞，支持這款遊戲。", "一份大大的打賞，支持這款遊戲。")),
    "hi": (("छोटा सेट", "बड़ा सेट", "पूरा डेक"), ("गेम के समर्थन में एक छोटी टिप।", "गेम के समर्थन में एक उदार टिप।", "गेम के समर्थन में एक बड़ी टिप।")),
    "ar": (("مجموعة صغيرة", "مجموعة كبيرة", "رزمة كاملة"), ("بقشيش صغير لدعم اللعبة.", "بقشيش سخي لدعم اللعبة.", "بقشيش كبير لدعم اللعبة.")),
}
