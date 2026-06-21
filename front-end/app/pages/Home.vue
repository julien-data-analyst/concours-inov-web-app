<script setup>
</script>

<template>
  <div class="font-arial text-ardoise-150">
    <!-- HERO avec logo en arrière-plan, une seule fois -->
    <section class="hero">
      <div class="hero-overlay">
        <h1 class="hero-title">
          Bienvenue sur le site web non-officiel du concours i-nov
        </h1>
      </div>
    </section>

    <div class="max-w-4xl mx-auto px-6 py-10 space-y-10 text-xl">
      <p class="text-justify leading-relaxed">
        Ce site web est à but de recherche sur les projets lauréats des différentes vagues de ce concours
        et d'observer les innovations par les entreprises. Il est composé de plusieurs onglets dont :
      </p>

      <ul class="text-justify leading-relaxed list-disc pl-6 space-y-2">
        <li><strong>Accueil :</strong> la page actuelle qui sert à la présentation de ce concours</li>
        <li><strong>Projets :</strong> onglet de recherche permettant de regarder tous les projets avec la possibilité de filtrer par plusieurs critères</li>
        <li><strong>Tableau de bord :</strong> onglet permettant la consultation d'un tableau de bord pour observer des indicateurs et visuels graphiques sur les concours</li>
      </ul>

      <p class="text-justify leading-relaxed">
        Si vous voulez observer un peu plus en détails le contenu de ce projet, vous pouvez aller regarder le dépôt
        <a href="https://github.com/julien-data-analyst/concours-inov-web-app" target="_blank" class="text-saphir-150 font-bold hover:text-principales-rouge transition-colors">github</a>
        à cet effet. Maintenant, je vais expliquer ce qu'est le concours i-nov.
      </p>

      <h2 class="title-h2">C'est quoi le concours i-nov ?</h2>
      <p class="text-justify leading-relaxed">
        Le concours i-Nov soutient des projets d'innovation au potentiel particulièrement fort pour l'économie
        française portés par des start-up et des PME, afin de favoriser l'émergence d'entreprises leaders dans
        leur domaine et pouvant prétendre à une envergure mondiale. Sont concernés les projets de recherche,
        développement et innovation, dont les coûts totaux se situent entre 1M € et 5 M€ et d'une durée de 12
        à 36 mois. À travers le Programme d'investissements d'avenir, il mobilise jusqu'à 80 millions d'euros
        par an autour de thématiques comme la révolution numérique, la transition écologique et énergétique,
        la santé ou la sécurité. À la clé, une aide financière jusqu'à 45 % du coût du projet sous forme de
        subventions et avances récupérables. i-Nov, c'est 692 lauréats depuis la création du dispositif en 2017.
      </p>

      <div id="concours_inov" class="flex flex-col items-center gap-3">
        <img
          src="/evenement_concours.jpg"
          alt="concours i-nov"
          width="500"
          height="250"
          class="rounded-lg shadow-md"
        />
        <p class="text-justify text-sm text-ardoise-500">
          Source :
          <a href="https://www.enseignementsup-recherche.gouv.fr/fr/le-concours-i-nov-49817" target="_blank" class="text-saphir-150 hover:text-principales-rouge transition-colors">
            enseignementsup-recherche.gouv.fr
          </a>
        </p>
      </div>

      <h2 class="text-center justify-content-center m-2 p-2 font-arial-bold text-xl rounded-full bg-principales-bleu text-principales-blanc">
        L'objectif de ce projet
      </h2>
      <p class="text-justify leading-relaxed">
        L'objectif de ce projet était d'offrir un moyen moderne de consulter tous les projets dans un seul
        endroit plutôt que d'aller chercher dans 12 PDF. Il y a eu bien sûr énormément de travail notamment
        au niveau de l'extraction, la préparation et le chargement de ces données dans la base. Si vous êtes
        intéressées comment j'ai fait cette extraction, je vous invite à consulter mon dépôt
        <a href="https://github.com/julien-data-analyst/Concours-i-nov-ETL" target="_blank" class="text-saphir-150 font-bold hover:text-principales-rouge transition-colors">github</a>
        concerné.
      </p>

      <h2 class="title-h2">L'avenir de ce projet</h2>
      <p class="text-justify leading-relaxed">
        Ce <a target="_blank" class="text-saphir-150 font-bold hover:text-principales-rouge transition-colors" href="https://github.com/julien-data-analyst/concours-inov-web-app">projet</a> sera maintenu et versionné afin de le rendre plus efficace au fur et à mesure que j'y
        travaillerais dessus. L'objectif étant d'avoir une maîtrise assez avancée sur mon stack
        Python/Vue.js/HTML/CSS/JS pour mon job de Data Analyst. Il y aura l'ajout de nouvelles fonctionnalités
        (API, IA, etc) que je travaillerais dans un cadre futur après que l'application soit assez mature et
        performante dans ses premières versions.
      </p>
    </div>
  </div>
</template>

<style scoped>
.font-arial {
  font-family: Arial, Helvetica, sans-serif;
}
.font-arial-bold {
  font-family: Arial, Helvetica, sans-serif;
  font-weight: bold;
}
h1, h2, h3 {
  font-family: Arial, Helvetica, sans-serif;
  font-weight: bold;
}
.title-h2 {
  font-family: Arial, Helvetica, sans-serif;
  font-weight: bold;
  color: #000091;
  font-size: 1.5rem;
}

/* HERO : une seule image en arrière-plan, fixe, sans animation */
.hero {
  position: relative;
  height: 320px;
  overflow: hidden;
  background-image: url('/concours-i-nov.png');
  background-repeat: no-repeat;
  background-size: contain;
  background-position: center;
  background-color: #ffffff;
}

.hero-overlay {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(255, 255, 255, 0.55);
}

.hero-title {
  font-family: Arial, Helvetica, sans-serif;
  font-weight: bold;
  color: #000091;
  text-align: center;
  max-width: 70%;
  padding: 1rem 1.5rem;
  font-size: 2rem;
  line-height: 1.3;
  text-shadow: 0 1px 4px rgba(255, 255, 255, 0.8);
}

@media (max-width: 640px) {
  .hero-title {
    font-size: 1.4rem;
    max-width: 90%;
  }
  .hero {
    height: 220px;
  }
}
</style>