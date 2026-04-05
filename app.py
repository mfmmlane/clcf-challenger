from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "clcf-challenger-dev-key")

FORMATIONS = [
    {
        "slug": "bachelor-cinema-fiction",
        "titre": "Bachelor Cinéma & Fiction",
        "niveau": "Bac+3",
        "duree": "3 ans",
        "rncp": "Niveau 6",
        "accroche": "La formation fondatrice. Maîtrisez tous les métiers du plateau avant de vous spécialiser.",
        "description": "Formation complète en 3 ans avec une année de tronc commun, puis 2 années de spécialisation. Vous tournez dès la première semaine et réalisez plus de 15 films avant votre diplôme.",
        "specialisations": ["Réalisation", "Scénario", "Montage", "Scripte", "Direction de Production", "Assistant Réalisation"],
        "equipements": ["Arri Amira", "Canon C70", "Sony PMW-F3", "Adobe CC", "Avid", "Final Cut Pro"],
        "debouches": ["Réalisateur", "Scénariste", "Monteur", "Scripte", "1er Assistant Réalisation"],
        "points_forts": ["15+ films en 3 ans", "100% profs professionnels actifs", "Plateau de tournage 4200m²", "Titres RNCP reconnus État"],
        "tag": "Formation phare",
        "couleur": "rouge",
    },
    {
        "slug": "mastere-realisation",
        "titre": "Mastère Libre Réalisation",
        "niveau": "Bac+5",
        "duree": "2 ans",
        "rncp": "Niveau 7",
        "accroche": "Pour ceux qui ont déjà un regard. Affirmez votre singularité de réalisateur.",
        "description": "Programme de 2 ans destiné aux profils ayant déjà une expérience cinématographique. Focus sur l'écriture et la réalisation de projets ambitieux, le développement d'un univers personnel et l'accès aux réseaux de l'industrie.",
        "specialisations": ["Réalisation long-métrage", "Séries OTT", "Documentaire de création"],
        "equipements": ["Arri Amira", "DaVinci Resolve", "Pro Tools", "Studio son professionnel"],
        "debouches": ["Réalisateur long-métrage", "Réalisateur séries", "Auteur-réalisateur"],
        "points_forts": ["Développement projet personnel", "Accès réseau Cannes", "Mentorat pros de l'industrie", "Réseau Galileo 47 écoles"],
        "tag": "Excellence",
        "couleur": "noir",
    },
    {
        "slug": "mastere-ia-realisation",
        "titre": "Mastère Direction Artistique & Réalisation IA",
        "niveau": "Bac+5",
        "duree": "2 ans",
        "rncp": "Niveau 7",
        "accroche": "Le premier mastère en France formant aux nouvelles écritures de l'IA. Prix Innovation Eduniversal 2026.",
        "description": "Formation unique en France à l'intersection de la réalisation cinématographique et de l'intelligence artificielle générative. Apprenez à créer, diriger et produire des œuvres visuelles avec les outils IA de nouvelle génération.",
        "specialisations": ["Réalisation IA générative", "Direction artistique numérique", "Production vidéo IA"],
        "equipements": ["Outils IA génératifs (Sora, Runway ML)", "Arri Amira", "DaVinci Resolve", "Plateformes OTT"],
        "debouches": ["Directeur Artistique IA", "Réalisateur contenu numérique", "Créateur OTT", "Consultant IA/Cinéma"],
        "points_forts": ["Prix Innovation Eduniversal 2026", "Formation unique en France", "Partenariats tech & cinéma", "Débouchés marché en pleine croissance"],
        "tag": "Innovation 2026",
        "couleur": "rouge",
    },
    {
        "slug": "mastere-production-distribution",
        "titre": "Mastère Production & Distribution",
        "niveau": "Bac+5",
        "duree": "2 ans",
        "rncp": "Niveau 7",
        "accroche": "Les films se font sur les plateaux. Ils vivent grâce aux producteurs.",
        "description": "Formation aux métiers de la production et de la distribution cinématographique. Gestion de projet, financement, relations avec les diffuseurs, stratégie de sortie nationale et internationale.",
        "specialisations": ["Production long-métrage", "Distribution nationale", "Ventes internationales"],
        "equipements": ["Outils de budgétisation", "Logiciels de gestion de production", "Plateformes de distribution"],
        "debouches": ["Producteur délégué", "Chargé de distribution", "Responsable acquisitions"],
        "points_forts": ["Partenariats Gaumont, Pathé, Canal+", "Réseau Galileo international", "Accès festivals majeurs", "Stages en maisons de production"],
        "tag": "Business du cinéma",
        "couleur": "noir",
    },
    {
        "slug": "bachelor-realisation-interpretation",
        "titre": "Bachelor Réalisation & Interprétation",
        "niveau": "Bac+3",
        "duree": "3 ans",
        "rncp": "Niveau 6",
        "accroche": "En partenariat avec le Cours Florent. Réalisateurs et acteurs formés ensemble, sur le même plateau.",
        "description": "Programme unique co-construit avec le Cours Florent. Les étudiants en réalisation travaillent aux côtés de comédiens professionnels dès la première année. Une synergie unique qui enrichit le regard de chacun.",
        "specialisations": ["Réalisation fiction", "Direction d'acteurs", "Mise en scène"],
        "equipements": ["Plateau de tournage CLCF", "Studios Cours Florent", "Matériel professionnel"],
        "debouches": ["Réalisateur fiction", "Metteur en scène", "Directeur casting"],
        "points_forts": ["Partenariat exclusif Cours Florent", "Direction d'acteurs dès l'an 1", "Deux réseaux professionnels", "Expérience unique en France"],
        "tag": "Exclusif",
        "couleur": "rouge",
    },
]

