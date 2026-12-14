# Projet d'application web pour la météo
**API de Openweathermap utilisée**

> **Note**: Projet réalisé avec le gestionnaire de paquets et de projets uv, pour lancer, si uv est installé, lancez **uv run projnsi** dans le dossier root, sinon il faut executer directement python (pas sur qu'il y ait python 3.14 sur les pc du lycee et que ca marche avec les version du lycee mais en meme temps quand j'ai bu que python sur ma session etait encore sur la version 3.7 c'est chaud)


_Pour acceder a site, rendez vous sur http://localhost:5000/home_

l'application web est initiée grâce au module **flask**, mêlé au module **requests** pour les requêtes web et le module **deepl** pour les requetes à l'API du site, ainsi que **dotenv** pour gerer les fichiers .env, d'autre modules sont utlisés mais il n'y a pas besoin de la installer eux
> **Note**: il faut donc aussi installer les modules _deepl_ et _dotenv_


Le serveur prend un formulaire venant de la page d'accueil, qui fait une requete
à l'API _https://api.openweathermap.org/data/2.5/weather_ avec un timemout de 10 seconces récoltant des informations concernant le vent, le coucher de soleil, la temperature, le ressentit, le serveur se sert aussi de l'icon en lien avec la météo trouvée à l'addresse _https://api.openweathermap.org/img/w/icon.png_

> **Note**: la page /home prend en charge les fois où le champ ville est vide pour eviter les crashs avec le tag required + une verification javascript (l'un fonctionne sans l'autre) et si la requête API échoue, l'utilisateur est renvoyé vers une page d'erreur affichant le code d'erreur ainsi que la message fourni par l'API (le message est traduit, tout comme les pages de resultat)

Il y a 3 fichier differents pour le /result, car traduire a chaque fois la page entiere etait chiant à mettre en place et tres gourmant pour l'API de traduction, il y a donc pour chaque langue supportée une version de result.html (result-FR, result-EN, result-DE)

> **Note**: en plus de mon explication ici plus ou moins compréhensible, j'ai documenté l'entiereté de code (Le python comme le javascript et meme un commentaire en css)





