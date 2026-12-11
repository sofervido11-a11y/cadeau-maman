
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def accueil():
    return render_template_string("""
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pour Maman ❤️</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    min-height: 100vh;
    padding: 25px 12px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-family: Georgia, serif;
    background: linear-gradient(135deg, #ffc4e8, #d9b5ff);
    overflow-x: hidden;
}

.carte {
    background: white;
    padding: 40px;
    border-radius: 30px;
    width: min(100%, 650px);
    text-align: center;
    box-shadow: 0 15px 40px #0002;
}

h1 {
    color: #d66b9c;
}

p {
    color: #777;
    line-height: 1.7;
}

button {
    background: #e783b3;
    color: white;
    border: none;
    padding: 17px 30px;
    border-radius: 30px;
    font-size: 17px;
    cursor: pointer;
    margin-top: 20px;
}

button:hover {
    background: #ca6397;
    transform: scale(1.05);
}

#accueil {
    display: block;
}

#lettre {
    display: none;
    text-align: left;
}

#lettre h1 {
    text-align: center;
}

.message {
    white-space: pre-line;
    line-height: 1.9;
    color: #65465a;
    font-size: 16px;
}

.sortie {
    animation: balayer 0.7s forwards;
}

.entree {
    animation: apparition 1s ease forwards;
}

@keyframes balayer {
    to {
        transform: translateX(120vw);
        opacity: 0;
    }
}

@keyframes apparition {
    from {
        opacity: 0;
        transform: translateX(-60px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

.decor {
    text-align: center;
    font-size: 28px;
    margin: 15px;
}

@media(max-width: 500px) {
    .carte {
        padding: 25px 20px;
    }
    .message {
        font-size: 15px;
    }
}
</style>
</head>

<body>

<div class="carte" id="accueil">

    <div class="decor">🌸 💗 🌸</div>

    <h1>Bienvenue Maman !</h1>

    <p>
        J'ai préparé une petite surprise
        rien que pour toi.
    </p>

    <div class="decor">💕</div>

    <button onclick="ouvrirLettre()">
        Découvrir ma surprise ❤️
    </button>

    <p>Avec tout mon amour 💗</p>

</div>

<div class="carte" id="lettre">

    <div class="decor">🌷 💗 🌷</div>

    <h1>Pour ma maman ❤️</h1>

    <div class="message">
Maman,

Je voulais profiter de cette petite surprise pour prendre le temps de te dire quelque chose que je ne te dis peut-être pas assez souvent : merci pour tout ce que tu fais pour moi.

Merci d'être toujours là, dans les bons comme dans les mauvais moments. Merci pour tous les sacrifices que tu fais, pour le temps que tu me consacres, pour ton aide, tes conseils et tout l'amour que tu me donnes chaque jour.

Je sais que ce n'est pas toujours facile et que tu fais énormément de choses pour moi, parfois même sans que je m'en rende compte. Mais sache que je remarque tout ce que tu fais et que je t'en suis vraiment reconnaissant.

Merci de toujours vouloir mon bonheur, de m'aider à avancer, de croire en moi et de me soutenir même lorsque je fais des erreurs. Tu es une personne incroyable et je ne pourrai jamais assez te remercier pour tout ce que tu m'apportes.

Je sais que je ne suis pas toujours facile, que je peux parfois être désagréable ou ne pas montrer suffisamment ma reconnaissance, mais je veux que tu saches une chose : je t'aime énormément.

Tu comptes plus que tout pour moi et je suis vraiment heureux de t'avoir comme maman. Peu importe ce qui arrivera dans la vie, je n'oublierai jamais tout ce que tu as fait pour moi.

J'espère pouvoir te rendre un jour tout le bonheur que tu m'apportes et te rendre aussi fière de moi que je suis fier de t'avoir comme maman.

Cette petite surprise n'est peut-être pas grand-chose, mais je l'ai faite avec tout mon cœur, simplement pour te rappeler à quel point tu es importante pour moi.

Merci pour tout, maman. Merci d'être toi.

    </div>

    <h2 style="text-align:center;color:#d66b9c;">
        Je t'aime plus que tout ❤️
    </h2>

    <p style="text-align:center;">
        Ton fils qui t'aime très fort. 💗
    </p>

    <div class="decor">🌸 🌹 🌸</div>

</div>

<script>
function ouvrirLettre() {
    const accueil = document.getElementById("accueil");
    const lettre = document.getElementById("lettre");

    accueil.classList.add("sortie");

    setTimeout(function() {
        accueil.style.display = "none";
        lettre.style.display = "block";
        lettre.classList.add("entree");
        window.scrollTo(0, 0);
    }, 700);
}
</script>

</body>
</html>
""")

if __name__ == "__main__":
    app.run(debug=True)
