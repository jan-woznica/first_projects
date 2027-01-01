import _sqlite3

spojeni = _sqlite3.connect("nakup.db")
spojeni.execute("ALTER TABLE nakup ADD COLUMN mnozstvi TEXT")
spojeni.commit()
spojeni.close()