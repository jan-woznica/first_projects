import sqlite3
from flask import Flask, request, redirect, render_template


app = Flask(__name__)

spojeni = sqlite3.connect("nakup.db")
spojeni.execute("CREATE TABLE IF NOT EXISTS nakup (nazev TEXT, mnozstvi TEXT)")
spojeni.commit()
spojeni.close()

@app.route("/", methods=["GET", "POST"])
def uvod():
    spojeni = sqlite3.connect("nakup.db")

    if request.method == "POST":
        surovina = request.form["surovina"]
        mnozstvi = request.form["mnozstvi"]
        if surovina:
            spojeni.execute("INSERT INTO nakup (nazev, mnozstvi) VALUES (?, ?)", (surovina, mnozstvi))
            spojeni.commit()
        spojeni.close()
        return redirect("/")

    polozky = spojeni.execute("SELECT rowid, nazev, mnozstvi FROM nakup").fetchall()
    spojeni.close()
    return render_template("index.html", polozky=polozky)


@app.route("/koupeno/<int:cislo>", methods=["POST"])
def koupeno(cislo):
    spojeni = sqlite3.connect("nakup.db")
    spojeni.execute("DELETE FROM nakup WHERE rowid = ?", (cislo,))
    spojeni.commit()
    spojeni.close()
    return redirect("/")                                                                               

app.run(debug=True)

