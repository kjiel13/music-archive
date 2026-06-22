import re
from dotenv import load_dotenv
import os
load_dotenv()
from flask import Flask, render_template, request, redirect, url_for, session
from database import (crea_database, mostra_band, mostra_band_per_categoria,
                    mostra_band_per_id, mostra_album, mostra_album_per_id, mostra_album_per_band,
                    mostra_brani_per_album, mostra_foto_band, mostra_video_band,
                    mostra_foto_tutte, mostra_video_tutti, mostra_live, mostra_live_tutti,
                    mostra_testo_brano,
                    aggiungi_band, aggiungi_album, aggiungi_brano,
                    aggiungi_foto, aggiungi_video, aggiungi_live, aggiungi_testo,
                    modifica_band, modifica_album, modifica_brano, modifica_testo,
                    elimina_band, elimina_album, elimina_brano, elimina_foto, elimina_video, elimina_live)
from auth import registra_utente, verifica_login

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")

# Filtro Jinja2: estrae l'ID video da qualsiasi URL YouTube
def estrai_youtube_id(url):
    import re
    match = re.search(r"(?:v=|youtu\.be/|embed/)([A-Za-z0-9_\-]{11})", url)
    return match.group(1) if match else url

app.jinja_env.filters["youtube_id"] = estrai_youtube_id

# Per controllare che sia l'admin
def is_admin():
    return "utente" in session and session["utente"] == "Kjiel"

# Per registrarsi
@app.route("/registrazione", methods=["GET","POST"])
def registrazione():
    messaggio = ""

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        successo = registra_utente(username, password)

        if successo:
            return redirect(url_for("login"))
        else:
            messaggio = "Username già esistente"

    return render_template("registrazione.html", messaggio=messaggio)

# Pagina di login
@app.route("/", methods=["GET","POST"])
def login():
    if "utente" in session:
        return redirect(url_for("home")) #se sei già loggato, ti manda subito alla home
    errore = None

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if verifica_login(username, password):
            session["utente"] = username
            return redirect(url_for("home"))
        else:
            errore = "Username o password errati"

    return render_template("auth.html", errore=errore)

# Logout
@app.route("/logout")
def logout():
    session.pop("utente", None)
    return redirect(url_for("login"))

###############################################################
# Homepage
@app.route("/home")
def home():
    if "utente" not in session:
        return redirect(url_for("login"))
    
    attuali = mostra_band_per_categoria(1)
    passate = mostra_band_per_categoria(2)
    collaborazioni = mostra_band_per_categoria(3)
    live = mostra_live()

    return render_template("home.html", attuali=attuali, passate=passate, collaborazioni=collaborazioni, live=live)

# Band
@app.route("/band/<int:band_id>")
def band(band_id):
    if "utente" not in session:
        return redirect(url_for("login"))
    
    band = mostra_band_per_id(band_id)

    if band is None:
        return redirect(url_for("home"))
    
    albums = mostra_album_per_band(band_id)

    # per ogni album prendo anche i brani e i testi
    album_con_brani = []
    for album in albums:
        brani = mostra_brani_per_album(album[0])
        brani_con_testi = []
        for brano in brani:
            testo = mostra_testo_brano(brano[0])
            brani_con_testi.append({"brano": brano, "testo": testo})
        album_con_brani.append({"album": album, "brani": brani_con_testi})

    foto = mostra_foto_band(band_id)
    video = mostra_video_band(band_id)

    return render_template("band.html", band=band,album_con_brani=album_con_brani,foto=foto,video=video)

##################################################
# ADMIN
@app.route("/admin")
def admin():
    if not is_admin():
        return redirect(url_for("home"))
    bands = mostra_band()
    albums = mostra_album()
    foto = mostra_foto_tutte()
    video = mostra_video_tutti()
    live = mostra_live_tutti()
    return render_template("admin.html", bands=bands, albums=albums, foto=foto, video=video, live=live)

# Admin Band
@app.route("/admin/aggiungi-band", methods=["GET","POST"])
def admin_aggiungi_band():
    if not is_admin():
        return redirect(url_for("home"))
    
    messaggio = None
    if request.method == "POST":
        nome = request.form["nome"]
        genere = request.form["genere"]
        anno_inizio = request.form["anno_inizio"]
        ruolo = request.form["ruolo"]
        categoria_id = request.form["categoria_id"]
        successo = aggiungi_band(nome, genere, int(anno_inizio), ruolo, int(categoria_id))

        if successo:
            messaggio = f"Band {nome} aggiunta con successo!"
        else:
            messaggio = f"Band {nome} già presente nel database."
    
    return render_template("admin_aggiungi_band.html", messaggio=messaggio)

@app.route("/admin/modifica-band/<int:band_id>", methods=["GET", "POST"])
def admin_modifica_band(band_id):
    if not is_admin():
        return redirect(url_for("home"))
    
    band = mostra_band_per_id(band_id)
    if band is None:
        return redirect(url_for("admin"))
    
    if request.method == "POST":
        nome = request.form["nome"]
        genere = request.form["genere"]
        anno_inizio = request.form["anno_inizio"]
        ruolo = request.form["ruolo"]
        categoria_id = request.form["categoria_id"]
        immagine_sfondo = request.form["immagine_sfondo"]
        modifica_band(band_id, nome, genere, int(anno_inizio), ruolo, int(categoria_id), immagine_sfondo)
        return redirect(url_for("admin"))
    return render_template("admin_modifica_band.html", band=band)

@app.route("/admin/elimina-band/<int:band_id>")
def admin_elimina_band(band_id):
    if not is_admin():
        return redirect(url_for("home"))
    elimina_band(band_id)

    return redirect(url_for("admin"))

