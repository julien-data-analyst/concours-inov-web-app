<script setup>
</script>

<template>
    <nav class="navbar navbar-expand-lg text-uppercase">

        <h1 class="navbar-brand d-flex justify-content-center">
            <img src="/icone_gouv.png" width="100" height="50" alt="icone_gouvernement"/>
            <RouterLink to="/Home" class="link-body-emphasis link-offset-2 link-underline-opacity-0 link-underline-opacity-75-hover display-5 link-dark text-center">
                <strong>
                    Concours i-nov
                </strong>
            </RouterLink>
        </h1>
        <div class="collapse navbar-collapse">
            <ul class="navbar-nav display-6 ms-auto ">
                <li class="navbar-item mx-0 mx-lg-1">
                    <RouterLink to="/Home" class="nav-link link-body-emphasis link-offset-2  py-3 px-0 px-lg-3 rounded">Accueil</RouterLink>
                </li>
                <li class="navbar-item mx-0 mx-lg-1">
                    <RouterLink to="/Projects" class="nav-link link-body-emphasis link-offset-2 py-3 px-0 px-lg-3 rounded">Projets</RouterLink>
                </li>
                <li class="navbar-item mx-0 mx-lg-1">
                    <RouterLink to="/Dashboard" class="nav-link link-body-emphasis link-offset-2 py-3 px-0 px-lg-3 rounded">Dashboard</RouterLink>
                </li>
            </ul>
        </div>
    </nav>
</template>

<style scoped>
nav {
  background-image: linear-gradient(to right, white, rgb(245, 77, 77), rgb(94, 94, 246));
}
</style>