from flask import Flask, render_template, request
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/tampilkannama")
def index3():
    name = request.args.get("nama mhs", "nilai default")
    return render_template("index2.html", name2=name)

if __name__ == "__main__":
    app.run(debug=True)