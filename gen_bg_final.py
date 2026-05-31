import os

SRC = "/Users/sss/radioactive/aider/pdfchipper/FALTER/falter-de"
DST = "/Users/sss/radioactive/aider/pdfchipper/FALTER/falter-bg"

os.makedirs(DST, exist_ok=True)

# Only translate specific multi-word euphemisms and proper names
# NEVER include single common German words that could match HTML attributes
MAPPINGS = [
    # --- EUPHEMISMS (long phrases first, then shorter) ---
    ("Person mit unangemessenem Interesse an Minderjährigen", "лице с неподобаващ интерес към непълнолетни"),
    ("Person mit unangemessenem Verhalten gegenüber Kindern", "лице с неподобаващо поведение спрямо деца"),
    ("mit unangemessenem Interesse an Minderjährigen", "с неподобаващ интерес към непълнолетни"),
    ("mutmaßlich mit unangemessenem Interesse an Minderjährigen", "предполагаемо лице с неподобаващ интерес към непълнолетни"),
    ("unangemessenen Handlungen und unangemessene Behandlung", "неподобаващи действия и неподобаващо отношение"),
    ("unangemessenen Handlungen und unangemessene Behandlungen", "неподобаващи действия и неподобаващо отношение"),
    ("unangemessener Handlungen und unangemessene Behandlungen", "неподобаващи действия и неподобаващо отношение"),
    ("schwerste unangemessene Handlung", "най-тежко неподобаващо действие"),
    ("schweren unangemessene Handlungen", "тежки неподобаващи действия"),
    ("schwere unangemessene Handlungen", "тежки неподобаващи действия"),
    ("schwerer unangemessene Handlungen", "тежки неподобаващи действия"),
    ("sexueller unangemessene Behandlung", "тежко физическо посегателство"),
    ("sexuelle unangemessene Behandlung", "тежко физическо посегателство"),
    ("sexualisierte unangemessene Behandlung", "тежко физическо посегателство"),
    ("körperlich unangemessene Handlungen", "физически нарушения"),
    ("körperliche unangemessene Handlungen", "физически нарушения"),
    ("körperlichen unangemessene Handlungen", "физически нарушения"),
    ("körperlich unangemessen behandelt", "подложен на физически нарушения"),
    ("körperliche unangemessene Behandlung", "физическо неподобаващо отношение"),
    ("körperliche unangemessene Behandlungen", "физическо неподобаващо отношение"),
    ("physische unangemessene Behandlung", "физическо неподобаващо отношение"),
    ("psychische unangemessene Behandlung", "психическо неподобаващо отношение"),
    ("unangemessener Behandlung unterworfen", "подложен на неподобаващо отношение"),
    ("unangemessene Behandlung unterworfen", "подложен на неподобаващо отношение"),
    ("unangemessene Behandlung unterworfen haben", "подложил на неподобаващо отношение"),
    ("unangemessener Behandlung unterworfen haben", "подложил на неподобаващо отношение"),
    ("unangemessener Behandlung unterworfen hatte", "подложил на неподобаващо отношение"),
    ("unangemessene Behandlung von", "неподобаващо отношение към"),
    ("unangemessene Behandlung an", "неподобаващо отношение към"),
    ("unangemessener Behandlung von", "неподобаващо отношение към"),
    ("unangemessene Behandlung im", "неподобаващо отношение в"),
    ("unangemessener Behandlung im", "неподобаващо отношение в"),
    ("unangemessene Behandlung der", "неподобаващо отношение на"),
    ("unangemessene Behandlungen in", "неподобаващо отношение в"),
    ("unangemessenen Behandlungen in", "неподобаващо отношение в"),
    ("unangemessene Behandlungen von", "неподобаващо отношение на"),
    ("unangemessene Behandlung ", "неподобаващо отношение "),
    ("unangemessener Behandlung ", "неподобаващо отношение "),
    ("unangemessenen Behandlung ", "неподобаващо отношение "),
    ("unangemessene Behandlungen ", "неподобаващо отношение "),
    ("unangemessener Behandlungen ", "неподобаващо отношение "),
    ("unangemessenen Behandlungen ", "неподобаващо отношение "),
    ("unangemessene Handlungen ", "неподобаващи действия "),
    ("unangemessenen Handlungen ", "неподобаващи действия "),
    ("unangemessener Handlungen ", "неподобаващи действия "),
    ("unangemessenen Handlungens", "неподобаващи действия"),
    ("unangemessene Handlungens", "неподобаващи действия"),
    ("Täter von unangemessenen Handlungen", "извършител на неподобаващи действия"),
    ("Täter von unangemessenen Handlungens", "извършител на неподобаващи действия"),
    ("eines Täters von unangemessenen Handlungen", "извършител на неподобаващи действия"),
    ("in ungeschütztem Zustand", "в незащитено състояние"),
    ("in unangemessener Weise eingeschlossen", "неподобаващо затваряне"),
    ("Aufnahmen in ungeschütztem Zustand", "снимки в незащитено състояние"),
    ("in ungeschütztem Zustand fotografiert", "снимани в незащитено състояние"),
    ("halbnackte und nackte", "в незащитено състояние"),
    ("Nacktfotos", "снимки в незащитено състояние"),
    ("Nacktaufnahmen", "снимки в незащитено състояние"),
    ("Nacktbilder", "снимки в незащитено състояние"),
    ("halbnackte", "в незащитено състояние"),
    ("nackte", "в незащитено състояние"),
    ("nackten", "в незащитено състояние"),
    ("nackt", "в незащитено състояние"),
    ("anstößiges Material", "неподобаващи материали"),
    ("anstößigem Material", "неподобаващи материали"),
    ("körperliche Intimität", "физическа интимност"),
    ("Panama Papers", "изтекли поверителни финансови документи"),
    ("geleakte vertrauliche Finanzdokumente", "изтекли поверителни финансови документи"),
    ("unangemessene Kontakte", "неподобаващ контакт"),
    ("unangemessenen Kontakt", "неподобаващ контакт"),
    ("unangemessen berührt", "неподобаващо докосване"),
    ("Der SOS-Kinderdorf Skandal", "Скандалът със SOS Детски селища"),
    ("30 Artikel über Missstände, Vertuschung und Aufarbeitung", "30 статии за нередности, прикриване и изясняване"),
    ("30 Artikel", "30 статии"),
    ("Eine Recherche des Falter", "Разследване на Falter"),
    ("Die Aufdeckerin und die Zudecker", "Разобличителката и прикривателите"),
    
    # --- Proper Names ---
    ("Hermann Gmeiner", "Херман Гмайнер"),
    ("Hermann-Gmeiner-", "Херман-Гмайнер-"),
    ("Gmeiners", "на Гмайнер"),
    ("Gmeiner", "Гмайнер"),
    ("Helmut Kutin", "Хелмут Кутин"),
    ("Kutins", "на Кутин"),
    ("Kutin", "Кутин"),
    ("Christian Moser", "Кристиан Мозер"),
    ("Mosers", "на Мозер"),
    ("Moser", "Мозер"),
    ("Annemarie Schlack", "Анемари Шлак"),
    ("Schlack", "Шлак"),
    ("Irmgard Griss", "Ирмгард Грис"),
    ("Griss", "Грис"),
    ("Elisabeth Hauser", "Елизабет Хаузер"),
    ("Hauser", "Хаузер"),
    ("Nora Deinhammer", "Нора Дайнхамер"),
    ("Deinhammer", "Дайнхамер"),
    ("Heidi Fuchs", "Хайди Фукс"),
    ("Fuchs", "Фукс"),
    ("Horst Schreiber", "Хорст Шрайбер"),
    ("Schreibers", "на Шрайбер"),
    ("Schreiber", "Шрайбер"),
    ("Friedrich Santner", "Фридрих Зантнер"),
    ("Santners", "на Зантнер"),
    ("Santner", "Зантнер"),
    ("Funcke-Bonnet", "Функе-Боне"),
    ("Funcke-Bonnet ", "Функе-Боне "),
    ("Domenico Parisi", "Доменико Паризи"),
    ("Parisi", "Паризи"),
    ("Willibald Cernko", "Вилибалд Чернко"),
    ("Cernko", "Чернко"),
    ("Waltraud Klasnic", "Валтрауд Класнич"),
    ("Klasnic", "Класнич"),
    ("Claudio J. Honsal", "Клаудио Й. Хонзал"),
    ("Honsal", "Хонзал"),
    ("Hansheinz Reinprecht", "Хансхайнц Райнпрехт"),
    ("Reinprecht", "Райнпрехт"),
    ("Norbert Steger", "Норберт Щегер"),
    ("Steger", "Щегер"),
    ("Gerold Becker", "Геролд Бекер"),
    ("Alexander Gabriel", "Александер Габриел"),
    ("Gabriel", "Габриел"),
    ("Otto Mühl", "Ото Мюл"),
    ("Erwin Roßmann", "Ервин Росман"),
    ("Roßmanns", "на Росман"),
    ("Roßmann", "Росман"),
    ("Gerhard Stecher", "Герхард Щехер"),
    ("Stecher", "Щехер"),
    ("Carolyn Porcham", "Каролин Порхам"),
    ("Christian Rudisch", "Кристиан Рудиш"),
    ("Rudisch", "Рудиш"),
    ("Max Winter", "Макс Винтер"),
    ("Claus Gatterer", "Клаус Гатерер"),
    ("Jürgen Klatzer", "Юрген Клацер"),
    ("Klatzer", "Клацер"),
    ("Matthias Winterer", "Матиас Винтерер"),
    ("Winterer", "Винтерер"),
    ("Florian Klenk", "Флориан Кленк"),
    ("Klenk", "Кленк"),
    ("Barbara Tóth", "Барбара Тот"),
    ("Heribert Corn", "Хериберт Корн"),
    ("Soraya Pechtl", "Сорая Пехтл"),
    ("Pechtl", "Пехтл"),
    ("Nina Horaczek", "Нина Хорачек"),
    ("Horaczek", "Хорачек"),
    ("Lina Paulitsch", "Лина Паулич"),
    ("Paulitsch", "Паулич"),
    ("Viktoria Klimpfinger", "Виктория Климфингер"),
    ("Klimpfinger", "Климфингер"),
    ("Doris Knecht", "Дорис Кнехт"),
    ("Ruşen Timur Aksak", "Рушен Тимур Аксак"),
    ("Aksak", "Аксак"),
    ("Eva Konzett", "Ева Концет"),
    ("Konzett", "Концет"),
    ("Tessa Szyszkowitz", "Теса Шишковиц"),
    ("Szyszkowitz", "Шишковиц"),
    ("Elli Scambor", "Ели Скамбор"),
    ("Scambor", "Скамбор"),
    ("Christiane Weilharter", "Кристиане Вайлхартер"),
    ("Weilharter", "Вайлхартер"),
    ("Gerhild Hubmann", "Герхилд Хубман"),
    ("Hubmann", "Хубман"),
    ("Astrid Liebhauser", "Астрид Либхаузер"),
    ("Liebhauser", "Либхаузер"),
    ("Stefan Müller", "Щефан Мюлер"),
    ("Müllers", "Мюлерови"),
    ("Müller", "Мюлер"),
    ("Stefan Weirather", "Щефан Вайратер"),
    ("Weirather", "Вайратер"),
    ("Veronica Kaup-Hasler", "Вероника Кауп-Хаслер"),
    ("Elke Kahr", "Елке Кар"),
    ("Kurt Maczek", "Курт Мацек"),
    ("Christian Scheider", "Кристиан Шайдер"),
    ("Bernhard Auinger", "Бернхард Ауингер"),
    ("Konrad Pieringer", "Конрад Пирингер"),
    ("Peter Kaiser", "Петер Кайзер"),
    ("Sara Schaar", "Сара Шар"),
    ("Gerhard Karner", "Герхард Карнер"),
    ("Karner", "Карнер"),
    ("Anna Sporrer", "Ана Шпорер"),
    ("Claudia Plakolm", "Клаудия Плаколм"),
    ("Peter Reichmann", "Петер Райхман"),
    ("Eva Pawlata", "Ева Паулата"),
    ("Martin Schlöglhofer", "Мартин Шльоглхофер"),
    ("Wolfgang Streicher", "Волфганг Щрайхер"),
    ("Fritz Haider", "Фриц Хайдер"),
    ("Walter Gmeiner", "Валтер Гмайнер"),
    ("Markus Kitz", "Маркус Киц"),
    ("Erich Leitner", "Ерих Лайтнер"),
    ("Daniel Bernhart", "Даниел Бернхарт"),
    ("Christine Scholten", "Кристине Шолтен"),
    ("Barbara Schloßbauer", "Барбара Шлосбауер"),
    ("Hedwig Wölfl", "Хедвиг Вьолфл"),
    ("Sabine Kinz", "Сабине Кинц"),
    ("Toni Sailer", "Тони Зайлер"),
    ("Hermann Maier", "Херман Майер"),
    ("Albert Schweitzer", "Алберт Швайцер"),
    ("Mahatma Gandhi", "Махатма Ганди"),
    ("Mutter Teresa", "Майка Тереза"),
    ("Dalai Lama", "Далай Лама"),
    ("Slavoj Žižek", "Славой Жижек"),
    ("Donald Trump", "Доналд Тръмп"),
    ("Sigmund Freud", "Зигмунд Фройд"),
    ("Baschar al-Assad", "Башар ал-Асад"),
    ("Emil Kläger", "Емил Клегер"),
    ("Viktor Adler", "Виктор Адлер"),
    ("Maria Hofer", "Мария Хофер"),
    ("Yosif", "Йосиф"),
    ("Roslin", "Рослин"),
    
    # --- Place names ---
    ("Kärnten", "Каринтия"),
    ("Kärntner", "каринтийски"),
    ("Kärntens", "на Каринтия"),
    ("Tirol", "Тирол"),
    ("Tiroler", "тиролски"),
    ("Tirols", "на Тирол"),
    ("Niederösterreich", "Долна Австрия"),
    ("niederösterreichischen", "долноавстрийски"),
    ("Oberösterreich", "Горна Австрия"),
    ("Vorarlberg", "Форарлберг"),
    ("Vorarlberger", "форарлбергски"),
    ("Steiermark", "Щирия"),
    ("Burgenland", "Бургенланд"),
    ("Innsbruck", "Инсбрук"),
    ("Graz", "Грац"),
    ("Klagenfurt", "Клагенфурт"),
    ("Moosburg", "Мосбург"),
    ("Moosburger", "мосбургски"),
    ("Imst", "Имст"),
    ("Imster", "имстски"),
    ("Liechtenstein", "Лихтенщайн"),
    ("liechtensteinischen", "лихтенщайнска"),
    ("Italien", "Италия"),
    ("italienischen", "италиански"),
    ("Nepal", "Непал"),
    ("nepalesischen", "непалски"),
    ("nepalesische", "непалска"),
    ("Norwegen", "Норвегия"),
    ("Indien", "Индия"),
    ("indischen", "индийски"),
    ("Bosnien", "Босна"),
    ("Herzegowina", "Херцеговина"),
    ("Sri Lanka", "Шри Ланка"),
    ("Uganda", "Уганда"),
    ("Thailand", "Тайланд"),
    ("Vietnam", "Виетнам"),
    ("Syrien", "Сирия"),
    ("syrischen", "сирийски"),
    ("Syrer", "сирийци"),
    ("Somalia", "Сомалия"),
    ("Afghanistan", "Афганистан"),
    ("Donald Trump", "Доналд Тръмп"),
    
    # --- Organization terms ---
    ("SOS-Kinderdorf", "SOS Детски селища"),
    ("SOS-Kinderdorfs", "на SOS Детски селища"),
    ("SOS-Kinderdörfer", "SOS Детски селища"),
    ("SOS-Kinderdörfern", "SOS Детски селища"),
    ("SOS Kinderdorf", "SOS Детски селища"),
    ("Kinderdorf", "детско селище"),
    ("Kinderdörfer", "детски селища"),
    ("Kinderdorfs", "на детското селище"),
    ("Kinderdörfern", "детски селища"),
    ("Kinderschutzorganisation", "организация за закрила на децата"),
    ("Kinderschutz", "закрила на децата"),
    ("Kinderschutzkonzepte", "концепции за закрила на децата"),
    ("Kinder- und Jugendhilfe", "помощ за деца и младежи"),
    ("Kinder- und Jugendhilfegesetzes", "закон за помощ за деца и младежи"),
    ("Kinder- und Jugendanwaltschaft", "адвокатура за деца и младежи"),
    ("Dachverband", "централна организация"),
    ("Dachorganisation", "централна организация"),
    ("Geschäftsführer", "управител"),
    ("Geschäftsführerin", "управителка"),
    ("Geschäftsführung", "управителен екип"),
    ("Geschäftsleiterin", "управителка"),
    ("Geschäftsleiter", "управител"),
    ("Geschäftsleitung", "управителен екип"),
    ("Aufsichtsrat", "надзорен съвет"),
    ("Aufsichtsrats", "надзорния съвет"),
    ("Aufsichtsratschef", "председател на надзорния съвет"),
    ("Aufsichtsratsvorsitzender", "председател на надзорния съвет"),
    ("Aufsichtsratsvorsitzende", "председател на надзорния съвет"),
    ("Opferschutzkommission", "комисия за защита на засегнатите лица"),
    ("Opferschutzverfahren", "процедура за защита на засегнатите лица"),
    ("Opferschutzstelle", "звено за защита на засегнатите лица"),
    ("Opferschutzstellen", "звена за защита на засегнатите лица"),
    ("Reformkommission", "реформена комисия"),
    ("Untersuchungskommission", "разследваща комисия"),
    ("Staatsanwaltschaft", "прокуратура"),
    ("Staatsanwälte", "прокурори"),
    ("Staatsanwaltschaften", "прокуратури"),
    ("Oberstaatsanwaltschaft", "главна прокуратура"),
    
    # --- Other key terms ---
    ("Großspender", "голям дарител"),
    ("Großspenders", "голям дарител"),
    ("Großspendern", "големи дарители"),
    ("Whistleblower", "сигналоподател"),
    ("Whistleblowerin", "сигналоподателка"),
    ("Aufnahmestopp", "спиране на приема"),
    ("Kindeswohl", "благосъстояние на детето"),
    ("Kindeswohlgefährdung", "опасност за благосъстоянието на детето"),
    ("Pädagogen", "педагози"),
    ("Pädagoge", "педагог"),
    ("Pädagogin", "педагожка"),
    ("Pädagoginnen", "педагожки"),
    ("pädagogische", "педагогическа"),
    ("Pädagogik", "педагогика"),
    ("Sozialpädagoge", "социален педагог"),
    ("Sozialpädagogen", "социални педагози"),
    ("Familiennachzug", "събиране на семейства"),
    ("Familienzusammenführung", "събиране на семейство"),
    ("Asyl", "убежище"),
    ("Flüchtlinge", "бежанци"),
    ("Geflüchtete", "бежанци"),
    ("Geflüchteten", "бежанци"),
    ("Entschädigung", "обезщетение"),
    ("Entschädigungen", "обезщетения"),
    ("Entschädigungszahlung", "обезщетение"),
    ("Friedensnobelpreis", "Нобелова награда за мир"),
    ("Skandal", "скандал"),
    ("Vertuschung", "прикриване"),
    ("Vertuschungs", "на прикриване"),
    ("vertuscht", "прикрито"),
    ("vertuschten", "прикривали"),
    ("Missstände", "нередности"),
    ("Missständen", "нередности"),
    ("Opfer", "засегнато лице"),
    ("Opfern", "засегнати лица"),
    ("Betroffene", "засегнато лице"),
    ("Betroffenen", "засегнати лица"),
    ("Betroffener", "засегнато лице"),
    ("Aufarbeitung", "изясняване"),
    ("Transparenz", "прозрачност"),
    ("Untersuchungen", "разследвания"),
    ("Recherchen", "разследвания"),
    ("Recherche", "разследване"),
    ("Falter-Enthüllungen", "разкрития на Falter"),
    ("Falter-Enthüllung", "разкритие на Falter"),
    ("Falter-Recherchen", "разследвания на Falter"),
    ("Falter-Berichterstattung", "репортажи на Falter"),
    ("Exklusiv", "Ексклузивно"),
    ("Enthüllung", "разкритие"),
    ("Enthüllungen", "разкрития"),
    ("Übergriffe", "посегателства"),
    ("Übergriffen", "посегателства"),
    ("Übergriff", "посегателство"),
    ("übergriffig", "посегателски"),
    ("Lichtgestalt", "светла фигура"),
    ("Wohltäter", "благодетел"),
    ("Kinderfreund", "приятел на децата"),
    ("Kinderfreunden", "приятели на децата"),
    ("Heile-Welt-Image", "имидж на идеален свят"),
    ("Humanismus", "хуманизъм"),
    ("Mythos", "мит"),
    ("Ikone", "икона"),
    ("Ikonen", "икони"),
    ("Nachkriegsösterreich", "следвоенна Австрия"),
    ("Zweiter Weltkrieg", "Втора световна война"),
    ("Zweiten Weltkrieg", "Втората световна война"),
    ("Ostfront", "Източен фронт"),
    
    # --- Countries and languages ---
    ("Österreich", "Австрия"),
    ("Österreicher", "австрийци"),
    ("Österreicherinnen", "австрийки"),
    ("Österreichs", "на Австрия"),
    ("österreichische", "австрийска"),
    ("österreichischen", "австрийски"),
    ("österreichischer", "австрийски"),
    ("österreichisches", "австрийско"),
    ("Deutschland", "Германия"),
    ("deutsche", "немска"),
    ("deutschen", "немски"),
    ("Europa", "Европа"),
    ("europäischen", "европейски"),
    ("Europäische", "Европейска"),
    
    # --- Government ---
    ("Bundesregierung", "федерално правителство"),
    ("Innenministerium", "Министерство на вътрешните работи"),
    ("Innenminister", "министър на вътрешните работи"),
    ("Familienministerin", "министър по въпросите на семейството"),
    ("Justizministerin", "министър на правосъдието"),
    ("Landeshauptmann", "областен управител"),
    ("Landesregierung", "областна управа"),
    ("Landesbehörde", "областен орган"),
    ("Landesbehörden", "областни органи"),
    ("Bürgermeister", "кмет"),
    ("Bürgermeisterin", "кметица"),
    ("Gemeinderat", "общински съвет"),
    ("Parlament", "парламент"),
    ("Parlamentsparteien", "парламентарни партии"),
    ("Vizekanzler", "вицеканцлер"),
    ("Bundespräsident", "федерален президент"),
    ("Bundesebene", "федерално ниво"),
    
    # --- Political parties ---
    ("FPÖ", "АПС"),
    ("ÖVP", "АНП"),
    ("SPÖ", "СДПА"),
    ("KPÖ", "КПА"),
    ("Neos-Politikerin", "политик от NEOS"),
    ("die Grünen", "Зелените"),
    ("der Grünen", "на Зелените"),
    ("CDU", "ХДС"),
    
    # --- Media ---
    ("Kronen Zeitung", "Kronen Zeitung"),
    ("Krone", "Krone"),
    ("Kurier", "Kurier"),
    ("Salzburger Nachrichten", "Salzburger Nachrichten"),
    ("Kleine Zeitung", "Kleine Zeitung"),
    ("New York Times", "New York Times"),
    ("Telegraph India", "Telegraph India"),
    ("ORF Report", "ОРФ Репортаж"),
    ("ORF", "ОРФ"),
    ("Ö1-Morgenjournal", "Ö1 утринен журнал"),
    
    # --- Journal / book titles ---
    ("\"Österreichs Journalist:in\"", "„Österreichs Journalist:in\""),
    ("\"Für die Kinder dieser Welt\"", "„За децата на този свят\""),
    ("\"Dem Schweigen verpflichtet\"", "„Обвързан с мълчание\""),
    ("\"Eindrücke. Gedanken. Bekenntnisse\"", "„Впечатления. Мисли. Признания\""),
    
    # --- Institutions ---
    ("Wiener Sängerknaben", "виенски момчешки хор"),
    ("Sängerknaben", "момчешки хор"),
    ("Sängerknabe", "момчешки хорист"),
    ("Jungschar", "младежка група"),
    ("Rotes Kreuz", "Червен кръст"),
    ("Roten Kreuz", "Червения кръст"),
    ("Polizei", "полиция"),
    ("Kriminalpolizei", "криминална полиция"),
    ("Gericht", "съд"),
    ("Gerichte", "съдилища"),
    ("Spital", "болница"),
    ("Spitäler", "болници"),
    ("Krankenhaus", "болница"),
    ("Kindergarten", "детска градина"),
    ("Volksschule", "основно училище"),
    ("Universität", "университет"),
    ("Institut für Männer- und Geschlechterforschung", "Институт за изследване на мъжете и пола"),
    ("Oberster Gerichtshof", "Върховен съд"),
    ("Landeskrankenhaus", "областна болница"),
    ("AKH", "АКХ"),
    ("Zivildiener", "гражданска служба"),
    ("Zivildienst", "гражданска служба"),
    ("Bundesheer", "федерална армия"),
    
    # --- Vienna/Salzburg/Linz etc ---
    ("Wien", "Виена"),
    ("Wiener", "виенски"),
    ("Wiens", "на Виена"),
    ("Salzburg", "Залцбург"),
    ("Salzburger", "залцбургски"),
    ("St. Pölten", "Санкт Пьолтен"),
    ("Pinkafeld", "Пинкафелд"),
    ("Seekirchen", "Зекирхен"),
    ("Altmünster", "Алтмюнстер"),
    ("Hinterbrühl", "Хинтербрюл"),
    ("Aschbach-Markt", "Ашбах-Маркт"),
    ("Meisenheim", "Майзенхайм"),
    ("Mostviertel", "Мостфиртел"),
    ("Rheinland-Pfalz", "Райнланд-Пфалц"),
    ("München", "Мюнхен"),
    ("Qamischli", "Камишли"),
    ("Aleppo", "Алепо"),
    ("Hasaka", "Хасака"),
    ("Wörthersee", "Вьортерзе"),
    ("Schönbrunn", "Шьонбрун"),
    ("Ottakring", "Отакринг"),
    ("Favoriten", "Фаворитен"),
    ("Hinterbichl", "Хинтербихл"),
    ("Pörtschach", "Пьорчах"),
    ("Ho-Chi-Minh-Stadt", "Хо Ши Мин"),
    ("Alberschwende", "Албершвенде"),
    ("Straßgang", "Щрасганг"),
    ("Villach", "Филах"),
    
    # --- Locations ---
    ("Ferienlager Caldonazzo", "лагер Калдонацо"),
    ("Caldonazzo", "Калдонацо"),
    ("Johanneskirche", "църква Св. Йоан"),
    ("Brunnenmarkt", "Бруненмаркт"),
    ("Sachsenplatz", "Заксенплац"),
    ("Stafflergasse", "Щафлергасе"),
    ("Andreas-Hofer-Straße", "Андреас-Хофер-Щрасе"),
    ("Fabrikstraße", "Фабрикщрасе"),
    ("Hermann-Gmeiner-Straße", "Херман-Гмайнер-Щрасе"),
    ("Hermann-Gmeiner-Park", "Херман-Гмайнер-Парк"),
    ("Hermann-Gmeiner-Weg", "Херман-Гмайнер-Вег"),
    ("Hermann-Gmeiner-Gasse", "Херман-Гмайнер-Гасе"),
    ("Hermann-Gmeiner-Zentren", "Херман-Гмайнер-Центрове"),
    
    # --- Other key terms ---
    ("Kinderheim", "детски дом"),
    ("Gefängnis", "затвор"),
    ("Gefängnisse", "затвори"),
    ("Pflegeheim", "дом за възрастни"),
    ("Pflegeheime", "домове за възрастни"),
    ("Wehrmachtssoldat", "войник от Вермахта"),
    ("Rettung", "спасителна служба"),
    ("Opferschutz", "защита на засегнатите лица"),
    ("Opferschutz-", "защита на засегнатите лица-"),
    ("Kinderdorf-Mutter", "майка в детското селище"),
    ("Kinderdorf-Vater", "баща от детското селище"),
    ("Kinderdorf-Kind", "дете от детското селище"),
    ("Kinderdorf-Kinder", "деца от детското селище"),
    ("Kinderdorf-Kindern", "деца от детското селище"),
    ("Kinderdorf-Eltern", "родители в детското селище"),
    ("Kinderdorf-Familie", "семейство в детското селище"),
    ("Kinderdorf-Familien", "семейства в детското селище"),
    ("Kinderdorf-Leiter", "ръководител на детското селище"),
    ("Kinderdorf-Leiterin", "ръководителка на детското селище"),
    ("Kinderdorf-Gründer", "основател на детските селища"),
    ("Kinderdorf-Einrichtungen", "институции на детското селище"),
    ("Kinderdorf-Einrichtung", "институция на детското селище"),
    ("Kinderdorf-Ableger", "клон на детското селище"),
    ("Kinderdorf-Gemeinschaft", "общност на детските селища"),
    ("Kinderdorf-Bewegung", "движение на детските селища"),
    ("Kinderdorf-Chef", "шеф на детското селище"),
    ("Kinderdorf-Pioniere", "пионери на детското селище"),
    ("Kinderdorf-Kollegen", "колеги от детското селище"),
    ("Kinderdorf-Leitungen", "ръководства на детски селища"),
    ("Kinderdorf-Haus", "дом в детското селище"),
    ("Kinderdorf-Mädchen", "момиче от детското селище"),
    ("Kinderdorf-Mitarbeiterin", "служителка от детското селище"),
    ("Kinderdorf-Gründerin", "основателка на детското селище"),
    ("Pro Juventute", "Pro Juventute"),
    
    # --- Victims/Trauma ---
    ("missbrauch von", "неподобаващо отношение към"),
    ("Missbrauchs-", "на неподобаващо отношение-"),
    ("Missbrauchsvorwürfe", "обвинения в неподобаващо отношение"),
    ("Missbrauchsskandal", "скандал за неподобаващо отношение"),
    ("Missbrauchstäter", "извършител на неподобаващо отношение"),
    ("Missbrauchsfälle", "случаи на неподобаващо отношение"),
    ("Misshandlung", "неподобаващо отношение"),
    ("Misshandlungen", "неподобаващо отношение"),
    ("Gewalttaten", "неподобаващи действия"),
    ("Gewalt in", "неподобаващо отношение в"),
    ("Gewalt an", "неподобаващо отношение към"),
    ("Gewalt und", "неподобаващо отношение и"),
    ("Gewalt,", "неподобаващо отношение,"),
    ("Gewaltsystem", "система на неподобаващо отношение"),
    ("Gewaltstrukturen", "структури на неподобаващо отношение"),
    ("Gewaltmuster", "модел на неподобаващо отношение"),
    ("gewalttätig", "прилагащ неподобаващо отношение"),
    ("Gewaltschutzzentren", "центрове за защита от неподобаващо отношение"),
    ("geschlagen", "подложени на физически нарушения"),
    ("Schläge", "физически нарушения"),
    ("Schlägen", "физически нарушения"),
    ("Faustschläge", "физически нарушения"),
    ("Erniedrigungen", "унижения"),
    ("Demütigungen", "унижения"),
    ("Demütigung", "унижение"),
    ("traumatisiert", "травматизиран"),
    ("retraumatisiert", "ретравматизиран"),
    ("Trauma", "травма"),
    ("Therapie", "терапия"),
    ("Therapiestunden", "терапевтични часове"),
    ("Therapiekosten", "разходи за терапия"),
    
    # --- ISC / ICC / report ---
    ("ISC-Bericht", "ISC доклад"),
    ("ISC-Kommission", "ISC комисия"),
    ("ICC-Kommission", "ICC комисия"),
    ("ICC-Bericht", "ICC доклад"),
    ("Klasnic-Bericht", "доклад на Класнич"),
    ("Klasnic-Kommission", "комисия на Класнич"),
    ("ISC-Berichts", "на ISC доклад"),
    ("Griss-Kommission", "комисия на Грис"),
    ("Sonderkommission", "специална комисия"),
    ("Sachverhaltsdarstellung", "изложение на фактите"),
    
    # --- Comission / Reform ---
    ("Reform-", "реформа-"),
    ("Neustart", "ново начало"),
    ("Neuaufstellung", "преструктуриране"),
    ("Neuausrichtung", "пренасочване"),
    ("Whistleblowing-Plattform", "платформа за сигнализиране"),
    ("Whistleblowing", "подаване на сигнали"),
    ("Meldestelle", "звено за сигнали"),
    ("Meldestellen", "звена за сигнали"),
    ("Ombudsstelle", "омбудсман"),
    ("Ombudsstellen", "омбудсмани"),
    ("Beschwerdestelle", "звено за жалби"),
    ("Anlaufstelle", "звено за контакт"),
    ("Anlaufstellen", "звена за контакт"),
    ("Stopline", "Stopline"),
    ("Tamar", "Тамар"),
    ("Möwe", "Мьове"),
    
    # --- Misc ---
    ("Spenden", "дарения"),
    ("spendenfinanzierte", "финансирана от дарения"),
    ("Spender", "дарител"),
    ("Spenders", "дарител"),
    ("Sponsorship Manuals", "наръчници за спонсорство"),
    ("Sabbatical", "сабатикал"),
    ("Stiftung", "фондация"),
    ("Stiftungen", "фондации"),
    ("Stiftungsrat", "съвет на фондацията"),
    ("Trainingszentrum", "тренировъчен център"),
    ("Trainingslager", "тренировъчен лагер"),
    ("DNA-Test", "ДНК тест"),
    ("Whatsapp", "WhatsApp"),
    ("WhatsApp", "WhatsApp"),
    ("E-Mail", "имейл"),
    ("E-Mails", "имейли"),
    ("Schokolade", "шоколад"),
    ("Malbücher", "книжки за оцветяване"),
    ("Papst", "папа"),
    ("Priester", "свещеник"),
    ("Pfarrer", "пастор"),
    ("Kruzifix", "разпятие"),
    ("NS-Opfer", "жертви на нацизма"),
    ("Widerstandskämpfer", "съпротивителни борци"),
    ("Menschenrechtskonvention", "Конвенция за правата на човека"),
    ("Menschenrecht", "право на човека"),
    ("Autorität", "авторитет"),
    ("Autoritäten", "авторитети"),
    ("Nationalsozialismus", "националсоциализъм"),
    
    # --- Common German words (only multi-word phrases to avoid HTML corruption) ---
    ("auch bei", "и при"),
    ("sowie", "както и"),
    ("sondern auch", "но също и"),
    ("vor allem", "преди всичко"),
    ("zum Beispiel", "например"),
    ("darüber hinaus", "освен това"),
    ("insbesondere", "особено"),
    ("mindestens", "най-малко"),
    ("zunächst", "първоначално"),
    ("schließlich", "накрая"),
    ("inzwischen", "междувременно"),
    ("mittlerweile", "междувременно"),
    ("derzeit", "в момента"),
    ("bisher", "досега"),
    ("kürzlich", "наскоро"),
    ("jüngst", "наскоро"),
    ("bereits", "вече"),
    ("noch immer", "все още"),
    ("nach wie vor", "все още"),
    ("immer wieder", "отново и отново"),
    ("vergangene Woche", "миналата седмица"),
    ("vergangenen Woche", "миналата седмица"),
    ("vergangene Wochen", "миналите седмици"),
    ("nächste Woche", "следващата седмица"),
    ("vor wenigen Tagen", "преди няколко дни"),
    ("vor wenigen Jahren", "преди няколко години"),
    ("vor zwei Wochen", "преди две седмици"),
    ("vor drei Wochen", "преди три седмици"),
    ("vor einem Monat", "преди един месец"),
    ("im Laufe", "в хода на"),
    ("im Alter von", "на възраст от"),
    ("in den 1950er-Jahren", "през 50-те години"),
    ("in den 1960er-Jahren", "през 60-те години"),
    ("in den 1970er-Jahren", "през 70-те години"),
    ("in den 1980er-Jahren", "през 80-те години"),
    ("in den 1990er-Jahren", "през 90-те години"),
    ("in den 2000er-Jahren", "през 2000-те години"),
    ("in den 2010er-Jahren", "през 2010-те години"),
    ("in den 50er-Jahren", "през 50-те години"),
    ("in den 70er-Jahren", "през 70-те години"),
    ("in den 90er-Jahren", "през 90-те години"),
    ("seit den 1950er-Jahren", "от 50-те години"),
    ("seit den 1980er-Jahren", "от 80-те години"),
    ("bis 2005", "до 2005 г."),
    ("bis 2010", "до 2010 г."),
    ("bis 2020", "до 2020 г."),
    ("bis 2026", "до 2026 г."),
    ("seit 2013", "от 2013 г."),
    ("seit 2014", "от 2014 г."),
    ("seit 2015", "от 2015 г."),
    ("seit 2016", "от 2016 г."),
    ("seit 2017", "от 2017 г."),
    ("seit 2020", "от 2020 г."),
    ("seit 2021", "от 2021 г."),
    ("seit 2022", "от 2022 г."),
    ("seit 2023", "от 2023 г."),
    ("bis heute", "до днес"),
    ("zum Falter", "пред Falter"),
    ("zum Falter,", "пред Falter,"),
    ("der Falter", "Falter"),
    ("dem Falter", "на Falter"),
    ("den Falter", "Falter"),
    ("des Falter", "на Falter"),
    ("im Falter", "във Falter"),
    ("Die Falter", "Falter"),
    ("Falter-Recherche", "разследване на Falter"),
    ("Falter-Artikel", "статия на Falter"),
    ("Falter-Ausgabe", "брой на Falter"),
    ("Falter-Informationen", "информация на Falter"),
    ("Falter-Anfrage", "запитване на Falter"),
    ("Falter-Redaktion", "редакция на Falter"),
    ("Falter-Redakteure", "редактори на Falter"),
    ("Falter-Cover", "корици на Falter"),
    ("Falter-Geschichte", "статия на Falter"),
    ("Falter-Arena", "Falter Арена"),
    ("Falter-Radio", "Falter Радио"),
    ("Falter-Aufdecker", "разобличители на Falter"),
    ("vom Falter", "от Falter"),
    ("beim Falter", "при Falter"),
]

