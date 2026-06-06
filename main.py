from flask import Flask
import random
app = Flask(__name__)
facts_list = ["Did you know that in the 2008 PC Game, GTA IV, characters mention a lot of other countries and cities but no matter how much you travel through the ocean, you never get to them?", "The main vehicle from one of the protagonists in GTA V, Michael, is from the Obey brand, which is a parody version of the real life car brand Audi", "Did you know that the GTA universe is a parody of the real life with twists and a more sarcastic approach to real life problems and events?"]
secret_list = ["Obey Tailgater", "Obey 9F", "Obey 9F Cabrio", "Obey 8F Drafter", "Obey 8F", "Obey Omnis", "Obey Rocoto", "Obey S80RR", "Obey Tailgater S", "Obey 9F Coupe"]

@app.route("/")
def hello_world():
    return '<a href="/rand_fact">Nice facts about GTA!</a>', '<h1>Welcome to the GTA facts website!</h1>'

@app.route("/rand_fact")
def rand_fact():
    return f'<p>{random.choice(facts_list)}</P>'

@app.route("/secret")
def guess():
    if random.choice(secret_list) == "Obey Tailgater":
        return '<h1>Congratulations! You guessed the secret car!</h1>'
    else:
        return '<h1>Sorry, that is not the protagonist car. Try again!</h1>'

app.run(debug=True)