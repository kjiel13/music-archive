import sqlite3
import os

def connessione():
    """ Creo la connessione al database """
    cartella = os.path.dirname(os.path.abspath(__file__))
    percorso_db = os.path.join(cartella, "music.db")
    conn = sqlite3.connect(percorso_db)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def crea_database():
    """ Creo database e tabelle """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS categorie (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL
    )
    """)

    cursor.execute("""
    INSERT OR IGNORE INTO categorie (id, nome) VALUES
        (1, 'Band attuali'),
        (2, 'Band passate'),
        (3, 'Collaborazioni')
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bands (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        genere TEXT,
        anno_inizio INTEGER,
        ruolo TEXT,
        categoria_id INTEGER,
        immagine_sfondo TEXT,
        FOREIGN KEY (categoria_id) REFERENCES categorie(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS albums (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome_album TEXT NOT NULL,
        anno INTEGER,
        band_id INTEGER,
        note TEXT,
        embed_bandcamp TEXT,
        FOREIGN KEY (band_id) REFERENCES bands(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS brani (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        album_id INTEGER NOT NULL,
        titolo TEXT NOT NULL,
        file_audio TEXT,
        FOREIGN KEY (album_id) REFERENCES albums(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS testi (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        brano_id INTEGER NOT NULL,
        contenuto TEXT,
        FOREIGN KEY (brano_id) REFERENCES brani(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS foto(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        band_id INTEGER NOT NULL,
        percorso_file TEXT NOT NULL,
        didascalia TEXT,
        FOREIGN KEY (band_id) REFERENCES bands(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS video (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        band_id INTEGER NOT NULL,
        url_youtube TEXT NOT NULL,
        titolo TEXT,
        FOREIGN KEY (band_id) REFERENCES bands(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS utenti (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS live (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        data TEXT NOT NULL,
        citta TEXT NOT NULL,
        venue TEXT,
        band TEXT,
        note TEXT
    )
    """)

    conn.commit()
    conn.close()

    print("Database creato con successo.")

# SCRITTURA
def aggiungi_band(nome, genere, anno_inizio, ruolo, categoria_id=1):
    """ Inserisco band nel database """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM bands WHERE nome = ?", (nome,))
    esiste = cursor.fetchone()
    
    if esiste:
        conn.close()
        return False # band già esistente
    
    cursor.execute("""
        INSERT INTO bands (nome, genere, anno_inizio, ruolo, categoria_id)
        VALUES (?, ?, ?, ?, ?)
    """, (nome, genere, anno_inizio, ruolo, categoria_id))

    conn.commit()
    conn.close()
    return True # band inserita

def aggiungi_album(nome_album, anno, band_id, note=None, embed_bandcamp=None):
    """ Inserisco un album collegato ad una band """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO albums (nome_album, anno, band_id, note, embed_bandcamp)
        VALUES (?, ?, ?, ?, ?)
    """, (nome_album, anno, band_id, note, embed_bandcamp))

    conn.commit()
    conn.close()

    print("Album aggiunto!")

def aggiungi_brano(titolo, album_id, file_audio=None):
    """ Inserisco un brano collegato ad un album """
    conn = connessione()
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO brani (titolo, album_id, file_audio)
        VALUES (?, ?, ?)
    """, (titolo, album_id, file_audio))

    conn.commit()
    conn.close()

def aggiungi_testo(brano_id, contenuto):
    """ Inserisco il testo di un brano """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO testi (brano_id, contenuto)
        VALUES (?, ?)
    """, (brano_id, contenuto))

    conn.commit()
    conn.close()

def aggiungi_foto(band_id, percorso_file, didascalia=None):
    """ Inserisco una foto collegata ad una band """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO foto (band_id, percorso_file, didascalia)
        VALUES (?, ?, ?)
    """, (band_id, percorso_file, didascalia))

    conn.commit()
    conn.close()

def aggiungi_video(band_id, url_youtube, titolo=None):
    """ Inserisco un video collegato a una band """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO video (band_id, url_youtube, titolo)
        VALUES (?, ?, ?)
    """, (band_id, url_youtube, titolo))

    conn.commit()
    conn.close()

# LETTURA
def mostra_band():
    """ Restituisce le band presenti nel database """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM bands")
    bands = cursor.fetchall()

    conn.close()
    return bands

def mostra_band_per_categoria(categoria_id):
    """ Restituisce le band di una categoria specifica """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM bands WHERE categoria_id = ?""", (categoria_id,))
    
    bands = cursor.fetchall()
    conn.close()
    return bands

def mostra_band_per_id(band_id):
    """ Restituisce i dati di una singola band """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM bands WHERE id = ?", (band_id,))
    band = cursor.fetchone()

    conn.close()
    return band

def mostra_album():
    """ Restituisce tutti gli album """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM albums")
    albums = cursor.fetchall()
    conn.close()
    return albums

def mostra_album_per_id(album_id):
    """ Restituisce i dati di un singolo album """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM albums WHERE id = ?", (album_id,))
    album = cursor.fetchone()
    conn.close()
    return album

def mostra_album_per_band(band_id):
    """ Mostra gli album di una band specifica """

    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM albums WHERE band_id = ?
    """, (band_id,))

    albums = cursor.fetchall()

    conn.close()

    return albums

def mostra_brani_per_album(album_id):
    """ Restituisce i brani di un album specifico """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM brani WHERE album_id = ?", (album_id,))
    brani = cursor.fetchall()

    conn.close()
    return brani

def mostra_testo_brano(brano_id):
    """ Restituisce il testo di un brano """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM testi WHERE brano_id = ?", (brano_id,))
    testo = cursor.fetchone()

    conn.close()
    return testo

def mostra_foto_band(band_id):
    """ Restituisce le foto di una band """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM foto WHERE band_id = ?", (band_id,))
    foto = cursor.fetchall()
    conn.close()
    return foto

def mostra_video_band(band_id):
    """ Restituisce i video di una band """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM video WHERE band_id = ?", (band_id,))
    video = cursor.fetchall()
    conn.close()
    return video

def mostra_foto_tutte():
    """ Restituisce tutte le foto con il nome della band """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT foto.id, bands.nome, foto.percorso_file, foto.didascalia
        FROM foto JOIN bands ON foto.band_id = bands.id
        ORDER BY bands.nome
    """)
    foto = cursor.fetchall()
    conn.close()
    return foto

def mostra_video_tutti():
    """ Restituisce tutti i video con il nome della band """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT video.id, bands.nome, video.url_youtube, video.titolo
        FROM video JOIN bands ON video.band_id = bands.id
        ORDER BY bands.nome
    """)
    video = cursor.fetchall()
    conn.close()
    return video

# MODIFICA
def modifica_band(band_id, nome, genere, anno_inizio, ruolo, categoria_id, immagine_sfondo=None):
    """ Modifico i dati di una band """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE bands SET nome=?, genere=?, anno_inizio=?, ruolo=?, categoria_id=?, immagine_sfondo=?
        WHERE id = ?
    """, (nome, genere, anno_inizio, ruolo, categoria_id, immagine_sfondo, band_id))
    
    conn.commit()
    conn.close()

def modifica_album(album_id, nome_album, anno, note, embed_bandcamp=None):
    """ Modifico i dati di un album """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE albums SET nome_album=?, anno=?, note=?, embed_bandcamp=?
        WHERE id = ?
    """, (nome_album, anno, note, embed_bandcamp, album_id))

    conn.commit()
    conn.close()

def modifica_brano(brano_id, titolo):
    """ Modifico i dati di un brano """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE brani SET titolo=?
        WHERE id = ?
    """, (titolo, brano_id))

    conn.commit()
    conn.close()

def modifica_testo(brano_id, contenuto):
    """ Modifico il testo di un brano """
    conn = connessione()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE testi SET contenuto=?
        WHERE brano_id = ?
    """, (contenuto, brano_id))

    conn.commit()
    conn.close()

# ELIMINAZIONE
def elimina_band(band_id):
    """ Elimino una band dal database """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM bands WHERE id = ?", (band_id,))
    conn.commit()
    conn.close()

def elimina_album(album_id):
    """ Elimino un album dal database """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM albums WHERE id = ?", (album_id,))
    conn.commit()
    conn.close()

def elimina_brano(brano_id):
    """ Elimino un brano dal database """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM brani WHERE id = ?", (brano_id,))
    conn.commit()
    conn.close()

def elimina_foto(foto_id):
    """ Elimino una foto dal database """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM foto WHERE id = ?", (foto_id,))
    conn.commit()
    conn.close()

def elimina_video(video_id):
    """ Elimino un video dal database """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM video WHERE id = ?", (video_id,))
    conn.commit()
    conn.close()

def aggiungi_live(data, citta, venue=None, band=None, note=None):
    """ Inserisco un live """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO live (data, citta, venue, band, note)
        VALUES (?, ?, ?, ?, ?)
    """, (data, citta, venue, band, note))
    conn.commit()
    conn.close()

def mostra_live():
    """ Restituisce i live futuri ordinati per data """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM live WHERE data >= date('now') ORDER BY data ASC")
    live = cursor.fetchall()
    conn.close()
    return live

def mostra_live_tutti():
    """ Restituisce tutti i live (usato nell'admin) """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM live ORDER BY data ASC")
    live = cursor.fetchall()
    conn.close()
    return live

def elimina_live(live_id):
    """ Elimino un live """
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM live WHERE id = ?", (live_id,))
    conn.commit()
    conn.close()

def svuota_tutto():
    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM testi")
    cursor.execute("DELETE FROM brani")
    cursor.execute("DELETE FROM albums")
    conn.commit()
    conn.close()


if __name__ == "__main__":
    crea_database()

    # -------------------------
    # BAND (categoria_id=1 = Band attuali)
    # -------------------------
    aggiungi_band("Angor Animi",  "Depressive Black Metal", 2014, "Vocals, Guitars",       1)
    aggiungi_band("Eyelessight",  "Depressive/Post-Black Metal", 2011, "Vocals, Guitars",   1)
    aggiungi_band("Lifeless",     "Depressive Black Metal", 2014, "Guitars, Vocals",        1)
    aggiungi_band("Notturno",     "Atmospheric Black Metal", 2022, "Vocals",                1)
    aggiungi_band("Sacrimoon",    "Depressive Black Metal", 2014, "Guitars, Vocals",        1)

    # -------------------------
    # ALBUM
    # -------------------------

    # Angor Animi (band_id=1)
    aggiungi_album("Cyclothymia",   2017, 1, "Full-length | Talheim Records | CD | 500 copies")
    aggiungi_album("Love(lorn)",    2020, 1, "Single | Independent | Digital")

    # Eyelessight (band_id=2)
    aggiungi_album("i-i",                              2012, 2, "Demo | Independent | Digital")
    aggiungi_album("Mantra per sopravvivere inutilmente", 2014, 2, "Full-length | Independent | Digital")
    aggiungi_album("IV - 22 Nov 2014 Live at Orange",  2016, 2, "Live album | Isolated Cult Records | Cassette | 50 copies")
    aggiungi_album("As the Sun in Your Eyes",          2018, 2, "Collaboration con Imber Luminis | Independent | Digital")
    aggiungi_album("Athazagorafobia",                  2018, 2, "Full-length | Talheim Records | CD | 500 copies")
    aggiungi_album("Jingle Knells",                    2019, 2, "Single | Independent | Digital")
    aggiungi_album("De(il)lusion",                     2021, 2, "Single | Independent | Digital")

    # Lifeless (band_id=3)
    aggiungi_album("Inner Shouts from a Sad Soul", 2015, 3, "Full-length | Vacula Productions | CD | 500 copies")
    aggiungi_album("Anhedonia",                    2020, 3, "Full-length | Talheim Records | Digital")

    # Notturno (band_id=4)
    aggiungi_album("Obsessions", 2022, 4, "Full-length | Hypnotic Dirge Records | CD | 300 copies")
    aggiungi_album("Inside",     2023, 4, "Full-length | Hypnotic Dirge Records | CD | 500 copies")
    aggiungi_album("Our",        2024, 4, "Full-length | Hypnotic Dirge Records | CD | 500 copies")

    # Sacrimoon (band_id=5)
    aggiungi_album("Reflections of My Suicide Melancholy", 2015, 5, "Full-length | Vacula Productions | Digital")
    aggiungi_album("Suicide Delusions",                    2019, 5, "Split con Cyhiraeth e Warground | Depressive Illusions Records | Digital")
    aggiungi_album("Lost in an Endless Delighted Illusion",2019, 5, "Full-length | War Against Yourself Records | CD | 250 copies")
    aggiungi_album("Disconsolateness",                     2021, 5, "Single | Independent | Digital")

    # -------------------------
    # BRANI
    # -------------------------

    # Angor Animi - Cyclothymia (album_id=1)
    aggiungi_brano("Prelude to an End",              1)
    aggiungi_brano("Everlasting Lethargy",           1)
    aggiungi_brano("After Years of Broken Dreams...",1)
    aggiungi_brano("Melanchomania",                  1)
    aggiungi_brano("Cleithrophobia",                 1)
    aggiungi_brano("Longing My Life Away",           1)
    aggiungi_brano("Cyclothymia",                    1)
    aggiungi_brano("Self-Deception",                 1)
    aggiungi_brano("No Way Out(ro)",                 1)

    # Angor Animi - Love(lorn) (album_id=2)
    aggiungi_brano("Love(lorn)", 2)

    # Eyelessight - i-i (album_id=3)
    aggiungi_brano("Vuota solitudine", 3)
    aggiungi_brano("Dolorestatico",    3)
    aggiungi_brano("7.12",             3)
    aggiungi_brano("Odd",              3)

    # Eyelessight - Mantra per sopravvivere inutilmente (album_id=4)
    aggiungi_brano("L'assoluto",    4)
    aggiungi_brano("Mantra",        4)
    aggiungi_brano("Consumami",     4)
    aggiungi_brano("Dolorestatico", 4)
    aggiungi_brano("Speranze",      4)
    aggiungi_brano("Anelo",         4)
    aggiungi_brano("L'etere",       4)

    # Eyelessight - IV Live at Orange (album_id=5)
    aggiungi_brano("Vuota solitudine",               5)
    aggiungi_brano("Speranze",                       5)
    aggiungi_brano("Anelo",                          5)
    aggiungi_brano("Veni Vidi Vici (Sturmkaiser cover)", 5)
    aggiungi_brano("Odd",                            5)

    # Eyelessight - As the Sun in Your Eyes (album_id=6)
    aggiungi_brano("As the Sun in Your Eyes", 6)

    # Eyelessight - Athazagorafobia (album_id=7)
    aggiungi_brano("Nostomania",          7)
    aggiungi_brano("Surrealtà",           7)
    aggiungi_brano("Smarrendo illusioni", 7)
    aggiungi_brano("Monofobia",           7)
    aggiungi_brano("Ossessiva nostalgia", 7)
    aggiungi_brano("Anedonia",            7)

    # Eyelessight - Jingle Knells (album_id=8)
    aggiungi_brano("Jingle Knells", 8)

    # Eyelessight - De(il)lusion (album_id=9)
    aggiungi_brano("De(il)lusion", 9)

    # Lifeless - Inner Shouts from a Sad Soul (album_id=10)
    aggiungi_brano("Silent Tears",                          10)
    aggiungi_brano("Forgotten Voices on the Dreary Winter", 10)
    aggiungi_brano("Reveille of Death",                     10)
    aggiungi_brano("Failure",                               10)
    aggiungi_brano("Misery",                                10)
    aggiungi_brano("Spectral Soul",                         10)
    aggiungi_brano("Painful Life",                          10)

    # Lifeless - Anhedonia (album_id=11)
    aggiungi_brano("Emp-Ti-Ness",              11)
    aggiungi_brano("Ashes of Hopes and Dreams",11)
    aggiungi_brano("Trapped in the Void",      11)
    aggiungi_brano("Giving Up Everything",     11)
    aggiungi_brano("Anhedonia",                11)
    aggiungi_brano("Half-Hearted",             11)
    aggiungi_brano("Time to Go Away from You", 11)
    aggiungi_brano("Something Inside Me Dies", 11)

    # Notturno - Obsessions (album_id=12)
    aggiungi_brano("Fear",    12)
    aggiungi_brano("Darkness",12)
    aggiungi_brano("Falling", 12)

    # Notturno - Inside (album_id=13)
    aggiungi_brano("Peace",        13)
    aggiungi_brano("Autumn Leaves",13)
    aggiungi_brano("Obsessions",   13)
    aggiungi_brano("Once Again",   13)
    aggiungi_brano("No Passion",   13)

    # Notturno - Our (album_id=14)
    aggiungi_brano("Adagio",   14)
    aggiungi_brano("Inside",   14)
    aggiungi_brano("Anymore",  14)
    aggiungi_brano("Paranoia", 14)
    aggiungi_brano("Doors",    14)

    # Sacrimoon - Reflections of My Suicide Melancholy (album_id=15)
    aggiungi_brano("A Moment of My Depression",              15)
    aggiungi_brano("The Shadow of a Forgotten Feeling",      15)
    aggiungi_brano("Hopeless",                               15)
    aggiungi_brano("Scars of Broken Memories",               15)
    aggiungi_brano("Eterna illusione",                       15)
    aggiungi_brano("Disappearing in the Memories of Melancholy", 15)
    aggiungi_brano("End",                                    15)

    # Sacrimoon - Suicide Delusions (album_id=16)
    aggiungi_brano("Warground - By the Hand of God",         16)
    aggiungi_brano("Warground - Broken",                     16)
    aggiungi_brano("Warground - Blood Tide",                 16)
    aggiungi_brano("Warground - Your Holiness Has Failed",   16)
    aggiungi_brano("Cyhiraeth - Ancient Cry of Lost Wisdom", 16)
    aggiungi_brano("Cyhiraeth - Skadi Bonn",                 16)
    aggiungi_brano("Cyhiraeth - Ankou the Collector (End Me)",16)
    aggiungi_brano("Cyhiraeth - Invoking Your Inner Sorrow", 16)
    aggiungi_brano("Sacrimoon - Solitude and Coldness",      16)
    aggiungi_brano("Sacrimoon - Autumn Depression",          16)
    aggiungi_brano("Sacrimoon - Life, Depression & Death",   16)
    aggiungi_brano("Sacrimoon - Eternal Pain",               16)

    # Sacrimoon - Lost in an Endless Delighted Illusion (album_id=17)
    aggiungi_brano("Intro",                              17)
    aggiungi_brano("Useless Life Rejected",              17)
    aggiungi_brano("Poison Tears",                       17)
    aggiungi_brano("Desperate Echoes of Twilight",       17)
    aggiungi_brano("Nobody Hears to My Drowned Silence", 17)
    aggiungi_brano("Rotten Illusions",                   17)
    aggiungi_brano("No Words for the Tomorrow",          17)
    aggiungi_brano("Last Breath",                        17)

    # Sacrimoon - Disconsolateness (album_id=18)
    aggiungi_brano("Disconsolateness", 18)

    # -------------------------
    # BAND PASSATE (categoria_id=2)
    # -------------------------
    aggiungi_band("Black Faith",  "Black Metal",            2008, "Guitars (rhythm)",  2)
    aggiungi_band("Black Whispers","Depressive Black Metal", 2014, "Guitars, Vocals (backing)", 2)
    aggiungi_band("Freitodt",     "Depressive Black Metal", 2014, "Guitars",            2)
    aggiungi_band("Hibernus",     "Black Metal",            2008, "Guitars",            2)
    aggiungi_band("Solo",         "Depressive Black Metal", 2009, "Guitars",            2)

    # -------------------------
    # ALBUM - Band passate
    # -------------------------

    # Black Faith (band_id=6)
    aggiungi_album("Diabolus det Juramentum", 2014, 6, "Split con Silberbach | Knochensack Versand | 10\" vinyl | 300 copies")

    # Black Whispers (band_id=7)
    aggiungi_album("Shades of Bleakness",    2015, 7, "Full-length | Independent | Digital")
    aggiungi_album("Essence of Nothingness", 2016, 7, "EP | Prison Tatt Records | 7\" vinyl | 100 copies")

    # Freitodt (band_id=8)
    aggiungi_album("Sterbenswille", 2017, 8, "EP | Narbentage Produktionen | Cassette | 99 copies")

    # Hibernus (band_id=9)
    aggiungi_album("Rehearse MMVIII",        2008, 9, "Demo | Independent | 10 copies")
    aggiungi_album("Nostra Terribilis Hiems", 2009, 9, "Demo | Independent | CD")

    # Solo: nessun album

    # -------------------------
    # BRANI - Band passate
    # -------------------------

    # Black Faith - Diabolus det Juramentum (album_id=19)
    aggiungi_brano("Black Faith - Padre Mithra (Faces of Baphometh)", 19)
    aggiungi_brano("Silberbach - I Shall Reign by the Forces of Lust", 19)

    # Black Whispers - Shades of Bleakness (album_id=20)
    aggiungi_brano("Intro (Useless Existence)",  20)
    aggiungi_brano("Gloom",                      20)
    aggiungi_brano("Never-ending Unsteadiness",  20)
    aggiungi_brano("Stuck in the Past Ruins",    20)
    aggiungi_brano("Dying (Life Neglected cover)",20)

    # Black Whispers - Essence of Nothingness (album_id=21)
    aggiungi_brano("Negative Essence",            21)
    aggiungi_brano("The Castle of Selfdestruction",21)

    # Freitodt - Sterbenswille (album_id=22)
    aggiungi_brano("Einklang Sterben", 22)
    aggiungi_brano("Sterbenswille",    22)
    aggiungi_brano("Lebenswille",      22)
    aggiungi_brano("Ausklang Leben",   22)

    # Hibernus - Rehearse MMVIII (album_id=23)
    aggiungi_brano("Signore della Guerra",   23)
    aggiungi_brano("Odio Nero",              23)
    aggiungi_brano("Der Lange Winter",       23)
    aggiungi_brano("Massacro",               23)
    aggiungi_brano("Con il Gelo nel Cuore",  23)
    aggiungi_brano("Legioni in Marcia",      23)
    aggiungi_brano("L'Incantevole Luna",     23)

    # Hibernus - Nostra Terribilis Hiems (album_id=24)
    aggiungi_brano("Suspirium Mortis",           24)
    aggiungi_brano("Hiems Gelida",               24)
    aggiungi_brano("Glorificato dalle Tenebre",  24)
    aggiungi_brano("L'Incantevole Luna",         24)
    aggiungi_brano("Il Funerale del Vespro",     24)

    # -------------------------
    # COLLABORAZIONI (categoria_id=3)
    # -------------------------
    aggiungi_band("Black Faith (collab)", "Black Metal",            2017, "Guitars (clean)",       3)
    aggiungi_band("Deadspace",            "Depressive Black Metal", 2018, "Vocals",                3)
    aggiungi_band("L.A.C.K.",             "Depressive Black Metal", 2015, "Vocals, Lyrics",        3)
    aggiungi_band("Selvans",              "Pagan/Folk Black Metal", 2015, "Vocals (additional)",   3)
    aggiungi_band("Yhdarl",               "Depressive Black Metal", 2019, "Vocals (additional)",   3)

    # -------------------------
    # ALBUM - Collaborazioni
    # -------------------------

    # Black Faith collab (band_id=11)
    aggiungi_album("Nightscapes", 2017, 11, "Full-length | Throats Productions | Digital")

    # Deadspace (band_id=12)
    aggiungi_album("Mouth of Scorpions", 2018, 12, "EP | Independent | Digital")

    # L.A.C.K. (band_id=13)
    aggiungi_album("Where Everything's Gone",                2015, 13, "Demo | Independent | Digital")
    aggiungi_album("The Fragile (Soundtrack for the Tormented)", 2016, 13, "Full-length | Throats Productions | CD | 500 copies")

    # Selvans (band_id=14)
    aggiungi_album("Lupercalia", 2015, 14, "Full-length | Avantgarde Music | CD | 500 copies")

    # Yhdarl (band_id=15)
    aggiungi_album("Morbus", 2019, 15, "Full-length | Independent | Digital")

    # -------------------------
    # BRANI - Collaborazioni
    # -------------------------

    # Black Faith collab - Nightscapes (album_id=25)
    aggiungi_brano("Obsecratio",                    25)
    aggiungi_brano("Culmination of Injustice",       25)
    aggiungi_brano("Intermezzo",                     25)
    aggiungi_brano("Never Eternal",                  25)
    aggiungi_brano("In Total Disgust",               25)
    aggiungi_brano("Throwback!",                     25)
    aggiungi_brano("The Shadow Line",                25)
    aggiungi_brano("These Corridors Spurt Blood",    25)
    aggiungi_brano("Nightscapes",                    25)
    aggiungi_brano("Consacrabor",                    25)
    aggiungi_brano("Outro",                          25)

    # Deadspace - Mouth of Scorpions (album_id=26)
    aggiungi_brano("Heart of Stone",    26)
    aggiungi_brano("Mouth of Scorpions",26)
    aggiungi_brano("World of Pain",     26)

    # L.A.C.K. - Where Everything's Gone (album_id=27)
    aggiungi_brano("In Hermetic Solitude",            27)
    aggiungi_brano("Wanderings into Infinity",        27)
    aggiungi_brano("Host (Nocturnal Depression cover)",27)

    # L.A.C.K. - The Fragile (album_id=28)
    aggiungi_brano("While the Silence of the Night...",       28)
    aggiungi_brano("Nothingness",                             28)
    aggiungi_brano("Distress Supernova",                      28)
    aggiungi_brano("Your Reflection",                         28)
    aggiungi_brano("Stains",                                  28)
    aggiungi_brano("The Fragile",                             28)
    aggiungi_brano("...It's the Soundtrack of a Torment",     28)

    # Selvans - Lupercalia (album_id=29)
    aggiungi_brano("Matavitatau",  29)
    aggiungi_brano("Versipellis",  29)
    aggiungi_brano("O Clitumne!", 29)
    aggiungi_brano("Hirpi Sorani", 29)
    aggiungi_brano("Scurtchìn",    29)
    aggiungi_brano("N.A.F.H.",     29)

    # Yhdarl - Morbus (album_id=30)
    aggiungi_brano("The Flesh Refuses the Light",  30)
    aggiungi_brano("Sky Amongst Infested Stars",   30)
    aggiungi_brano("Dismembered Sun",              30)
    aggiungi_brano("The Unfair Betrayal",          30)
    aggiungi_brano("Insomnia (Faithless cover)",   30)
    aggiungi_brano("Morbus",                       30)

    print("Database popolato con successo!")