ALUMNI = [
    {"nom": "Sarah M.", "promo": "Promo 2019", "role": "Réalisatrice", "projet": "Sélection Cannes 2024 — Court-métrage en compétition officielle"},
    {"nom": "Antoine D.", "promo": "Promo 2018", "role": "Scénariste", "projet": "Série Canal+ diffusée en 2023"},
    {"nom": "Léa K.", "promo": "Promo 2021", "role": "Monteuse", "projet": "Montage du film 'L'Amour Ouf' — César 2025"},
    {"nom": "Youssef B.", "promo": "Promo 2020", "role": "1er Assistant Réalisation", "projet": "Production internationale Netflix 2024"},
]

PARTENAIRES = [
    "ARRI", "Gaumont", "Canal+", "Pathé", "Cours Florent", "CIFACOM", "CampusFrance", "Galileo Global Education"
]

EVENEMENTS = [
    {"titre": "Portes Ouvertes", "date": "11 avril 2026", "heure": "10h — 17h", "description": "Visitez le campus, rencontrez les formateurs, découvrez nos plateaux de tournage.", "cta": "Je m'inscris", "urgence": True},
    {"titre": "Réunion d'Information en ligne", "date": "28 avril 2026", "heure": "18h30", "description": "Présentation des formations, admission, financement — en 45 minutes depuis chez vous.", "cta": "Je participe", "urgence": False},
    {"titre": "Journée Portes Ouvertes Mastères", "date": "15 mai 2026", "heure": "14h — 18h", "description": "Session dédiée aux Mastères Bac+5 — Réalisation, IA, Production.", "cta": "Je réserve", "urgence": False},
]


@app.route("/")
def index():
    return render_template("index.html",
                           formations=FORMATIONS[:3],
                           alumni=ALUMNI,
                           partenaires=PARTENAIRES,
                           evenements=EVENEMENTS)


@app.route("/formations")
def formations():
    niveau = request.args.get("niveau", "tous")
    if niveau == "tous":
        liste = FORMATIONS
    else:
        liste = [f for f in FORMATIONS if f["niveau"] == niveau]
    return render_template("formations.html", formations=liste, niveau_actif=niveau)


@app.route("/formations/<slug>")
def formation_detail(slug):
    formation = next((f for f in FORMATIONS if f["slug"] == slug), None)
    if not formation:
        return redirect(url_for("formations"))
    return render_template("formation_detail.html", f=formation)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        nom = request.form.get("nom", "").strip()
        email = request.form.get("email", "").strip()
        telephone = request.form.get("telephone", "").strip()
        formation = request.form.get("formation", "").strip()
        niveau_etudes = request.form.get("niveau_etudes", "").strip()
        message = request.form.get("message", "").strip()
        session_souhaitee = request.form.get("session_souhaitee", "").strip()

        errors = []
        if not nom:
            errors.append("Le nom est requis.")
        if not email or "@" not in email:
            errors.append("Un email valide est requis.")
        if not formation:
            errors.append("Veuillez sélectionner une formation.")

        if errors:
            flash("|".join(errors), "error")
            return render_template("contact.html", formations=FORMATIONS,
                                   form_data=request.form)

        # En production : envoyer un email via Flask-Mail
        # Pour l'instant : log et confirmation
        print(f"[CONTACT] {nom} <{email}> — {formation} — {message[:80]}")
        return redirect(url_for("contact_merci"))

    return render_template("contact.html", formations=FORMATIONS, form_data={})


@app.route("/contact/merci")
def contact_merci():
    return render_template("contact_merci.html")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
