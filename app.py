
from flask import Flask, render_template_string

app = Flask(__name__)

BASE = """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta name="google-site-verification" content="YuKpXFE4noUjQBsHvRh8-CmWisMRdEi4t6GxJEM1wH0" />
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>{{ title }} | La Cavina</title>

<style>
* {
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    margin: 0;
    font-family: Georgia, serif;
    background: #f8f4ec;
    color: #38251f;
}

header {
    background: #421e28;
    color: #fff8ed;
    padding: 22px 7%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 18px;
}

.logo {
    font-size: 30px;
    letter-spacing: 5px;
    font-weight: bold;
}

nav {
    display: flex;
    flex-wrap: wrap;
    gap: 18px;
}

nav a {
    color: #fff8ed;
    text-decoration: none;
    font-size: 15px;
}

nav a:hover,
nav a.active {
    color: #d7ad79;
}

.hero {
    min-height: 580px;
    background:
    linear-gradient(#1b101080, #1b101080),
    url("https://images.unsplash.com/photo-1510812431401-41d2bd2722f3?auto=format&fit=crop&w=1800&q=85");
    background-size: cover;
    background-position: center;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    color: white;
    padding: 40px 20px;
}

.hero h1 {
    font-size: clamp(48px, 9vw, 95px);
    letter-spacing: 10px;
    margin: 0;
}

.hero p {
    font-size: 22px;
}

.button {
    display: inline-block;
    background: #b68b59;
    color: white;
    padding: 14px 28px;
    text-decoration: none;
    margin-top: 18px;
    transition: 0.3s;
}

.button:hover {
    background: #91683d;
}

section {
    padding: 75px 9%;
    text-align: center;
}

h2 {
    color: #702f3b;
    font-size: 36px;
}

.intro {
    max-width: 780px;
    margin: 20px auto;
    line-height: 1.9;
    font-size: 18px;
}

.page-banner {
    background: #eee3d3;
    padding: 65px 20px;
    text-align: center;
}

.page-banner h1 {
    color: #702f3b;
    font-size: 42px;
}

.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 25px;
    margin-top: 35px;
}

.card {
    background: white;
    padding-bottom: 20px;
}

.card img {
    width: 100%;
    height: 240px;
    object-fit: cover;
}

.card h3 {
    color: #702f3b;
}

.card p {
    padding: 0 15px;
    line-height: 1.6;
}

.story {
    background: #eee3d3;
}

.contact {
    background: #421e28;
    color: white;
}

.contact h2 {
    color: #fff0dc;
}

.contact a {
    color: #e7c18e;
}

.hours {
    max-width: 480px;
    margin: 30px auto;
    text-align: left;
    line-height: 2;
    border-top: 1px solid #a77c68;
    border-bottom: 1px solid #a77c68;
    padding: 20px;
}

.hours strong {
    color: #e7c18e;
}

footer {
    background: #29171b;
    color: #e9dccc;
    text-align: center;
    padding: 25px;
    line-height: 1.8;
}

footer a {
    color: #e7c18e;
}

@media(max-width:650px) {
    header {
        justify-content: center;
    }

    nav {
        justify-content: center;
    }

    .hero {
        min-height: 420px;
    }

    section {
        padding: 55px 7%;
    }
}
</style>
</head>

<body>

<header>
    <div class="logo">LA CAVINA</div>

    <nav>
        <a class="{{ 'active' if active == 'accueil' else '' }}" href="/">Accueil</a>
        <a class="{{ 'active' if active == 'histoire' else '' }}" href="/histoire">Notre histoire</a>
        <a class="{{ 'active' if active == 'carte' else '' }}" href="/carte">La carte</a>
        <a class="{{ 'active' if active == 'galerie' else '' }}" href="/galerie">Galerie</a>
        <a class="{{ 'active' if active == 'contact' else '' }}" href="/contact">Contact</a>
    </nav>
</header>

{{ content | safe }}

<footer>
    <strong>LA CAVINA</strong><br>
    Au bord de la Seine, sur la marina<br>
    8 véloroute Saquana, 95240 Cormeilles-en-Parisis<br>
    Téléphone :
    <a href="tel:0183846567">01 83 84 65 67</a><br>
    © La Cavina - Tous droits réservés
</footer>

</body>
</html>
"""


def page(active, title, content):
    return render_template_string(
        BASE,
        active=active,
        title=title,
        content=content
    )


# PAGE ACCUEIL
@app.route("/")
def accueil():

    content = """
    <div class="hero">
        <div>
            <h1>LA CAVINA</h1>
            <p>Le plaisir du vin, le goût du partage.</p>
            <p>Votre adresse au bord de la Seine.</p>
            <a class="button" href="/histoire">
                DÉCOUVRIR LA CAVINA
            </a>
        </div>
    </div>

    <section>
        <h2>Bienvenue chez La Cavina</h2>

        <p class="intro">
            Bienvenue chez La Cavina, un lieu chaleureux
            situé au bord de la Seine, sur la marina de
            Cormeilles-en-Parisis.

            Un endroit pour se retrouver, partager
            de bons moments et profiter d'un cadre
            agréable au bord de l'eau.
        </p>

        <a class="button" href="/contact">
            NOUS TROUVER
        </a>
    </section>

    <section class="story">
        <h2>Un lieu, une ambiance, un esprit</h2>

        <p class="intro">
            Découvrez notre histoire, notre univers
            et les informations pratiques pour nous rendre visite.
        </p>

        <a class="button" href="/galerie">
            VOIR LA GALERIE
        </a>
    </section>

    <section>
        <h2>Au bord de la Seine</h2>

        <p class="intro">
            La Cavina vous accueille dans un cadre
            situé sur la marina, pour profiter d'un
            moment agréable au bord de l'eau.
        </p>
    </section>
    """

    return page("accueil", "Accueil", content)


