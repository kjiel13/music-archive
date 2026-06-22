# Kjiel's Music Archive

Web app personale per raccogliere e organizzare tutti i miei progetti musicali in un unico posto, senza dover cercare discografia, foto e video su piattaforme diverse.

---

## Tecnologie utilizzate

- **Python / Flask** — backend e gestione delle route
- **SQLite3** — database locale
- **Jinja2** — template engine per le pagine HTML dinamiche
- **Werkzeug** — hashing sicuro delle password
- **HTML / CSS** — frontend

---

## Funzionalità

- Registrazione e login con password cifrata (hashing)
- Homepage con prossimi live e tre sezioni: band attuali, band passate, collaborazioni
- Pagina dedicata per ogni band con: info, discografia, embed Bandcamp, foto live, video YouTube
- Immagine di sfondo personalizzata per ogni band
- Area admin accessibile solo all'utente "Kjiel" per gestire tutti i contenuti

---
## Come avviare il progetto

```bash
# Clona il repository
git clone https://github.com/kjiel13/music-archive

# Installa le dipendenze
pip install flask werkzeug

# Avvia l'app
python app.py
```

L'app sarà disponibile su `http://localhost:5000`


## Struttura del database

| Tabella | Contenuto |

| `categorie` | Band attuali, passate, collaborazioni |
| `bands` | Nome, genere, anno, ruolo, categoria, immagine sfondo |
| `albums` | Nome, anno, band collegata, note, embed Bandcamp |
| `brani` | Titolo, album collegato, file audio opzionale |
| `foto` | Collegate a una band, con didascalia |
| `video` | URL YouTube collegati a una band |
| `live` | Data, città, venue, band, note |
| `utenti` | Username e password hashata |

