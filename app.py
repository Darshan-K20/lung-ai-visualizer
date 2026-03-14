from flask import Flask, render_template, request
import json

app = Flask(__name__)

# Load disease database
with open("diseases.json") as f:
    diseases = json.load(f)


# AI-like explanation generator (offline)
def generate_ai_explanation(disease):

    symptoms = f"""
Common symptoms of {disease} may include:
• Persistent cough
• Shortness of breath
• Chest tightness or pain
• Fatigue
"""

    progression = f"""
{disease} affects the lungs by damaging lung tissues or narrowing the airways.
This reduces the ability of the lungs to supply oxygen to the body efficiently.
"""

    treatment = f"""
Treatment for {disease} may include:
• Medications or inhalers
• Antibiotics (for infections)
• Oxygen therapy
• Lifestyle changes and regular medical monitoring
"""

    return symptoms, progression, treatment


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Visualization route
@app.route("/visualize", methods=["POST"])
def visualize():

    disease = request.form["disease"].lower()

    # If disease exists in database
    if disease in diseases:

        data = diseases[disease]

        return render_template(
            "result.html",
            disease=disease.title(),
            symptoms=data["symptoms"],
            progression=data["progression"],
            treatment=data["treatment"],
            image=data["image"],
            video=data["video"]
        )

    # If disease NOT in database
    else:

        symptoms, progression, treatment = generate_ai_explanation(disease)

        return render_template(
            "result.html",
            disease=disease.title(),
            symptoms=symptoms,
            progression=progression,
            treatment=treatment,
            image="default_lung.png",
            video="default.mp4"
        )


if __name__ == "__main__":
    app.run(debug=True)