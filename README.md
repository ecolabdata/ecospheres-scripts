# ecospheres-scripts

Collection de scripts pour manipuler les données d'Ecosphères sur data.gouv.fr.

## Installation

Ajouter la configuration en variable d'environnement :

```shell
export DATAGOUVFR_API_KEY=xxx
```

```shell
python3 -mvenv pyenv
source pyenv/bin/activate
pip install -r requirements.txt
pip install -e .
```

## Scripts

### Bouquets

#### Copy

Copie un bouquet d'un environnement à l'autre.

```shell
python ecospheres/bouquets.py copy itineraires-fraicheur [--source https://ecologie.data.gouv.fr] [--destination https://demo.ecologie.data.gouv.fr]
```

`source` et `destination` sont les URLs de sites déployés (ecologie prod et demo par défaut). La configuration est lue depuis le `/site-config.json` publié par chaque site, c'est-à-dire la configuration résolue réellement utilisée, et l'instance data.gouv.fr ciblée (`datagouvfr.base_url`) est affichée au chargement. On peut aussi passer directement l'URL d'un `site-config.json`.

`bouquet-backup.py` prend de la même façon une URL de site.


### Harvest

Helpers pour gérer une série de moissonneurs data.gouv.


#### Mise en place

Éditer `harvests.yaml` pour y configurer l'environnement, ou utiliser un ficher d'environnement séparé.

Dans le cas d'un fichier d'environnement séparé (`env.yaml` dans les exemples ci-dessous), le fichier doit uniquement contenir la section `api` de la config :

```yaml
api:
  url: https://demo.data.gouv.fr
  token: ...
```

#### Création des moissonneurs

Seuls les moissonneurs manquants sont créés.
Les moissonneurs existants ne sont pas modifiés.

```shell
python create-harvesters.py [--dry-run] harvests.yaml [env.yaml]
```

#### Suppression des jeux de données associés aux moissonneurs

*Script hacké un peu vite, à manipuler avec précaution.*

À exécuter avant de supprimer une organisation ou un de ses moissonneurs.

```shell
python delete-datasets.py [--dry-run] harvests.yaml [env.yaml]
```


### Metadata

*Temporary test script to apply XSL.*


### Migrations

#### Migration du schema des extras

Première étape : duplication des anciens extras vers les nouveaux.

```shell
python ecospheres/migrations/20240529_1_extras_schema.py migrate [--dry-run] [slug]
```

Deuxième étape : déploiement de la version utilisant les nouveaux extras.

Troisème étape : suppression des anciens extras.

```shell
python ecospheres/migrations/20240529_2_extras_schema.py migrate [--dry-run] [slug]
```
