from flask import Flask, render_template, request
import pickle, os

app = Flask(__name__)

AI_AVAILABLE = os.path.exists("ai_model/model.pkl")

if AI_AVAILABLE:
    model = pickle.load(open("ai_model/model.pkl", "rb"))
    vectorizer = pickle.load(open("ai_model/vector.pkl", "rb"))

VITAMINS = {

    "Vitamin A": {
        "keywords": ["vision", "night blindness", "dry eyes", "eye problem"],
        "cause": "Vitamin A deficiency is caused by low intake of fruits and vegetables rich in beta-carotene.",
        "benefits": "Improves eyesight, boosts immunity, and keeps skin healthy.",
        "foods": ["Carrot", "Spinach", "Milk", "Mango"],
        "dos": "Eat orange and green vegetables regularly.",
        "donts": "Avoid high-dose supplements without medical advice.",
        "image": "vitaminA.png"
    },

    "Vitamin B6": {
        "keywords": ["irritation", "depression", "confusion", "cracked lips"],
        "cause": "Occurs due to poor diet or long-term medication use.",
        "benefits": "Supports brain development and hormone regulation.",
        "foods": ["Banana", "Chicken", "Potato", "Fish"],
        "dos": "Eat protein-rich foods.",
        "donts": "Avoid excessive alcohol intake.",
        "image": "vitaminB6.png"
    },

    "Vitamin B9 (Folate)": {
        "keywords": ["anemia", "weakness", "poor growth", "pregnancy issue"],
        "cause": "Low intake of leafy vegetables and legumes.",
        "benefits": "Essential for red blood cell formation and pregnancy health.",
        "foods": ["Spinach", "Beans", "Peas", "Orange"],
        "dos": "Eat leafy greens daily.",
        "donts": "Avoid overcooking vegetables.",
        "image": "vitaminB9.png"
    },

    "Vitamin B12": {
        "keywords": ["tired", "fatigue", "numb", "tingling", "weak", "memory loss"],
        "cause": "Occurs due to low animal food intake or absorption problems.",
        "benefits": "Maintains nerve health and produces red blood cells.",
        "foods": ["Eggs", "Milk", "Fish", "Meat"],
        "dos": "Include animal-based foods or supplements if advised.",
        "donts": "Avoid skipping meals.",
        "image": "vitaminB12.png"
    },

    "Vitamin C": {
        "keywords": ["cold", "infection", "bleeding gums", "slow healing"],
        "cause": "Low intake of fresh fruits and vegetables.",
        "benefits": "Boosts immunity and speeds wound healing.",
        "foods": ["Orange", "Guava", "Lemon", "Strawberry"],
        "dos": "Eat fresh fruits daily.",
        "donts": "Avoid excessive junk food.",
        "image": "vitaminC.png"
    },

    "Vitamin D": {
        "keywords": ["bone pain", "back pain", "joint pain", "muscle weakness"],
        "cause": "Lack of sunlight exposure and low dietary intake.",
        "benefits": "Strengthens bones and improves immunity.",
        "foods": ["Sunlight", "Milk", "Fish", "Egg yolk"],
        "dos": "Get 15–20 minutes sunlight daily.",
        "donts": "Avoid staying indoors all day.",
        "image": "vitaminD.png"
    },

    "Vitamin E": {
        "keywords": ["hair fall", "dry skin", "aging skin", "rough skin"],
        "cause": "Low intake of healthy fats.",
        "benefits": "Improves skin, hair, and antioxidant protection.",
        "foods": ["Almonds", "Seeds", "Spinach", "Avocado"],
        "dos": "Eat nuts and seeds regularly.",
        "donts": "Avoid fried foods excess.",
        "image": "vitaminE.png"
    },

    "Vitamin K": {
        "keywords": ["bleeding", "slow clotting", "bruises"],
        "cause": "Low intake of green vegetables.",
        "benefits": "Helps blood clotting and bone health.",
        "foods": ["Broccoli", "Spinach", "Cabbage"],
        "dos": "Eat green vegetables regularly.",
        "donts": "Avoid unnecessary antibiotics.",
        "image": "vitaminK.png"
    }

}


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    text = request.form["condition"].lower()

    for vit, info in VITAMINS.items():
        for k in info["keywords"]:
            if k in text:
                return render_template("result.html", vitamin=vit, info=info)

    if AI_AVAILABLE:
        X = vectorizer.transform([text])
        pred = model.predict(X)[0]
        if pred in VITAMINS:
            return render_template("result.html", vitamin=pred, info=VITAMINS[pred])

    return render_template("result.html", vitamin="Unknown", info=None)

if __name__ == "__main__":
    app.run(debug=True)
