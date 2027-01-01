<p align="center">
  <a href="https://xulang.org/fr">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ripetap/website/main/brand/xu-profile-dark.svg">
      <img src="https://raw.githubusercontent.com/ripetap/website/main/brand/xu-profile-light.svg" alt="XU — L’ordre au cœur du système. La liberté à chaque ligne." width="100%">
    </picture>
  </a>
</p>

<h1 align="center">Le langage de programmation XU</h1>

<p align="center">
  <strong>L’ordre au cœur du système. La liberté à chaque ligne.</strong><br>
  Propriété inférée zéro GC sans annotations de durée de vie, coroutines M:N natives et AOT auto-hébergé — des noyaux bare-metal à l’IA et WebAssembly.
</p>

<p align="center">
  <a href="https://xulang.org/fr/playground"><strong>Essayer dans le navigateur</strong></a> &nbsp; · &nbsp;
  <a href="https://xulang.org/fr/docs/start">Lire le guide</a> &nbsp; · &nbsp;
  <a href="https://xulang.org/fr/download">Télécharger XU</a> &nbsp; · &nbsp;
  <a href="https://github.com/ripetap/xu">Code du compilateur</a>
</p>

<p align="center">
  <a href="README.md">English</a> / <a href="README.zh-CN.md">简体中文</a> / <a href="README.zh-TW.md">繁體中文</a> / <a href="README.ja.md">日本語</a> / <a href="README.ko.md">한국어</a> / <a href="README.es.md">Español</a> / <strong>Français</strong> / <a href="README.de.md">Deutsch</a> / <a href="README.ru.md">Русский</a> / <a href="README.pt-BR.md">Português</a>
</p>

## Un petit langage au flux limpide

XU réunit la propriété et l'emprunt vérifiés à la compilation avec des coroutines légères et des canaux typés. Il compile à l'avance (AOT) vers du code machine natif ou WebAssembly, avec une gestion déterministe de la durée de vie des ressources.

| Choix de conception | Ce que cela vous apporte |
| :--- | :--- |
| **Propriété sans GC** | Vérification des déplacements et emprunts à la compilation, durées de vie inférées et nettoyage déterministe des ressources. |
| **Concurrence intégrée** | Lancez une coroutine avec `xu` ; échangez des valeurs via des canaux `chan` typés. |
| **Flux de contrôle visible** | `<<` renvoie une valeur, `>>` lève une erreur et `>>> (err) { … }` la gère au point d'appel. |
| **Chaîne d'outils intégrée** | Compilez, exécutez, vérifiez, testez, formatez, générez la documentation et utilisez le serveur de langage via `xu`. |

## Lire un peu de XU

Deux travailleurs, un canal et un chemin d'erreur explicite :

```xu
@main
#errors

fn score(name string) int {
    if name.len == 0 { >> errors.new("empty name") }
    << name.len * 10
}

fn worker(name string, results chan int) {
    value := score(name) >>> (err) {
        results <- 0
        <<
    }
    results <- value
}

fn main() int {
    results := chan int{cap: 2}
    xu worker("hello", results)
    xu worker("world", results)
    println(<-results + <-results)
    << 0
}
```

Enregistrez sous `main.xu`, puis exécutez `xu run main.xu`. Le programme affiche `100`.

`#errors` importe un paquet. `xu worker(...)` démarre une coroutine. Les deux réceptions collectent les résultats ; si `score` échoue, `>>> (err) { … }` envoie une valeur de repli `0` et quitte ce travailleur.

## Commencer ici