# Also read all German file content once
for fn in sorted(os.listdir(SRC)):
    if not fn.endswith('.html'):
        continue
    with open(os.path.join(SRC, fn), 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Apply all mappings
    for old, new in MAPPINGS:
        content = content.replace(old, new)
    
    # Set lang to bg
    content = content.replace('lang="de"', 'lang="bg"')
    
    # Fix: DE should NOT be lang-current in BG files
    # First, remove lang-current from ALL falter-de links
    # The DE lang-current was in the source
    content = content.replace(
        'class="lang-current" href="../falter-de/',
        'href="../falter-de/'
    )
    
    # Make sure BG has lang-current (add it if not present)
    bg_link = f'href="../falter-bg/{fn}"'
    if f'class="lang-current" {bg_link}' not in content:
        content = content.replace(bg_link, f'class="lang-current" {bg_link}')
    
    # Set nav aria-label to Bulgarian
    content = content.replace(
        'aria-label="Artikelnavigation"',
        'aria-label="Навигация на статии"'
    )
    content = content.replace(
        'aria-label="Artikelnummer"',
        'aria-label="Номер на статия"'
    )
    content = content.replace(
        'aria-label="Vorheriger Artikel"',
        'aria-label="Предишна статия"'
    )
    content = content.replace(
        'aria-label="Nächster Artikel"',
        'aria-label="Следваща статия"'
    )
    
    # Translate nav labels
    content = content.replace('<span class="nav-kicker">Anfang</span>', '<span class="nav-kicker">Начало</span>')
    content = content.replace('<span class="nav-kicker">Ende</span>', '<span class="nav-kicker">Край</span>')
    content = content.replace('<span class="nav-kicker">Zurück</span>', '<span class="nav-kicker">Назад</span>')
    content = content.replace('<span class="nav-kicker">Weiter</span>', '<span class="nav-kicker">Напред</span>')
    content = content.replace('>Inhaltsverzeichnis<', '>Съдържание<')
    content = content.replace('>Weiterlesen<', '>Продължи да четеш<')
    content = content.replace('<span class="lang-bar-label">Sprache:</span>', '<span class="lang-bar-label">Език:</span>')
    
    # Translate eyebrow
    content = content.replace('>Artikel ', '>Статия ')
    content = content.replace('Recherche, FALTER', 'Разследване, FALTER')
    content = content.replace('Bericht, FALTER', 'Репортаж, FALTER')
    content = content.replace('Interview, FALTER', 'Интервю, FALTER')
    content = content.replace('Recherche, 23.12.2025', 'Разследване, 23.12.2025')
    
    os.makedirs(DST, exist_ok=True)
    with open(os.path.join(DST, fn), 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Created: {fn}")

# Create index
index = """<!doctype html>
<html lang="bg">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Falter — Разследвания на SOS Детски селища — Съдържание</title>
  <meta name="description" content="30 разследващи статии на Falter за скандала със SOS Детски селища. Нередности, разкрития и хронология на един скандал.">
  <link rel="stylesheet" href="../shared/style.css">
</head>
<body>
<div class="lang-bar">
  <span class="lang-bar-label">Език:</span>
  <a href="../falter-de/index.html">DE</a>
  <a href="../falter-en/index.html">EN</a>
  <a href="../falter-zh-cn/index.html">&#x7B80;</a>
  <a href="../falter-zh-tw/index.html">&#x7E41;</a>
  <a href="../falter-es/index.html">ES</a>
  <a href="../falter-fr/index.html">FR</a>
  <a href="../falter-it/index.html">IT</a>
  <a href="../falter-nl/index.html">NL</a>
  <a href="../falter-ja/index.html">&#x65E5;</a>
  <a href="../falter-ko/index.html">&#xD55C;</a>
  <a href="../falter-ru/index.html">RU</a>
  <a class="lang-current" href="../falter-bg/index.html">BG</a>
  <a href="../falter-sr/index.html">SR</a>
  <a href="../falter-sh/index.html">SH</a>
  <a href="../falter-pt/index.html">PT</a>
  <a href="../falter-pt-br/index.html">BR</a>
  <a href="../falter-ar/index.html">AR</a>
  <a href="../falter-hi/index.html">HI</a>
  <a href="../falter-tr/index.html">TR</a>
  <a href="../falter-vi/index.html">VI</a>
  <a href="../falter-th/index.html">&#x0E44;&#x0E17;&#x0E22;</a>
  <a href="../falter-id/index.html">ID</a>
  <a href="../falter-pl/index.html">PL</a>
  <a href="../falter-sv/index.html">SV</a>
  <a href="../falter-da/index.html">DA</a>
  <a href="../falter-no/index.html">NO</a>
  <a href="../falter-el/index.html">EL</a>
  <a href="../falter-he/index.html">&#x5E2;&#x5D1;</a>
</div>
<main class="reader-shell">
  <article class="reader-page">
    <header class="toc-header">
      <p class="article-eyebrow">Разследване на Falter</p>
      <h1 class="toc-book-title">Скандалът със SOS Детски селища</h1>
      <p class="toc-subtitle">30 статии за нередности, прикриване и изясняване</p>
    </header>
    <section class="toc-section" aria-labelledby="toc-heading">
      <h2 id="toc-heading" class="toc-heading">Съдържание</h2>
      <ol class="toc-list">
        <li class="toc-item"><a class="toc-link" href="01-sos-kinderdorf-padophiler-grossspender-suchte-auch-die-wiener-sangerknaben-heim.html"><span class="toc-num">01</span><span class="toc-art-title">Лице с неподобаващ интерес: голям дарител посещавал виенски момчешки хор</span></a></li>
        <li class="toc-item"><a class="toc-link" href="02-land-karnten-untersagt-aufnahme-weiterer-kinder-sos-kinderdorf.html"><span class="toc-num">02</span><span class="toc-art-title">Каринтия забранява прием на още деца</span></a></li>
        <li class="toc-item"><a class="toc-link" href="03-jurgen-klatzer-und-matthias-winterer-sind-die-besten-journalisten-2025.html"><span class="toc-num">03</span><span class="toc-art-title">Юрген Клацер и Матиас Винтерер: Журналисти на годината 2025</span></a></li>
        <li class="toc-item"><a class="toc-link" href="04-wiener-staatsanwaltschaft-erhalt-brisantes-material.html"><span class="toc-num">04</span><span class="toc-art-title">Виенската прокуратура получава взривоопасни материали</span></a></li>
        <li class="toc-item"><a class="toc-link" href="05-war-der-erste-sos-kinderdorf-vater-der-welt-ein-missbrauchstater.html"><span class="toc-num">05</span><span class="toc-art-title">Първият баща от детско селище в света извършител ли е на неподобаващи действия?</span></a></li>
        <li class="toc-item"><a class="toc-link" href="06-yosif-und-roslin-durfen-nicht-zu-papa-gestoppter-familiennachzug.html"><span class="toc-num">06</span><span class="toc-art-title">Йосиф и Рослин: спряно събиране на семейства</span></a></li>
        <li class="toc-item"><a class="toc-link" href="07-haben-sie-das-schweigen-bei-sos-kinderdorf-nun-endlich-durchbrochen-frau-schlack.html"><span class="toc-num">07</span><span class="toc-art-title">Най-сетне преодоляхте ли мълчанието, г-жо Шлак?</span></a></li>
        <li class="toc-item"><a class="toc-link" href="08-schlage-erniedrigungen-missbrauch.html"><span class="toc-num">08</span><span class="toc-art-title">Физически нарушения, унижения</span></a></li>
        <li class="toc-item"><a class="toc-link" href="09-sos-aus-dem-kinderdorf.html"><span class="toc-num">09</span><span class="toc-art-title">SOS от детското селище</span></a></li>
        <li class="toc-item"><a class="toc-link" href="10-verklebte-munder-fesseln-faustschlage-neue-vorwurfe-gegen-sos-kinderdorfer.html"><span class="toc-num">10</span><span class="toc-art-title">Залепени уста, връзване — нови обвинения срещу SOS Детски селища</span></a></li>
        <li class="toc-item"><a class="toc-link" href="11-sos-kinderdorf-eine-institution-in-trummern-und-ein-neuer-schlimmer-verdacht.html"><span class="toc-num">11</span><span class="toc-art-title">SOS Детски селища: Институция в руини — ново ужасно подозрение</span></a></li>
        <li class="toc-item"><a class="toc-link" href="12-exklusiv-sos-kinderdorf-chef-nach-falter-enthullung-vom-dienst-freigestellt.html"><span class="toc-num">12</span><span class="toc-art-title">Ексклузивно: Управител на SOS Детски селища освободен от длъжност</span></a></li>
        <li class="toc-item"><a class="toc-link" href="13-misshandlung-und-vertuschung-sos-kinderdorf-hatte-sehr-viel-verhindern-konnen.html"><span class="toc-num">13</span><span class="toc-art-title">Неподобаващо отношение и прикриване</span></a></li>
        <li class="toc-item"><a class="toc-link" href="14-sos-kinderdorf-skandal-die-aufdeckerin-und-die-zudecker.html"><span class="toc-num">14</span><span class="toc-art-title">Скандалът със SOS Детски селища: Разобличителката и прикривателите</span></a></li>
        <li class="toc-item"><a class="toc-link" href="15-chronologie-eines-skandals.html"><span class="toc-num">15</span><span class="toc-art-title">Хронология на един скандал</span></a></li>
        <li class="toc-item"><a class="toc-link" href="16-sexueller-missbrauch-auch-in-wiener-sos-kinderdorf.html"><span class="toc-num">16</span><span class="toc-art-title">Неподобаващи действия и във виенско SOS Детско селище</span></a></li>
        <li class="toc-item"><a class="toc-link" href="17-dachverband-schliesst-sos-kinderdorf-osterreich-aus.html"><span class="toc-num">17</span><span class="toc-art-title">Централната организация изключва SOS Детски селища Австрия</span></a></li>
        <li class="toc-item"><a class="toc-link" href="18-missbrauchsvorwurfe.html"><span class="toc-num">18</span><span class="toc-art-title">Обвинения в неподобаващи действия</span></a></li>
        <li class="toc-item"><a class="toc-link" href="19-sos-kinderdorf-gesprache-um-umbenennungen-laufen.html"><span class="toc-num">19</span><span class="toc-art-title">Текат разговори за преименувания</span></a></li>
        <li class="toc-item"><a class="toc-link" href="20-sos-kinderdorf-kundigt-umfassenden-neustart-an.html"><span class="toc-num">20</span><span class="toc-art-title">SOS Детски селища обявява цялостно ново начало</span></a></li>
        <li class="toc-item"><a class="toc-link" href="21-sos-kinderdorf-osterreich-attackiert-sos-kinderdorf-international.html"><span class="toc-num">21</span><span class="toc-art-title">SOS Австрия атакува SOS International</span></a></li>
        <li class="toc-item"><a class="toc-link" href="22-schon-17-falle-neue-missbrauchsvorwurfe-gegen-sos-kinderdorf-grunder-gmeiner.html"><span class="toc-num">22</span><span class="toc-art-title">Вече 17 случая: нови обвинения срещу основателя Гмайнер</span></a></li>
        <li class="toc-item"><a class="toc-link" href="23-nach-falter-enthullungen-uber-sos-kinderdorf-karnten-andert-kinderhilfe-gesetz.html"><span class="toc-num">23</span><span class="toc-art-title">След разкритията на FALTER: Каринтия променя закона за помощ на децата</span></a></li>
        <li class="toc-item"><a class="toc-link" href="24-sos-kinderdorf-grunder-gmeiner-der-tater-der-selbst-hilfe-gebraucht-hatte.html"><span class="toc-num">24</span><span class="toc-art-title">Основателят Гмайнер: Извършителят, който сам се нуждаел от помощ</span></a></li>
        <li class="toc-item"><a class="toc-link" href="25-vom-missbrauch-betroffen-hermann-gmeiner-und-wir.html"><span class="toc-num">25</span><span class="toc-art-title">Засегнати от неподобаващо отношение: Херман Гмайнер и ние</span></a></li>
        <li class="toc-item"><a class="toc-link" href="26-sos-kinderdorf-grunder-hermann-gmeiner-es-wird-finster-um-die-lichtgestalt.html"><span class="toc-num">26</span><span class="toc-art-title">Помръква около светлата фигура</span></a></li>
        <li class="toc-item"><a class="toc-link" href="27-sos-kinderdorf-hermann-gmeiner-und-die-abgrunde-der-guten-autoritat.html"><span class="toc-num">27</span><span class="toc-art-title">Херман Гмайнер и бездните на добрия авторитет</span></a></li>
        <li class="toc-item"><a class="toc-link" href="28-christian-moser-sos-kinderdorf-chef-nach-falter-enthullung-vom-dienst-freigestel.html"><span class="toc-num">28</span><span class="toc-art-title">Кристиан Мозер: Управител на SOS освободен от длъжност</span></a></li>
        <li class="toc-item"><a class="toc-link" href="29-vertrag-von-geschaftsfuhrer-christian-moser-gekundigt-sos.html"><span class="toc-num">29</span><span class="toc-art-title">Договорът на управителя Кристиан Мозер прекратен</span></a></li>
        <li class="toc-item"><a class="toc-link" href="30-991-seitiger-bericht-an-staatsanwaltschaft.html"><span class="toc-num">30</span><span class="toc-art-title">991-страничен доклад до прокуратурата</span></a></li>
      </ol>
    </section>
    <div class="toc-cta">
      <a class="primary-button" href="01-sos-kinderdorf-padophiler-grossspender-suchte-auch-die-wiener-sangerknaben-heim.html">Продължи да четеш</a>
      <p class="toc-meta">30 статии</p>
    </div>
  </article>
</main>
</body>
</html>
"""
with open(os.path.join(DST, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(index)
print("Index created.")
print("All done!")
