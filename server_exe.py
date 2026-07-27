from flask import Flask,request

app = Flask(__name__)
users=[
    {
        "name":"yehuda","id":5
    },
    {
        "name": "yoseph", "id":3
    }
]

@app.route("/")
def home():
    return "jonathans site"

@app.route("/hello")
def text():
    return "my own text"

@app.route("/users/<id>")
def get_id(id):
    for user in users:
        if user["id"] == int(id):
            return {"id":user["id"]}
    return "not found"

@app.route("/items",methods=["GET", "POST"])
def items():
    if request.method == "POST":
        data = request.json
        return {"created":data},201
    return users
app.run(debug=True)