Explorez le [bac à sable navigateur](https://xulang.org/fr/playground) sans rien installer, ou [téléchargez le SDK](https://xulang.org/fr/download) pour le développement local. Après installation :

```sh
xu --version
xu run main.xu
xu build main.xu -o hello
```

Poursuivez avec le [guide de démarrage](https://xulang.org/fr/docs/start), la [référence du langage](https://xulang.org/fr/docs/lang/syntax) ou les [exemples exécutables](https://github.com/ripetap/examples).

XU évolue activement dans la **série 0.x**. Consultez [Releases](https://github.com/ripetap/xu/releases) pour les SDK publiés et [statut et limitations](https://xulang.org/fr/docs/status) pour la couverture des plateformes et runtimes. Le [tableau de benchmarks](https://xulang.org/fr/benchmarks) consigne les charges mesurées, versions de compilateurs et sources vérifiées.

Utilisez [Rechercher l'API](https://xulang.org/api/) pour trouver un paquet ou sauter à une déclaration sur la page courante. Appuyez sur `/` hors d'un champ de saisie pour ouvrir la recherche ; les flèches et Entrée parcourent les résultats, Échap la ferme. Le répertoire d'API se replie sur mobile pour garder le contenu accessible. Les titres de déclaration sont des permaliens, et « Copy link » partage la page ou la déclaration courante.

L'index d'API offre des raccourcis de tâches courantes, des descriptions thématiques et une recherche directe parmi la bibliothèque standard, l'UI et les extensions. Les pages de paquets s'ouvrent sur un explorateur de déclarations : filtrez par nom, usage ou genre, puis accédez à la signature complète et à sa documentation. Les exemples sources associés restent repliés jusqu'à leur ouverture.

## Explorer l'écosystème

| Projet | Où aller |
| :--- | :--- |
| **Langage et compilateur** | [xu](https://github.com/ripetap/xu) — compilateur AOT auto-hébergé, bibliothèque standard et outils CLI. |
| **Apprendre en exécutant** | [examples](https://github.com/ripetap/examples) — bases du langage, concurrence, réseau, bases de données et exemples UI. |
| **Bibliothèques et intégrations** | [packages](https://github.com/ripetap/packages) — 55 paquets officiels couvrant bases de données, messagerie/RPC, protocoles AI/Agent/MCP/RAG et GPU multi-backend (`gpu`, `llm_metal`, `metal`, `cuda_native`, `vulkan_native`). |
| **Système d’exploitation** | [XUOS](https://os.xulang.org) — système d’exploitation à micro-noyau de capacités en 6 couches zéro GC (`--profile=freestanding`) sur 6 architectures (x86_64, AArch64, RISC-V 64, ESP32-P4, RISC-V 32, Cortex-M4), avec 11 démons sous PID-1 `XuHerald` et ponts ABI Linux/macOS/Windows. |
| **Moteur de conteneurs** | [XuBox](https://xubox.xulang.org) — moteur de conteneurs zéro GC en binaire unique, micro-VMM HVF/WHPX intégrée, signature PQ hybride `Ed25519 + ML-DSA-65`, orchestration déclarative `cluster.xun` et GUI native sans WebView. |
| **Moteur LLM local** | [xullm](https://xullm.xulang.org) — moteur autonome en pur Xu pour l’inférence LLM locale, le service HTTP, la quantification, le VLM multimodal, GBNF/Schema et le post-entraînement LoRA (CPU multi-cœur `mmap` + Metal `--gpu`, GGUF/SafeTensors, APIs OpenAI/Anthropic/Ollama). |
| **Moteur média et IA** | [xum](https://xum.xulang.org) — moteur AOT multimédia, passerelle live (RTMP/SRT/LL-HLS) et IA zéro GC orienté GPU avec conteneurs zero-copy, HDR10/VFX Metal, DSP audio broadcast et MCP 2.0 (173 outils). |
| **Moteur de jeu 2D/3D** | [Nexus Engine](https://nexus.xulang.org) — moteur de jeu 2D/3D en pur Xu (`#gpu` + `#window`, Meshlet VisBuffer, Clustered Forward 1024 lumières, physique XPBD, ECS parallèle, XuScript VM/AOT et éditeur natif). |
| **Navigateur et WebView** | [Horizon](https://horizon.xulang.org) — navigateur web et moteur WebView embarquable sans dépendance en pur Xu (13 paquets acycliques, HTML5/CSS4, VM bytecode ES2026, Wasm 2.0 + SIMD128, WebGL, desktop/XUOS/headless). |
| **Éditeur de code et texte** | [Forge](https://forge.xulang.org) — éditeur multiplateforme en pur Xu (MIT) avec Piece Table, coloration de 30 langages, UTF-8/GBK, Skin Studio (`.skin.xun`), Metal GPU/headless et backend XUOS Ring-3. |
| **Terminal & Shell** | [Prompt](https://prompt.xulang.org) — émulateur de terminal GPU/framebuffer multiplateforme en pur Xu (MIT) avec parseur DEC VT500 + SIMD, POSIX/ConPTY/XUOS PTY, réglages `#ui/widgets` et shell `xush` compatible POSIX. |
| **Explorateur de fichiers** | [Folio](https://folio.xulang.org) — explorateur de fichiers autonome en pur Xu (MIT) avec étiquettes, glisser-déposer, aperçu Quick Look et index de recherche trigramme `FolioIdx`. |
| **Boutique & ressources** | [Xu App Store & Assets](https://assets.xulang.org) — boutique d'applications Xu minimaliste avec polices partagées, thèmes, paramètres par défaut unifiés et ressources de marque (`xu-assets`). |
| **Notation de configuration** | [XUN](https://xun.xulang.org) — notation moderne sans guillemets (`.xun`, `application/xun`) avec types `!tag` explicites, indentation stricte à 2 espaces, zéro coercition implicite, 20 balises intégrées et 7 SDK officiels. |
| **Système de design** | [XUUI](https://ui.xulang.org) — standards UI officiels avec tokens sémantiques clair/sombre, 60 icônes SVG, 18 contrats de composants WCAG AA et liaisons `#ui/widgets`. |
| **Protocole fédéré post-quantique** | [Fatext](https://fatext.com) — protocole social E2EE fédéré et réseau P2P pour humains et agents IA (signatures de cercle `ristretto255`, `PQ-TreeKEM` hybride `X25519 + ML-KEM-768`, ancre de confiance statique sans JS et serveur domestique `fatext-cli` en binaire unique). |
| **Couche plateforme & GPU** | [xudl](https://github.com/ripetap/xudl) — extension de plateforme et couche d’incubation multiplateforme en pur Xu sans libSDL3 (fenêtres, surface framebuffer, audio, GPU/Vulkan/D3D12, manettes et dialogues système sur macOS/Linux/Windows/XUOS). |
| **Support éditeur et Homebrew** | [vscode-xu](https://github.com/ripetap/vscode-xu) · [homebrew-tap](https://github.com/ripetap/homebrew-tap) — coloration syntaxique et serveur de langage `xu-lsp` pour VS Code / Cursor, ainsi que les formules Homebrew officielles. |
| **Performances** | [bench](https://github.com/ripetap/bench) — charges inter-langages sur 6 plateformes OS × architecture et sources de benchmark reproductibles. |
| **Site web et documentation** | [website](https://github.com/ripetap/website) — [xulang.org](https://xulang.org/fr), [annuaire de l’écosystème](https://xulang.org/ecosystem/), documentation et playground WebAssembly. |

## Références et remerciements

Voir [REFERENCES.md](REFERENCES.md) pour la bibliographie complète de l’écosystème (articles académiques, spécifications et standards, auditée et mise à jour avant chaque version).

## Construire XU avec nous

Essayez un exemple, signalez un bogue du compilateur, améliorez la documentation ou contribuez une bibliothèque. Commencez par les [issues du compilateur](https://github.com/ripetap/xu/issues) ou les [issues du site web](https://github.com/ripetap/website/issues).

Lisez le [guide de contribution](CONTRIBUTING.md) et les [règles communes des dépôts](.github/REPOSITORY_RULES.md) avant de contribuer. Les mainteneurs peuvent suivre la [liste de contrôle des réglages GitHub](.github/GITHUB_SETTINGS.md).

[Site web](https://xulang.org/fr) · [GitHub](https://github.com/ripetap) · [X / @xulang_org](https://x.com/xulang_org) · [References](REFERENCES.md) · [Xu Commercial License 1.0](LICENSE)

---

<details>
<summary><strong>Travailler sur xulang.org</strong> — génération du site, playground et déploiement</summary>

Ce dépôt de profil héberge également les sources du site web officiel. Le site sélectionne le **SDK XU** publié désigné par `VERSION` ; les compilations de développement restent séparées.

### Compilation locale

Nécessite **Python 3.10+**, en utilisant uniquement la bibliothèque standard. Les compilations statiques et vérifications s'exécutent sans XU, Node.js ni dépôts voisins.

```sh
make build                       # Générer dist/ et vérifier les liens internes et ressources
make run                         # Aperçu sur http://127.0.0.1:8080
make run PORT=18080              # Aperçu sur un port personnalisé
make check                       # Lancer la suite de régression du site statique
make build BASE_PATH=/website # Compiler pour un sous-chemin de projet
make clean                       # Supprimer dist/ et build/playground/
```

| Chemin | Rôle |
| :--- | :--- |
| `content/{en,zh,...}/` | Documentation, tutoriels, articles de blog et contenu API. |
| `templates/` | Gabarits de pages, guides API et sélections d'exemples. |
| `www/` | Styles, scripts, polices, icônes et ressources statiques. |
| `playground/typed/` | Runtime WebAssembly navigateur écrit en XU. |
| `scripts/` | Générateur statique, génération d'API et validation de version. |
| `tests/` | Couverture de régression du site statique, du playground et des canaux. |
| `brand/` | Ressources de marque et charte d'identité visuelle. |

Les fichiers générés sont placés dans les répertoires ignorés `dist/` et `build/`. Les fragments de contenu déclarent leur titre via `<!--title: ...-->` et sont rendus en routes de répertoire comme `docs/start/index.html`.

### Métadonnées partagées du site

Les compteurs de paquets proviennent des inventaires générés `content/{en,zh}/api/index.html`. Le générateur vérifie que les deux inventaires correspondent et que leurs pages de paquets existent.

`templates/releases.json` alimente les notes de version, les entrées récentes de l'index du blog et les liens de version dans la barre latérale. La sélection manuelle de langue est stockée dans `localStorage` et un cookie `SameSite=Lax` valable un an, avec prise en charge de `?lang=...`. Le sitemap omet volontairement `lastmod` afin qu'une recompilation inchangée ne laisse pas entendre un contenu modifié.

### Contenu API et exemples

Les guides LLM reposent sur `templates/llms/*.md`, les exemples partagés, `VERSION` et `www/benchmarks.json`. Exécutez `python3 scripts/gen_llms.py` pour actualiser `www/llms*.txt`.

La rédaction manuelle vit dans `templates/api-guides/{en,zh}/` et les contrats par fonction dans `templates/api-contracts.json`. Exécutez les exemples locaux avec le compilateur natif correspondant :

```sh
python3 scripts/check-api-examples.py --xu /path/to/selected-sdk/bin/xu
```

Pour régénérer les déclarations et exemples :

```sh
make api XU_ROOT=/path/to/selected-sdk XU_PACKAGES_ROOT=/path/to/selected-sdk/packages \
  XU_EXAMPLES_ROOT=../examples XU_EXAMPLES_REF=FULL_EXAMPLES_COMMIT_SHA
```

Pour mettre à jour des projets ciblés sans toucher aux autres instantanés, répétez `--examples-project` :

```sh
python3 scripts/gen-api.py --src /path/to/selected-sdk/src --packages /path/to/selected-sdk/packages \
  --examples ../examples --examples-ref FULL_EXAMPLES_COMMIT_SHA \
  --examples-project examples/16_ui_webview/component_workshop \
  --examples-project examples/16_ui_webview/style_gallery
```

### Playground WebAssembly

Utilisez le SDK correspondant et Node.js 22+ pour compiler et optimiser le runtime XU en WebAssembly :

```sh
npm ci --ignore-scripts # Installer l'optimiseur WASM verrouillé
make wasm XU_ROOT=/path/to/released-sdk
make check-playground   # Vérifier l'exécution réelle WASM et les exemples sous Node.js
make check-chan         # Vérifier les exemples natifs de canaux avec XU
make build              # Intégrer le runtime dans dist/
```

Le playground s'exécute côté client dans le navigateur. La documentation et la page d'accueil ne préchargent pas WASM. La mémoire linéaire démarre à la taille émise par le SDK et peut croître jusqu'à 256 Mio. `build/playground/build.json` enregistre les tailles, empreintes, réglages de l'optimiseur et limites mémoire.

### Benchmarks et déploiement

Pour actualiser les benchmarks, téléchargez une exécution Actions complète sur six plateformes, puis lancez :

```sh
python3 scripts/import-benchmarks.py --artifacts DIR --bench-root PINNED_BENCH_CHECKOUT --commit FULL_SHA --run-id ID --date YYYY-MM-DD
python3 scripts/sync_all_benches.py --bench-root PINNED_BENCH_CHECKOUT
python3 scripts/gen-benchmarks.py
python3 scripts/gen_llms.py
```

La version dans `VERSION` pilote les téléchargements, la référence API et le runtime navigateur. Le workflow Cloudflare Pages vérifie le SHA-256 du SDK publié, teste sa sortie, déploie en production sur `main` et en prévisualisation sur `dev`.

</details>

### API et exemples UI

Le [guide UI anglais](content/en/docs/ui.html) et le [guide chinois](content/zh/docs/ui.html) documentent le SDK officiel Xu sélectionné dans `VERSION`. Les huit paquets — `ui`, `ui/draw`, `ui/layout`, `ui/chart`, `ui/phone`, `ui/widgets`, `ui/webview` et `ui/font` — figurent dans la navigation API publiée.

Pour une future API non publiée, le générateur prend en charge un aperçu de développement sans modifier la version sélectionnée :

```sh
python3 scripts/gen-api.py --src /path/to/development-sdk/src --preview --package ui
make build
make check
```

Le playground navigateur inclut une [galerie de contrôles en trois pages](https://xulang.org/fr/playground?example=ui-gallery) exécutant la logique Xu desktop partagée en WASM sur Canvas. Voir le [guide de compilation UI navigateur](playground/README.md) pour la synchronisation des sources, les API supportées, les raccourcis clavier et les limites de relecture.

La documentation Widgets suit **API → UI → Widgets → composant**, avec 46 pages de composants interactifs dont les sources résident dans `playground/examples/widget-*.xu` et sont publiées par `python3 scripts/gen-widget-examples.py`.

Le [guide UI navigateur](https://xulang.org/fr/docs/ui/#browser-playground) détaille les candidats ComboBox, les cases MultiSelect, les préférences Popover et la gestion du focus Modal.
