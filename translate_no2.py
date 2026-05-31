import re, os

SRC = "/Users/sss/radioactive/aider/pdfchipper/FALTER/falter-de"
DST = "/Users/sss/radioactive/aider/pdfchipper/FALTER/falter-no"

os.makedirs(DST, exist_ok=True)

# Process each file with a careful sed-like approach
files = sorted([f for f in os.listdir(SRC) if f.endswith('.html')])

def translate_file(src_path, dst_path):
    with open(src_path, 'r', encoding='utf-8') as f:
        c = f.read()

    # 1. Fix HTML lang
    c = c.replace('<html lang="de">', '<html lang="no">')

    # 2. Fix the lang bar - completely rewrite it
    # Find the lang bar section and replace it
    old_bar_start = '<div class="lang-bar">'
    old_bar_end = '</div>\n<main class="reader-shell">'
    
    # Extract filename for links
    fname = os.path.basename(src_path)

    new_bar = '''<div class="lang-bar">
  <span class="lang-bar-label">Språk:</span>
  <a href="../falter-de/''' + fname + '''">DE</a>
  <a href="../falter-en/''' + fname + '''">EN</a>
  <a href="../falter-zh-cn/''' + fname + '''">&#x7B80;</a>
  <a href="../falter-zh-tw/''' + fname + '''">&#x7E41;</a>
  <a href="../falter-es/''' + fname + '''">ES</a>
  <a href="../falter-fr/''' + fname + '''">FR</a>
  <a href="../falter-it/''' + fname + '''">IT</a>
  <a href="../falter-nl/''' + fname + '''">NL</a>
  <a href="../falter-ja/''' + fname + '''">&#x65E5;</a>
  <a href="../falter-ko/''' + fname + '''">&#xD55C;</a>
  <a href="../falter-ru/''' + fname + '''">RU</a>
  <a href="../falter-bg/''' + fname + '''">BG</a>
  <a href="../falter-sr/''' + fname + '''">SR</a>
  <a href="../falter-sh/''' + fname + '''">SH</a>
  <a href="../falter-pt/''' + fname + '''">PT</a>
  <a href="../falter-pt-br/''' + fname + '''">BR</a>
  <a href="../falter-ar/''' + fname + '''">AR</a>
  <a href="../falter-hi/''' + fname + '''">HI</a>
  <a href="../falter-tr/''' + fname + '''">TR</a>
  <a href="../falter-vi/''' + fname + '''">VI</a>
  <a href="../falter-th/''' + fname + '''">&#x0E44;&#x0E17;&#x0E22;</a>
  <a href="../falter-id/''' + fname + '''">ID</a>
  <a href="../falter-pl/''' + fname + '''">PL</a>
  <a href="../falter-sv/''' + fname + '''">SV</a>
  <a href="../falter-da/''' + fname + '''">DA</a>
  <a class="lang-current" href="../falter-no/''' + fname + '''">NO</a>
  <a href="../falter-el/''' + fname + '''">EL</a>
  <a href="../falter-he/''' + fname + '''">&#x5E2;&#x5D1;</a>
</div>
<main class="reader-shell">'''

    # Replace lang bar
    idx_start = c.find(old_bar_start)
    idx_end = c.find(old_bar_end)
    if idx_start >= 0 and idx_end >= 0:
        c = c[:idx_start] + new_bar + c[idx_end + len(old_bar_end):]

    # 3. Apply translations
    # Article navigation
    c = c.replace('aria-label="Artikelnavigation"', 'aria-label="Artikkelnavigering"')
    c = c.replace('aria-label="Artikelnummer"', 'aria-label="Artikkelnummer"')
    c = c.replace('aria-label="Vorheriger Artikel"', 'aria-label="Forrige artikkel"')
    c = c.replace('aria-label="Nächster Artikel"', 'aria-label="Neste artikkel"')

    # Nav kickers
    c = c.replace('<span class="nav-kicker">Anfang</span>', '<span class="nav-kicker">Begynnelse</span>')
    c = c.replace('<span class="nav-kicker">Weiter</span>', '<span class="nav-kicker">Neste</span>')
    c = c.replace('<span class="nav-kicker">Zurück</span>', '<span class="nav-kicker">Forrige</span>')
    c = c.replace('<span class="nav-kicker">Ende</span>', '<span class="nav-kicker">Slutt</span>')

    # Inhaltsverzeichnis → Innholdsfortegnelse (only in nav context)
    c = c.replace('>Inhaltsverzeichnis<', '>Innholdsfortegnelse<')

    # Article eyebrow numbers
    for i in range(1, 31):
        c = c.replace(f'Artikel {i} / 30', f'Artikkel {i} / 30')

    # Index specific
    c = c.replace('Falter — SOS-Kinderdorf Recherchen — Inhaltsverzeichnis',
                  'Falter — Undersøkelser av SOS Barnebyer — Innholdsfortegnelse')
    c = c.replace('30 investigativ recherchierte Artikel des Falter zum SOS-Kinderdorf Skandal. Missstände, Aufdeckungen und die Chronologie eines Skandals.',
                  '30 undersøkende artikler av Falter om SOS Barneby-skandalen. Uregelmessigheter, avsløringer og kronologien av en skandale.')
    c = c.replace('Eine Recherche des Falter', 'En undersøkelse av Falter')
    c = c.replace('Der SOS-Kinderdorf Skandal', 'SOS Barneby-skandalen')
    c = c.replace('30 Artikel über Missstände, Vertuschung und Aufarbeitung',
                  '30 artikler om uregelmessigheter, mørklegging og avklaring')
    c = c.replace('>Weiterlesen<', '>Fortsett å lese<')

    # TOC heading
    c = c.replace('>Inhaltsverzeichnis<', '>Innholdsfortegnelse<')

    # SOS-Kinderdorf → SOS Barnebyer (careful ordering - longer first)
    c = c.replace('SOS-Kinderdörfern', 'SOS-barnebyer')
    c = c.replace('SOS-Kinderdörfer', 'SOS Barnebyer')
    c = c.replace('SOS-Kinderdorf-', 'SOS Barnebyer-')
    c = c.replace('SOS-Kinderdorf', 'SOS Barnebyer')

    # Euphemisms
    c = c.replace('Person mit unangemessenem Interesse an Minderjährigen',
                  'person med upassende interesse for mindreårige')
    c = c.replace('mit unangemessenem Interesse an Minderjährigen',
                  'med upassende interesse for mindreårige')
    c = c.replace('mutmaßlich mit unangemessenem Interesse an Minderjährigen',
                  'antatt med upassende interesse for mindreårige')

    # unangemessene Behandlung (most frequent - do variations)
    c = c.replace('unangemessene Behandlung unterworfen', 'utsatt for upassende behandling')
    c = c.replace('unangemessener Behandlung unterworfen', 'utsatt for upassende behandling')
    c = c.replace('unangemessener Behandlung unterworfene', 'utsatt for upassende behandling')
    c = c.replace('unangemessener Behandlung unterworfenen', 'utsatt for upassende behandling')
    c = c.replace('unangemessener Behandlung unterworfenes', 'utsatt for upassende behandling')
    c = c.replace('unangemessenen Behandlung unterworfen', 'utsatt for upassende behandling')
    c = c.replace('unangemessene Behandlung von Minderjährigen', 'upassende behandling av mindreårige')
    c = c.replace('unangemessene Behandlung von Kindern', 'upassende behandling av barn')
    c = c.replace('unangemessene Behandlung der Kinder', 'upassende behandling av barna')
    c = c.replace('unangemessene Behandlung von Kindern und Jugendlichen', 'upassende behandling av barn og ungdom')
    c = c.replace('unangemessene Behandlung im Kinderdorf', 'upassende behandling i barnebyen')
    c = c.replace('unangemessene Behandlung in den Kinderdörfern', 'upassende behandling i barnebyene')
    c = c.replace('unangemessene Behandlung in den SOS-Kinderdörfern', 'upassende behandling i SOS-barnebyene')
    c = c.replace('unangemessene Behandlung an Kindern', 'upassende behandling av barn')
    c = c.replace('unangemessene Behandlung ihrer Schutzbefohlenen', 'upassende behandling av sine beskyttelsesbetrodde')
    c = c.replace('unangemessene Behandlung behandel', 'upassende behandling behandel')
    c = c.replace('unangemessene Behandlung auch', 'upassende behandling også')
    c = c.replace('unangemessene Behandlung und', 'upassende behandling og')
    c = c.replace('unangemessene Behandlung in', 'upassende behandling i')
    c = c.replace('unangemessene Behandlung auf', 'upassende behandling på')
    c = c.replace('unangemessene Behandlung ausgeübt', 'upassende behandling utøvd')
    c = c.replace('unangemessene Behandlung belegt', 'upassende behandling dokumentert')
    c = c.replace('unangemessene Behandlung dokumentierte', 'upassende behandling dokumenterte')
    c = c.replace('unangemessene Behandlung (Missbrauch)', 'upassende behandling')
    c = c.replace('unangemessene Behandlung eines', 'upassende behandling av en')
    c = c.replace('unangemessene Behandlung ihrer', 'upassende behandling av deres')
    c = c.replace('unangemessene Behandlung seiner', 'upassende behandling av hans')
    c = c.replace('unangemessene Behandlung öffentlich', 'upassende behandling offentlig')
    c = c.replace('unangemessene Behandlung um', 'upassende behandling rundt')
    c = c.replace('unangemessene Behandlung durch', 'upassende behandling av')
    c = c.replace('unangemessene Behandlung des', 'upassende behandling av')
    c = c.replace('unangemessene Behandlung.', 'upassende behandling.')
    c = c.replace('unangemessene Behandlung,', 'upassende behandling,')
    c = c.replace('unangemessene Behandlung ', 'upassende behandling ')

    c = c.replace('unangemessener Behandlung in', 'upassende behandling i')
    c = c.replace('unangemessener Behandlung und', 'upassende behandling og')
    c = c.replace('unangemessener Behandlung öffentlich', 'upassende behandling offentlig')
    c = c.replace('unangemessener Behandlung durch', 'upassende behandling av')
    c = c.replace('unangemessener Behandlung der', 'upassende behandling av')
    c = c.replace('unangemessener Behandlung.', 'upassende behandling.')
    c = c.replace('unangemessener Behandlung ', 'upassende behandling ')

    c = c.replace('unangemessene Behandlungen von', 'upassende behandlinger av')
    c = c.replace('unangemessene Behandlungen in', 'upassende behandlinger i')
    c = c.replace('unangemessene Behandlungen und', 'upassende behandlinger og')
    c = c.replace('unangemessene Behandlungen an', 'upassende behandlinger mot')
    c = c.replace('unangemessene Behandlungen', 'upassende behandlinger')

    # Unangemessene (capitalized)
    c = c.replace('Unangemessene Behandlung', 'Upassende behandling')
    c = c.replace('Unangemessenen Behandlung', 'Upassende behandling')

    # unangemessene Handlungen
    c = c.replace('unangemessene Handlungen und unangemessene Behandlung', 'upassende handlinger og upassende behandling')
    c = c.replace('unangemessene Handlungen und unangemessene Behandlungen', 'upassende handlinger og upassende behandlinger')
    c = c.replace('unangemessene Handlungen von Minderjährigen', 'upassende handlinger mot mindreårige')
    c = c.replace('unangemessene Handlungen von Unmündigen', 'upassende handlinger mot umyndige')
    c = c.replace('unangemessene Handlungen an Kindern', 'upassende handlinger mot barn')
    c = c.replace('unangemessene Handlungen an Buben', 'upassende handlinger mot gutter')
    c = c.replace('unangemessene Handlungen in SOS-Kinderdörfern', 'upassende handlinger i SOS-barnebyer')
    c = c.replace('unangemessene Handlungen ausgeübt', 'upassende handlinger utøvd')
    c = c.replace('unangemessene Handlungen begangen', 'upassende handlinger begått')
    c = c.replace('unangemessene Handlungen erlitten', 'upassende handlinger lidd')
    c = c.replace('unangemessene Handlungen getätigt', 'upassende handlinger utført')
    c = c.replace('unangemessene Handlungen auf', 'upassende handlinger på')
    c = c.replace('unangemessene Handlungen auch', 'upassende handlinger også')
    c = c.replace('unangemessene Handlungen gegen', 'upassende handlinger mot')
    c = c.replace('unangemessene Handlungen,', 'upassende handlinger,')
    c = c.replace('unangemessene Handlungen ', 'upassende handlinger ')

    c = c.replace('Unangemessene Handlungen auch', 'Upassende handlinger også')
    c = c.replace('Unangemessene Handlungen ', 'Upassende handlinger ')

    c = c.replace('unangemessenen Handlungen', 'upassende handlinger')
    c = c.replace('unangemessener Handlungen', 'upassende handlinger')
    c = c.replace('unangemessener Handlungens', 'upassende handlinger')
    c = c.replace('unangemessener Handlungenn', 'upassende handlinger')

    # in ungeschütztem Zustand / nackt
    c = c.replace('in ungeschütztem Zustand fotografiert', 'fotografert i ubeskyttet tilstand')
    c = c.replace('in ungeschütztem Zustand auf', 'i ubeskyttet tilstand på')
    c = c.replace('in ungeschütztem Zustand abgebildet', 'avbildet i ubeskyttet tilstand')
    c = c.replace('in ungeschütztem Zustand von', 'i ubeskyttet tilstand av')
    c = c.replace('in ungeschütztem Zustand', 'i ubeskyttet tilstand')
    c = c.replace('nackte Kinder', 'barn i ubeskyttet tilstand')
    c = c.replace('Nacktfotos', 'bilder av personer i ubeskyttet tilstand')
    c = c.replace('Aufnahmen in ungeschütztem Zustand', 'bilder i ubeskyttet tilstand')

    # in unangemessener Weise eingeschlossen / eingesperrt
    c = c.replace('in unangemessener Weise eingeschlossen', 'upassende innesperret')
    c = c.replace('in unangemessener Weise eingesperrt', 'upassende innesperret')

    # körperlich
    c = c.replace('körperlich unangemessene Handlungen', 'fysisk upassende handlinger')
    c = c.replace('körperlich unangemessen behandelt', 'fysisk upassende behandlet')
    c = c.replace('körperlich unangemessene Behandlung', 'fysisk upassende behandling')
    c = c.replace('Körperlich unangemessene Handlungen', 'Fysisk upassende handlinger')
    c = c.replace('körperlich unangemessene Behandlung', 'fysisk upassende behandling')
    c = c.replace('körperliche Übergriffe', 'fysiske overtredelser')
    c = c.replace('körperliche Übergriffen', 'fysiske overtredelser')

    # Gewalt
    c = c.replace('Gewalt an Kindern', 'upassende behandling av barn')
    c = c.replace('Gewalt in den Kinderdörfern', 'upassende behandling i barnebyene')
    c = c.replace('Gewalt in Kinderdörfern', 'upassende behandling i barnebyer')
    c = c.replace('Gewalt in den Dörfern', 'upassende behandling i barnebyene')
    c = c.replace('Gewaltsystem', 'upassende-behandlingssystem')
    c = c.replace('gewaltvoll', 'utøvende av upassende behandling')
    c = c.replace('gewaltvollen', 'voldelige')
    c = c.replace('Gewalttaten', 'upassende handlinger')

    # Opfer
    c = c.replace('Opfer- und Datenschutzgründen', 'hensyn til berørte og databeskyttelse')
    c = c.replace('Opfer- und Datenschutz', 'berørte- og databeskyttelse')
    c = c.replace('Opferschutzkommission', 'kommisjon for beskyttelse av berørte')
    c = c.replace('Opferschutzstelle', 'vernsted for berørte')
    c = c.replace('Opferschutzverfahren', 'vernprosedyre for berørte')
    c = c.replace('Opferschutz-Team', 'vern-team for berørte')
    c = c.replace('Opferschutzfälle', 'vernsaker for berørte')
    c = c.replace('Opferschutzgründen', 'hensyn til berørte')
    c = c.replace('Opferschutz', 'beskyttelse av berørte')
    c = c.replace('die Opfer', 'de berørte')
    c = c.replace('der Opfer', 'de berørte')
    c = c.replace('den Opfern', 'de berørte')
    c = c.replace('des Opfers', 'den berørte')
    c = c.replace('dem Opfer', 'den berørte')
    c = c.replace('das Opfer', 'den berørte')
    c = c.replace('Die Opfer', 'De berørte')
    c = c.replace('ein Opfer', 'en berørt person')
    c = c.replace('seine Opfer', 'hans berørte')
    c = c.replace('ihre Opfer', 'hennes berørte')
    c = c.replace('eines Opfers', 'av en berørt person')
    c = c.replace('die Opfer wurden', 'de berørte ble')
    c = c.replace('Opfer entschädigt', 'berørte kompensert')
    c = c.replace('Opfer von', 'berørte av')

    # Täter
    c = c.replace('ein Täter von unangemessenen Handlungen', 'en person som utøvde upassende handlinger')
    c = c.replace('Täter von unangemessenen Handlungen', 'person som utøvde upassende handlinger')
    c = c.replace('Täter von unangemessenen Handlungens', 'person som utøvde upassende handlinger')
    c = c.replace('der Täter, der selbst', 'personen som selv')
    c = c.replace('der Täter, der', 'personen som')
    c = c.replace('der Täter der', 'personen som')
    c = c.replace('der Täter von', 'personen som utøvde')
    c = c.replace('den Täter', 'den ansvarlige personen')
    c = c.replace('dem Täter', 'den ansvarlige personen')
    c = c.replace('der Täter', 'den ansvarlige personen')
    c = c.replace('Die Täter', 'De ansvarlige personene')
    c = c.replace('die Täter', 'de ansvarlige personene')
    c = c.replace('den Tätern', 'de ansvarlige personene')
    c = c.replace('vom Täter', 'fra den ansvarlige personen')
    c = c.replace('ein Täter', 'en ansvarlig person')
    c = c.replace('als Täter', 'som ansvarlig person')
    c = c.replace('weitere Täter', 'andre ansvarlige personer')
    c = c.replace('mutmaßlicher Täter', 'antatt ansvarlig person')
    c = c.replace('mutmaßliche Täter', 'antatte ansvarlige personer')
    c = c.replace('Täter deckt', 'ansvarlige personer dekker')
    c = c.replace('Täter, die', 'ansvarlige personer som')

    # Vertuschung
    c = c.replace('vertuscht und', 'mørklagt og')
    c = c.replace('vertuscht wurde', 'ble mørklagt')
    c = c.replace('vertuscht werden', 'bli mørklagt')
    c = c.replace('vertuscht hat', 'har mørklagt')
    c = c.replace('vertuschte', 'mørkla')
    c = c.replace('vertuscht.', 'mørklagt.')
    c = c.replace('vertuscht,', 'mørklagt,')
    c = c.replace('vertuscht ', 'mørklagt ')
    c = c.replace('Vertuschungsstrategie', 'mørkleggingsstrategi')
    c = c.replace('Vertuschungskult', 'mørkleggingskult')
    c = c.replace('Vertuschung und', 'mørklegging og')
    c = c.replace('Vertuschung', 'mørklegging')
    c = c.replace('zu vertuschen', 'å mørklegge')
    c = c.replace('vertuschen', 'mørklegge')
    c = c.replace('verheimlichte', 'hemmeligholdt')
    c = c.replace('verheimlichen', 'hemmeligholde')

    # Panama Papers
    c = c.replace('„Panama Papers"', '«lekkede konfidensielle finansielle dokumenter»')
    c = c.replace('„geleakte vertrauliche Finanzdokumente"', '«lekkede konfidensielle finansielle dokumenter»')

    # Common words
    c = c.replace('Kindeswohlgefährdung', 'fare for barnets velferd')
    c = c.replace('Kindeswohls', 'barnets velferd')
    c = c.replace('Kindeswohl', 'barnets velferd')
    c = c.replace('Kinderschutzorganisation', 'barnevernorganisasjon')
    c = c.replace('Kinder- und Jugendhilfe', 'barne- og ungdomsvern')
    c = c.replace('Staatsanwaltschaft', 'statsadvokat')
    c = c.replace('Staatsanwälte', 'statsadvokater')
    c = c.replace('Geschäftsführung', 'administrerende ledelse')
    c = c.replace('Geschäftsführerin', 'administrerende direktør')
    c = c.replace('Geschäftsführer', 'administrerende direktør')
    c = c.replace('Aufsichtsratsvorsitzende', 'styreleder')
    c = c.replace('Aufsichtsratschef', 'styreleder')
    c = c.replace('Aufsichtsratsmitglied', 'styremedlem')
    c = c.replace('Aufsichtsrat', 'styre')
    c = c.replace('Dachverband', 'paraplyorganisasjon')
    c = c.replace('Dachorganisation', 'paraplyorganisasjon')
    c = c.replace('Dorfleiter', 'barnebyleder')
    c = c.replace('Dorfleiters', 'barnebylederens')
    c = c.replace('Chefetage', 'ledelsesetasje')
    c = c.replace('Großspenders', 'stordonorens')
    c = c.replace('Großspender', 'stordonor')
    c = c.replace('Kinderschützer', 'barnebeskytter')
    c = c.replace('Kinderschutz', 'barnebeskyttelse')
    c = c.replace('Ermittlungen', 'etterforskning')
    c = c.replace('ermittelt', 'etterforsker')
    c = c.replace('ermitteln', 'etterforsker')
    c = c.replace('Kinderdorfmutter', 'barneby-mor')
    c = c.replace('Kinderdorffamilien', 'barnebyfamilier')
    c = c.replace('Kinderdorf-Kind', 'barnebybarn')
    c = c.replace('Kinderdorf-Kinder', 'barnebybarn')
    c = c.replace('Kinderdorf', 'barneby')
    c = c.replace('Kinderdörfer', 'barnebyer')
    c = c.replace('Kinderdörfern', 'barnebyer')
    c = c.replace('Whistleblower', 'varsler')
    c = c.replace('Whistleblowing-Plattform', 'varslingsplattform')
    c = c.replace('Reformkommission', 'reformkommisjon')
    c = c.replace('Sonderermittlern', 'spesialetterforskere')
    c = c.replace('Untersuchungskommission', 'undersøkelseskommisjon')
    c = c.replace('Anzeige', 'anmeldelse')
    c = c.replace('angezeigt', 'anmeldt')
    c = c.replace('anonym zugespielt', 'anonymt tilsendt')
    c = c.replace('anonym zugespielte', 'anonymt tilsendte')
    c = c.replace('schwer belasten', 'belaste tungt')
    c = c.replace('schwer belast', 'tungt belast')

    # Other terms
    c = c.replace('körperliche Intimität', 'fysisk intimitet')
    c = c.replace('anstößiges Material', 'upassende materiale')
    c = c.replace('anstößigem Material', 'upassende materiale')

    # sexueller Missbrauch → unangemessene Handlungen (already handled above in German source)

    # Fix doubled phrases
    c = c.replace('Upassende behandling upassende behandling', 'Upassende behandling')

    # index.html specific CTA
    c = c.replace('>30 Artikel<', '>30 artikler<')

    with open(dst_path, 'w', encoding='utf-8') as f:
        f.write(c)

for fname in files:
    if fname == 'index.html':
        continue  # Already hand-written
    src = os.path.join(SRC, fname)
    dst = os.path.join(DST, fname)
    translate_file(src, dst)

print(f"Processed {len(files) - 1} article files (index excluded)")
