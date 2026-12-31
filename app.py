from flask import Flask,render_template
import json
from pathlib import Path
app=Flask(__name__)
products=json.loads((Path(__file__).parent/"products.json").read_text())
@app.route("/")
def home(): return render_template("page.html",products=products)
@app.route("/health")
def health(): return "ok"
