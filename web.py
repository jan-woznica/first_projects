import sqlite3
from flask import Flask, request, redirect
from markupsafe import escape

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def uvod():
    spojeni = sqlite3.connect("nakup.db")

    if request.method == "POST":
        surovina = request.form["surovina"]
        if surovina:
            spojeni.execute("INSERT INTO nakup (nazev) VALUES (?)", (surovina,))
            spojeni.commit()
        spojeni.close()
        return redirect("/")

    html = """<h1>Nákupní seznam</h1>
    <form method="post">
        <Input name="surovina">
        <button>Přidat</button>
    </form>
    <ul>"""

    for radek in spojeni.execute("SELECT rowid, nazev FROM nakup"):
        html += f"""<li>{escape(radek[1])}
        <form method="post" action="/koupeno/{radek[0]}" style="display:inline">
            <button>Koupeno</button>
        </form></li>"""

    spojeni.close()
    return html + "</ul>"

@app.route("/koupeno/<int:cislo>", methods=["POST"])
def koupeno(cislo):
    spojeni = sqlite3.connect("nakup.db")
    spojeni.execute("DELETE FROM nakup WHERE rowid = ?", (cislo,))
    spojeni.commit()
    spojeni.close()
    return redirect("/")                                                                               

app.run(debug=True)

