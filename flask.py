app = Flask(_name_)

@app.route("/")
def home():
    return """
    <h1> I am Home page </h1>
    <h2> I am running in flask </h2>
    """
if _name=='main_':
    app.run()