# PAGE HISTOIRE
@app.route("/histoire")
def histoire():

    content = """
    <div class="page-banner">
        <h1>Notre histoire</h1>
        <p>Découvrez l'esprit de La Cavina.</p>
    </div>

    <section>
        <h2>Bienvenue dans notre univers</h2>

        <p class="intro">
            La Cavina est un lieu imaginé autour
            du partage, de la convivialité et du
            plaisir de se retrouver.

            Situé au bord de la Seine, sur la marina,
            notre établissement vous accueille dans
            une atmosphère chaleureuse.
        </p>

        <p class="intro">
            Nous compléterons cette page avec
            la véritable histoire du lieu et des
            photos dès que possible.
        </p>
    </section>

    <section class="story">
        <h2>Notre emplacement</h2>

        <p class="intro">
            Un cadre au bord de l'eau, sur la marina
            de Cormeilles-en-Parisis.
        </p>

        <a class="button" href="/contact">
            VENIR NOUS VOIR
        </a>
    </section>
    """

    return page("histoire", "Notre histoire", content)


# PAGE CARTE
@app.route("/carte")
def carte():

    content = """
    <div class="page-banner">
        <h1>Notre carte</h1>
        <p>À découvrir chez La Cavina.</p>
    </div>

    <section>
        <h2>Vins et gourmandises</h2>

        <p class="intro">
            Retrouvez ici notre univers autour des vins,
            des gourmandises et des découvertes.
            La carte détaillée et les tarifs seront
            ajoutés dès que nous aurons les informations exactes.
        </p>

        <div class="cards">

            <div class="card">
                <h3>Les vins</h3>
                <p>
                    Découvrez notre sélection
                    et nos propositions.
                </p>
            </div>

            <div class="card">
                <h3>Les gourmandises</h3>
                <p>
                    Des saveurs à découvrir
                    et à partager.
                </p>
            </div>

            <div class="card">
                <h3>Les découvertes</h3>
                <p>
                    Retrouvez nos suggestions
                    du moment.
                </p>
            </div>

        </div>
    </section>
    """

    return page("carte", "La carte", content)


# PAGE GALERIE
@app.route("/galerie")
def galerie():

    content = """
    <div class="page-banner">
        <h1>Galerie photos</h1>
        <p>Un aperçu de l'univers de La Cavina.</p>
    </div>

    <section>
        <h2>La Cavina en images</h2>

        <p class="intro">
            Découvrez bientôt les photos de notre
            établissement, de la marina et de
            son ambiance.
        </p>

        <div class="cards">

            <div class="card">
                <img
                src="https://images.unsplash.com/photo-1510812431401-41d2bd2722f3?auto=format&fit=crop&w=700&q=80"
                alt="Ambiance autour du vin">

                <h3>Notre ambiance</h3>
            </div>

            <div class="card">
                <img
                src="https://images.unsplash.com/photo-1516594915697-87eb3b1c14ea?auto=format&fit=crop&w=700&q=80"
                alt="Bouteilles">

                <h3>Notre univers</h3>
            </div>

            <div class="card">
                <img
                src="https://images.unsplash.com/photo-1547595628-c61a29f496f0?auto=format&fit=crop&w=700&q=80"
                alt="Table gourmande">

                <h3>Le plaisir de partager</h3>
            </div>

        </div>
    </section>
    """

    return page("galerie", "Galerie photos", content)


# PAGE CONTACT
@app.route("/contact")
def contact():

    content = """
    <div class="page-banner">
        <h1>Nous contacter</h1>
        <p>Retrouvez La Cavina au bord de la Seine.</p>
    </div>

    <section class="contact">

        <h2>Retrouvez-nous</h2>

        <p class="intro">
            Nous vous accueillons sur la marina,
            au bord de la Seine, à Cormeilles-en-Parisis.
        </p>

        <p>
            <strong>Adresse</strong><br>
            8 véloroute Saquana<br>
            95240 Cormeilles-en-Parisis
        </p>

        <p>
            <strong>Téléphone</strong><br>
            <a href="tel:0183846567">
                01 83 84 65 67
            </a>
        </p>

        <h2>Nos horaires</h2>

        <div class="hours">
            <strong>Lundi</strong> : Fermé<br>
            <strong>Mardi</strong> : 16h - 23h<br>
            <strong>Mercredi</strong> : 16h - 23h<br>
            <strong>Jeudi</strong> : 16h - 23h<br>
            <strong>Vendredi</strong> : 16h - 23h<br>
            <strong>Samedi</strong> : 11h - 23h<br>
            <strong>Dimanche</strong> : 11h - 21h
        </div>

        <h2>Au bord de la Seine</h2>

        <p class="intro">
            Retrouvez-nous sur la marina
            pour profiter d'un cadre au bord de l'eau.
        </p>

        <a class="button"
        href="https://www.google.com/maps/search/?api=1&query=8+veloroute+Saquana+95240+Cormeilles-en-Parisis"
        target="_blank">
            VOIR SUR GOOGLE MAPS
        </a>

    </section>
    """

    return page("contact", "Contact", content)


if __name__ == "__main__":
    app.run(debug=True)

