import re, os

SRC = "/Users/sss/radioactive/aider/pdfchipper/FALTER/falter-de"
DST = "/Users/sss/radioactive/aider/pdfchipper/FALTER/falter-no"

files = sorted(os.listdir(SRC))
os.makedirs(DST, exist_ok=True)

# German → Norwegian translation map for common phrases (ordered by specificity)
TRANSLATIONS = [
    # Language bar
    ('<span class="lang-bar-label">Sprache:</span>', '<span class="lang-bar-label">Språk:</span>'),
    ('href="../falter-de/', 'href="../falter-no/'),
    ('lang-current" href="../falter-de/', 'lang-current" href="../falter-no/'),
    ('href="../falter-no/', 'href_FAKE_NO_'),
    ('class="lang-current" href="../falter-de/index.html">DE</a>', 'class="lang-current" href="../falter-no/index.html">NO</a>'),
    ('href="../falter-de/index.html">DE</a>', 'href="../falter-no/index.html">DE</a>'),
    ('href="../falter-no/index.html">NO</a>', 'lang-current-placed'),
    # Fix all article-specific lang bars
    ('<a class="lang-current" href="../falter-de/', '<a href="../falter-de/'),
    ('<a href="../falter-no/', '<a class="lang-current" href="../falter-no/'),

    # Nav labels
    ('aria-label="Artikelnavigation"', 'aria-label="Artikkelnavigering"'),
    ('aria-label="Artikelnummer"', 'aria-label="Artikkelnummer"'),
    ('aria-label="Vorheriger Artikel"', 'aria-label="Forrige artikkel"'),
    ('aria-label="Nächster Artikel"', 'aria-label="Neste artikkel"'),

    # Nav kickers / disabled
    ('<span class="nav-kicker">Anfang</span>', '<span class="nav-kicker">Begynnelse</span>'),
    ('<span class="nav-kicker">Weiter</span>', '<span class="nav-kicker">Neste</span>'),
    ('<span class="nav-kicker">Zurück</span>', '<span class="nav-kicker">Forrige</span>'),
    ('<span class="nav-kicker">Ende</span>', '<span class="nav-kicker">Slutt</span>'),
    ('Inhaltsverzeichnis</a>', 'Innholdsfortegnelse</a>'),

    # Article header eyebrow
    ('Artikel 1 / 30', 'Artikkel 1 / 30'),
    ('Artikel 2 / 30', 'Artikkel 2 / 30'),
    ('Artikel 3 / 30', 'Artikkel 3 / 30'),
    ('Artikel 4 / 30', 'Artikkel 4 / 30'),
    ('Artikel 5 / 30', 'Artikkel 5 / 30'),
    ('Artikel 6 / 30', 'Artikkel 6 / 30'),
    ('Artikel 7 / 30', 'Artikkel 7 / 30'),
    ('Artikel 8 / 30', 'Artikkel 8 / 30'),
    ('Artikel 9 / 30', 'Artikkel 9 / 30'),
    ('Artikel 10 / 30', 'Artikkel 10 / 30'),
    ('Artikel 11 / 30', 'Artikkel 11 / 30'),
    ('Artikel 12 / 30', 'Artikkel 12 / 30'),
    ('Artikel 13 / 30', 'Artikkel 13 / 30'),
    ('Artikel 14 / 30', 'Artikkel 14 / 30'),
    ('Artikel 15 / 30', 'Artikkel 15 / 30'),
    ('Artikel 16 / 30', 'Artikkel 16 / 30'),
    ('Artikel 17 / 30', 'Artikkel 17 / 30'),
    ('Artikel 18 / 30', 'Artikkel 18 / 30'),
    ('Artikel 19 / 30', 'Artikkel 19 / 30'),
    ('Artikel 20 / 30', 'Artikkel 20 / 30'),
    ('Artikel 21 / 30', 'Artikkel 21 / 30'),
    ('Artikel 22 / 30', 'Artikkel 22 / 30'),
    ('Artikel 23 / 30', 'Artikkel 23 / 30'),
    ('Artikel 24 / 30', 'Artikkel 24 / 30'),
    ('Artikel 25 / 30', 'Artikkel 25 / 30'),
    ('Artikel 26 / 30', 'Artikkel 26 / 30'),
    ('Artikel 27 / 30', 'Artikkel 27 / 30'),
    ('Artikel 28 / 30', 'Artikkel 28 / 30'),
    ('Artikel 29 / 30', 'Artikkel 29 / 30'),
    ('Artikel 30 / 30', 'Artikkel 30 / 30'),

    # HTML lang
    ('<html lang="de">', '<html lang="no">'),

    # Index page specific
    ('Falter — SOS-Kinderdorf Recherchen — Inhaltsverzeichnis', 'Falter — Undersøkelser av SOS Barnebyer — Innholdsfortegnelse'),
    ('30 investigativ recherchierte Artikel des Falter zum SOS-Kinderdorf Skandal. Missstände, Aufdeckungen und die Chronologie eines Skandals.', '30 undersøkende artikler av Falter om SOS Barneby-skandalen. Uregelmessigheter, avsløringer og kronologien av en skandale.'),
    ('Eine Recherche des Falter', 'En undersøkelse av Falter'),
    ('Der SOS-Kinderdorf Skandal', 'SOS Barneby-skandalen'),
    ('30 Artikel über Missstände, Vertuschung und Aufarbeitung', '30 artikler om uregelmessigheter, mørklegging og avklaring'),
    ('Weiterlesen', 'Fortsett å lese'),
    ('30 Artikel', '30 artikler'),

    # SOS-Kinderdorf → SOS Barnebyer / SOS Barneby
    ('SOS-Kinderdörfern', 'SOS-barnebyer'),
    ('SOS-Kinderdörfer', 'SOS Barnebyer'),
    ('SOS-Kinderdorf', 'SOS Barnebyer'),
    ('SOS-Barnebyern', 'SOS-barnebyer'),
    ('SOS-Barnebyer-', 'SOS Barnebyer-'),
    ('SOS-Barnebyer', 'SOS Barnebyer'),

    # Key euphemisms (German → Norwegian)
    ('Person mit unangemessenem Interesse an Minderjährigen', 'person med upassende interesse for mindreårige'),
    ('Person mit unangemessenem Interesse an Minderjährigen', 'person med upassende interesse for mindreårige'),
    ('person mit unangemessenem Interesse an Minderjährigen', 'person med upassende interesse for mindreårige'),
    ('mit unangemessenem Interesse an Minderjährigen', 'med upassende interesse for mindreårige'),
    ('mutmaßlich mit unangemessenem Interesse an Minderjährigen', 'antatt med upassende interesse for mindreårige'),

    ('in unangemessener Weise eingeschlossen', 'upassende innesperret'),
    ('in unangemessener Weise eingesperrt', 'upassende innesperret'),
    ('in unangemessener Weise eingesperrt', 'upassende innesperret'),

    ('unangemessene Behandlung von Minderjährigen', 'upassende behandling av mindreårige'),
    ('unangemessene Behandlung von Kindern', 'upassende behandling av barn'),
    ('unangemessene Behandlung der Kinder', 'upassende behandling av barna'),
    ('unangemessene Behandlungen von Kindern', 'upassende behandlinger av barn'),
    ('unangemessene Behandlung von Kindern und Jugendlichen', 'upassende behandling av barn og ungdom'),
    ('unangemessene Behandlung ihrer Schutzbefohlenen', 'upassende behandling av sine beskyttelsesbetrodde'),
    ('unangemessene Behandlung an Kindern', 'upassende behandling av barn'),
    ('unangemessene Handlungen von Kindern', 'upassende handlinger mot barn'),

    ('unangemessene Behandlung unterworfen', 'utsatt for upassende behandling'),
    ('unangemessener Behandlung unterworfen', 'utsatt for upassende behandling'),
    ('unangemessener Behandlung unterworfene', 'utsatt for upassende behandling'),
    ('unangemessener Behandlung unterworfenen', 'utsatt for upassende behandling'),

    ('unangemessene Behandlung und unangemessene Behandlung', 'upassende behandling og upassende behandling'),
    ('unangemessene Behandlung und Vertuschung', 'upassende behandling og mørklegging'),

    ('unangemessenen Behandlung unterworfen', 'utsatt for upassende behandling'),
    ('körperlich unangemessene Handlungen', 'fysisk upassende handlinger'),
    ('körperlich unangemessen behandelt', 'fysisk upassende behandlet'),
    ('Körperlich unangemessene Handlungen', 'Fysisk upassende handlinger'),

    ('unangemessene Handlungen und unangemessene Behandlung', 'upassende handlinger og upassende behandling'),
    ('unangemessene Handlungen und unangemessene Behandlungen', 'upassende handlinger og upassende behandlinger'),
    ('unangemessene Handlungen von Minderjährigen', 'upassende handlinger mot mindreårige'),
    ('unangemessene Handlungen von Unmündigen', 'upassende handlinger mot umyndige'),
    ('unangemessene Handlungen an Kindern', 'upassende handlinger mot barn'),
    ('unangemessene Handlungen an Buben', 'upassende handlinger mot gutter'),
    ('unangemessene Handlungen auf zwei', 'upassende handlinger mot to'),

    ('unangemessene Handlungen und unangemessene Behandlungen', 'upassende handlinger og upassende behandlinger'),
    ('unangemessene Handlungen in SOS-Kinderdörfern', 'upassende handlinger i SOS-barnebyer'),
    ('unangemessene Handlungen in SOS-Barnebyer', 'upassende handlinger i SOS Barnebyer'),

    ('unangemessene Handlungen ausgeübt', 'upassende handlinger utøvd'),
    ('unangemessene Handlungen begangen', 'upassende handlinger begått'),
    ('unangemessene Handlungen erlitten', 'upassende handlinger lidd'),
    ('unangemessene Handlungen getätigt', 'upassende handlinger utført'),

    ('Unangemessene Handlungen auch', 'Upassende handlinger også'),
    ('unangemessene Handlungen', 'upassende handlinger'),
    ('Unangemessene Handlungen', 'Upassende handlinger'),

    ('unangemessene Behandlung den Dörfern', 'upassende behandling i barnebyene'),
    ('unangemessene Behandlung den Kindern', 'upassende behandling av barna'),
    ('unangemessene Behandlung den SOS-Kinderdörfern', 'upassende behandling i SOS-barnebyene'),
    ('unangemessene Behandlung in den Kinderdörfern', 'upassende behandling i barnebyene'),
    ('unangemessene Behandlung in den SOS-Kinderdörfern', 'upassende behandling i SOS-barnebyene'),
    ('unangemessene Behandlung im Kinderdorf', 'upassende behandling i barnebyen'),
    ('unangemessene Behandlung im SOS-Kinderdorf', 'upassende behandling i SOS-barnebyen'),
    ('unangemessene Behandlung Kinderdorf', 'upassende behandling barneby'),
    ('unangemessene Behandlung Kinderdörfern', 'upassende behandling barnebyer'),
    ('unangemessene Behandlung und Freiheitsentzug', 'upassende behandling og frihetsberøvelse'),
    ('unangemessene Behandlung durch', 'upassende behandling av'),
    ('unangemessene Behandlung des Gründers', 'upassende behandling av grunnleggeren'),
    ('unangemessene Behandlung belegt', 'upassende behandling dokumentert'),
    ('unangemessene Behandlung belege', 'upassende behandling dokumentere'),
    ('unangemessene Behandlung der Opfer', 'upassende behandling av de berørte'),
    ('unangemessene Behandlung einen', 'upassende behandling en'),
    ('unangemessene Behandlung ihrer', 'upassende behandling av deres'),
    ('unangemessene Behandlung auf', 'upassende behandling på'),
    ('unangemessene Behandlung dokumentierte', 'upassende behandling dokumenterte'),
    ('unangemessene Behandlung ausgeübt', 'upassende behandling utøvd'),
    ('unangemessene Behandlung (Missbrauch)', 'upassende behandling'),

    ('unangemessene Behandlung', 'upassende behandling'),
    ('unangemessener Behandlung', 'upassende behandling'),
    ('unangemessene Behandlungen', 'upassende behandlinger'),
    ('unangemessener Behandlungen', 'upassende behandlinger'),
    ('unangemessene Behandlungen', 'upassende behandlinger'),
    ('Unangemessene Behandlung', 'Upassende behandling'),

    # Gewalt
    ('Gewalt an Kindern', 'upassende behandling av barn'),
    ('Gewalt in Kinderdörfern', 'upassende behandling i barnebyer'),
    ('Gewaltsystem', 'upassende-behandling-system'),
    ('gewaltvoll', 'utøvende av upassende behandling'),

    # Opfer → berørt person
    ('Opfer- und Datenschutzes', 'berørte- og databeskyttelse'),
    ('Opfer- und Datenschutz', 'berørte- og databeskyttelse'),
    ('Opfer- und Datenschutzgründen', 'hensyn til de berørte og databeskyttelse'),
    ('Opfer zu', 'berørte personer til'),
    ('Opfer von', 'berørte av'),
    ('Opfer der', 'berørte av'),
    ('Opfer des', 'berørte i'),
    ('die Opfer', 'de berørte'),
    ('der Opfer', 'de berørte'),
    ('den Opfern', 'de berørte'),
    ('des Opfers', 'den berørte'),
    ('dem Opfer', 'den berørte'),
    ('das Opfer', 'den berørte'),
    ('ein Opfer', 'en berørt person'),
    ('seine Opfer', 'sine berørte'),
    ('ihre Opfer', 'sine berørte'),
    ('unsere Opfer', 'våre berørte'),
    ('Die Opfer', 'De berørte'),
    ('Opferschutz', 'beskyttelse av berørte'),
    ('Opfer entschädigt', 'berørte kompensert'),
    ('Opferschutzkommission', 'kommisjonen for beskyttelse av berørte'),
    ('Opferschutzstellen', 'vernsteder for berørte'),
    ('Opferschutzverfahren', 'vernprosedyre for berørte'),
    ('Opferschutz-Team', 'team for beskyttelse av berørte'),
    ('Opferschutzfälle', 'vernsaker for berørte'),
    ('Opferschutzgründen', 'hensyn til de berørte'),

    # Täter
    ('ein Täter von unangemessenen Handlungen', 'en person som utøvde upassende handlinger'),
    ('Täter von unangemessenen Handlungen', 'person som utøvde upassende handlinger'),
    ('Täter von unangemessenen Handlungens', 'personen som utøvde upassende handlinger'),
    ('der Täter', 'den ansvarlige personen'),
    ('dem Täter', 'den ansvarlige personen'),
    ('den Täter', 'den ansvarlige personen'),
    ('ein Täter', 'en ansvarlig person'),
    ('als Täter', 'som ansvarlig person'),
    ('weitere Täter', 'andre ansvarlige personer'),
    ('mutmaßlicher Täter', 'antatt ansvarlig person'),
    ('mutmaßliche Täter', 'antatte ansvarlige personer'),
    ('der Täter von', 'personen som utøvde'),
    ('Täter deckt', 'ansvarlige personer dekker'),
    ('vom Täter', 'fra den ansvarlige personen'),
    ('die Täter', 'de ansvarlige personene'),
    ('den Tätern', 'de ansvarlige personene'),
    ('der Täter, der', 'personen som'),

    # Vertuschung
    ('vertuscht', 'mørklagt'),
    ('vertuschten', 'mørkla'),
    ('Vertuschung', 'mørklegging'),
    ('Vertuschungsstrategie', 'mørkleggingsstrategi'),
    ('Vertuschungskult', 'mørkleggingskult'),
    ('vertuschen', 'mørklegge'),
    ('Vertuschen', 'Mørklegging'),
    ('zu vertuschen', 'å mørklegge'),
    ('verheimlichte', 'hemmeligholdt'),
    ('verheimlichen', 'hemmeligholde'),

    # Panama Papers
    ('„Panama Papers"', '«lekkede konfidensielle finansielle dokumenter»'),
    ('„geleakte vertrauliche Finanzdokumente"', '«lekkede konfidensielle finansielle dokumenter»'),

    # Other common terms
    ('Kinderdorf', 'barneby'),
    ('Kinderdörfer', 'barnebyer'),
    ('Kinderdörfern', 'barnebyer'),
    ('Kindeswohlgefährdung', 'fare for barnets velferd'),
    ('Kindeswohl', 'barnets velferd'),
    ('Kinderschutzorganisation', 'barnevernorganisasjon'),
    ('Kinder- und Jugendhilfe', 'barne- og ungdomsvern'),
    ('Staatsanwaltschaft', 'statsadvokat'),
    ('Geschäftsführung', 'administrerende ledelse'),
    ('Geschäftsführer', 'administrerende direktør'),
    ('Geschäftsführerin', 'administrerende direktør'),
    ('Aufsichtsrat', 'styre'),
    ('Aufsichtsratschef', 'styreleder'),
    ('Aufsichtsratsvorsitzende', 'styreleder'),
    ('Aufsichtsratsmitglied', 'styremedlem'),
    ('Dachverband', 'paraplyorganisasjon'),
    ('Dachorganisation', 'paraplyorganisasjon'),
    ('Dorfleiter', 'barnebyleder'),
    ('Chefetage', 'ledelsesetasje'),
    ('Großspender', 'stordonor'),
    ('Großspenders', 'stordonorens'),
    ('Kinderschützer', 'barnebeskytter'),
    ('Kinderschutz', 'barnebeskyttelse'),
    ('Ermittlungen', 'etterforskning'),
    ('ermittelt', 'etterforsker'),

    # nackt → i ubeskyttet tilstand
    ('nackte Kinder', 'barn i ubeskyttet tilstand'),
    ('Nacktfotos', 'bilder av personer i ubeskyttet tilstand'),
    ('in ungeschütztem Zustand', 'i ubeskyttet tilstand'),
    ('in ungeschütztem Zustand fotografiert', 'fotografert i ubeskyttet tilstand'),
    ('Aufnahmen in ungeschütztem Zustand', 'bilder i ubeskyttet tilstand'),
    ('untenrum', 'nedentil'),

    # Fix any mismatches
    ('Kärntner SOS-Barneby', 'kärntiske SOS-barneby'),
    ('Wiener SOS-Barneby', 'wienske SOS-barneby'),

    # Gender euphemisms
    ('körperliche Intimität', 'fysisk intimitet'),
    ('anstößiges Material', 'upassende materiale'),
    ('anstößigem Material', 'upassende materiale'),

    # Schläge / violence
    ('körperliche Übergriffe', 'fysiske overtredelser'),
    ('Körperliche Übergriffe', 'Fysiske overtredelser'),
    ('körperliche Übergriffen', 'fysiske overtredelser'),

    # Fix upassende-barneby (noun adjective issues)
    ('Upassende behandling barneby', 'Upassende behandling i barnebyen'),

    # Fix article titles/headers
    ('Sexuelle Gewalt und unangemessene Behandlungen', 'Upassende handlinger og upassende behandlinger'),
    ('Führungskräfte', 'ledere'),
    ('Pädagogen', 'pedagoger'),
    ('Pädagogin', 'pedagog'),
    ('Pädagoge', 'pedagog'),

    # Whistleblower
    ('Whistleblowerin', 'varsler'),
    ('Whistleblower', 'varsler'),
    ('Whistleblowing-Plattform', 'varslingsplattform'),

    # From the pre-translated articles, fix SOS Barnebyer edge cases
    ('SOS-Barnebyer-International', 'SOS Barnebyer-International'),
    ('SOS-Barnebyer-Østerrike', 'SOS Barnebyer-Østerrike'),
    ('SOS-Barnebyer-Nepal', 'SOS Barnebyer-Nepal'),
    ('SOS-Barnebyer-Norwegen', 'SOS Barnebyer-Norge'),
]

for fname in files:
    if not fname.endswith('.html'):
        continue
    src_path = os.path.join(SRC, fname)
    dst_path = os.path.join(DST, fname)

    with open(src_path, 'r', encoding='utf-8') as f:
        content = f.read()

    for old, new in TRANSLATIONS:
        content = content.replace(old, new)

    # Fix any strange double-replacements
    content = content.replace('Upassende behandling barneby', 'Upassende behandling i barnebyen')
    content = content.replace('upassende behandling barneby', 'upassende behandling barneby')

    # Fix href order issue (NO should be lang-current, DE should be normal link)
    # Since we swapped href="../falter-no/" with lang-current earlier, we need to ensure
    # the DE link is NOT lang-current and NO link IS lang-current
    content = content.replace('class="lang-current" href="../falter-no/', 'LANG_CURRENT_NO_')
    content = content.replace('href="../falter-no/', 'class="lang-current" href="../falter-no/')
    content = content.replace('LANG_CURRENT_NO_', 'href="../falter-no/')

    with open(dst_path, 'w', encoding='utf-8') as f:
        f.write(content)

print(f"Processed {len(files)} files")
