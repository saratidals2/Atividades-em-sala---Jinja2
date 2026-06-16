from flask import Flask, render_template
import dados

app = Flask(__name__)

@app.route("/biblioteca", methods = ['GET'])
def biblioteca():
    biblio = dados.carregar_do_arquivo()

    return render_template("index.html", biblio = biblio)









if __name__ == "__main__":
    app.run()