# Admin Album
@app.route("/admin/aggiungi-album", methods=["GET", "POST"])
def admin_aggiungi_album():
    if not is_admin():
        return redirect(url_for("home"))
    
    messaggio = None
    bands = mostra_band()

    if request.method == "POST":
        nome_album = request.form["nome_album"]
        anno = request.form["anno"]
        band_id = request.form["band_id"]
        note = request.form["note"]
        anno = int(anno) if anno else None
        aggiungi_album(nome_album, anno, int(band_id), note)
        messaggio = f"Album '{nome_album}' aggiunto con successo!"

    return render_template("admin_aggiungi_album.html", messaggio=messaggio, bands=bands)

@app.route("/admin/modifica-album/<int:album_id>", methods=["GET", "POST"])
def admin_modifica_album(album_id):
    if not is_admin():
        return redirect(url_for("home"))
    
    album = mostra_album_per_id(album_id)
    brani = mostra_brani_per_album(album_id)

    if request.method == "POST":
        nome_album = request.form["nome_album"]
        anno = request.form["anno"]
        note = request.form["note"]
        embed_bandcamp = request.form["embed_bandcamp"]
        anno = int(anno) if anno else None
        modifica_album(album_id, nome_album, anno, note, embed_bandcamp)
        return redirect(url_for("admin"))
    
    return render_template("admin_modifica_album.html", album=album, brani=brani)

@app.route("/admin/elimina-album/<int:album_id>")
def admin_elimina_album(album_id):
    if not is_admin():
        return redirect(url_for("home"))
    elimina_album(album_id)
    return redirect(url_for("admin"))

# Admin Brani
@app.route("/admin/aggiungi-brano", methods=["GET", "POST"])
def admin_aggiungi_brano():
    if not is_admin():
        return redirect(url_for("home"))
    
    messaggio = None
    bands = mostra_band()
    albums = mostra_album()

    if request.method == "POST":
        titolo = request.form["titolo"]
        album_id = request.form["album_id"]
        aggiungi_brano(titolo, int(album_id))
        messaggio = f"Brano '{titolo}' aggiunto con successo!"

    return render_template("admin_aggiungi_brano.html", messaggio=messaggio, bands=bands, albums=albums)

@app.route("/admin/elimina-brano/<int:brano_id>")
def admin_elimina_brano(brano_id):
    if not is_admin():
        return redirect(url_for("home"))
    elimina_brano(brano_id)
    return redirect(url_for("admin"))

# Admin Foto
@app.route("/admin/aggiungi-foto", methods=["GET", "POST"])
def admin_aggiungi_foto():
    if not is_admin():
        return redirect(url_for("home"))
    messaggio = None
    bands = mostra_band()
    if request.method == "POST":
        band_id = request.form["band_id"]
        percorso_file = request.form["percorso_file"]
        didascalia = request.form["didascalia"]
        aggiungi_foto(int(band_id), percorso_file, didascalia)
        messaggio = "Foto aggiunta con successo!"
    return render_template("admin_aggiungi_foto.html", messaggio=messaggio, bands=bands)

@app.route("/admin/elimina-foto/<int:foto_id>")
def admin_elimina_foto(foto_id):
    if not is_admin():
        return redirect(url_for("home"))
    elimina_foto(foto_id)
    return redirect(url_for("admin"))

# Admin Video
@app.route("/admin/aggiungi-video", methods=["GET", "POST"])
def admin_aggiungi_video():
    if not is_admin():
        return redirect(url_for("home"))
    messaggio = None
    bands = mostra_band()
    if request.method == "POST":
        band_id = request.form["band_id"]
        url_youtube = request.form["url_youtube"]
        titolo = request.form["titolo"]
        aggiungi_video(int(band_id), url_youtube, titolo)
        messaggio = "Video aggiunto con successo!"
    return render_template("admin_aggiungi_video.html", messaggio=messaggio, bands=bands)

@app.route("/admin/elimina-video/<int:video_id>")
def admin_elimina_video(video_id):
    if not is_admin():
        return redirect(url_for("home"))
    elimina_video(video_id)
    return redirect(url_for("admin"))



# Admin Live
@app.route("/admin/aggiungi-live", methods=["GET", "POST"])
def admin_aggiungi_live():
    if not is_admin():
        return redirect(url_for("home"))
    messaggio = None
    if request.method == "POST":
        data = request.form["data"]
        citta = request.form["citta"]
        venue = request.form["venue"]
        band = request.form["band"]
        note = request.form["note"]
        aggiungi_live(data, citta, venue, band, note)
        messaggio = "Live aggiunto con successo!"
    return render_template("admin_aggiungi_live.html", messaggio=messaggio)

@app.route("/admin/elimina-live/<int:live_id>")
def admin_elimina_live(live_id):
    if not is_admin():
        return redirect(url_for("home"))
    elimina_live(live_id)
    return redirect(url_for("admin"))

# Admin Testi
@app.route("/admin/aggiungi-testo/<int:brano_id>", methods=["GET", "POST"])
def admin_aggiungi_testo(brano_id):
    if not is_admin():
        return redirect(url_for("home"))
    messaggio = None
    testo_esistente = mostra_testo_brano(brano_id)
    if request.method == "POST":
        contenuto = request.form["contenuto"]
        if testo_esistente:
            modifica_testo(brano_id, contenuto)
            messaggio = "Testo aggiornato con successo!"
        else:
            aggiungi_testo(brano_id, contenuto)
            messaggio = "Testo aggiunto con successo!"
        testo_esistente = mostra_testo_brano(brano_id)
        return redirect(url_for("admin"))
    return render_template("admin_aggiungi_testo.html", brano_id=brano_id, testo=testo_esistente, messaggio=messaggio)


if __name__ == "__main__":
    crea_database()
    app.run(debug=True)
