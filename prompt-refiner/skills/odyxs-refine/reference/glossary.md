# Glossary: casual French to professional English

Use this to swap the user's casual or franglais wording for the exact professional term, so the rewritten prompt is precise.
Keep the user's intent unchanged: replace words, never add features, options or requirements the user did not ask for.
If a casual phrase could map to several terms, pick the closest one, or keep the user's wording and add the term in parentheses.

## Layout

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| la grille | CSS Grid | Two-dimensional layout system of rows and columns |
| mettre les trucs en ligne / en colonne | Flexbox | One-dimensional layout that distributes items along a row or column |
| l'espace entre les blocs | gutter / gap | Fixed spacing between columns, rows or items |
| le conteneur centré | container | Wrapper that centers and constrains the content width |
| largeur max du contenu | max-width | Upper limit on an element's width |
| les marges, les espaces vides | whitespace (negative space) | Empty space that gives content room to breathe |
| l'espace à l'intérieur du bloc | padding | Space between an element's content and its border |
| l'espace autour du bloc | margin | Space outside an element's border |
| aligner au centre | center alignment | Placing content on the central axis, horizontally or vertically |
| aligner à gauche / à droite | left / right alignment | Text or items flush to one edge |
| ce qu'on voit sans scroller | above the fold | Content visible before the user scrolls |
| le menu qui reste collé | sticky positioning | Element that sticks to an edge once scrolled to it |
| le truc fixé à l'écran | fixed positioning | Element anchored to the viewport regardless of scroll |
| passer devant / derrière | z-index (stacking order) | Controls which overlapping element is drawn on top |
| la grande bannière du haut | hero section | Large intro block at the top of a page with headline and CTA |
| la grille avec des cases de tailles différentes | bento grid | Grid of tiles of varied sizes, like a bento box |
| le rythme entre les sections | section rhythm (vertical rhythm) | Consistent spacing cadence between page sections |
| les colonnes qui s'adaptent | auto-fit / auto-fill grid | Grid that creates as many columns as fit the width |
| l'ordre d'importance visuelle | visual hierarchy | Arrangement that guides the eye to what matters first |
| le pied de page | footer | Bottom region with links, legal info and secondary navigation |
| la colonne à côté du contenu | sidebar | Secondary column next to the main content |
| les éléments qui se chevauchent | overlap / layering | Elements deliberately stacked over each other |
| l'image qui remplit tout le fond | full-bleed | Content that extends edge to edge, ignoring the container |
| le ratio de l'image | aspect ratio | Proportion between width and height |

## Typography

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| la police | typeface (font family) | The design family of letterforms, such as Inter or Geist |
| le fichier de police | font | A specific file or style of a typeface, such as Inter Bold 16px |
| gras, fin, épais | font weight | Thickness of strokes, from 100 (thin) to 900 (black) |
| l'espace entre les lettres | letter-spacing (tracking) | Uniform spacing applied across a run of letters |
| l'espace entre deux lettres précises | kerning | Spacing adjusted between a specific pair of letters |
| l'interligne | line-height (leading) | Vertical distance between lines of text |
| la taille du texte | font size | Height scale of the type, usually in rem or px |
| l'échelle des tailles de texte | type scale | Set of harmonious sizes derived from a ratio |
| les gros titres | display type | Large expressive type used for headlines |
| le texte courant | body text | Default readable type for paragraphs |
| le texte qui grossit avec l'écran | fluid typography with clamp() | Font size that scales smoothly between a min and a max |
| le mot tout seul à la fin | orphan / widow | A lone word or line stranded at the end or start of a block |
| équilibrer les retours à la ligne | text-wrap: balance | CSS that evens out line lengths in headings |
| couper le texte avec des points de suspension | truncation (text-overflow: ellipsis) | Cutting overflowing text and ending with an ellipsis |
| couper après 2 lignes | line clamp | Limit text to a set number of lines, then truncate |
| mettre en majuscules | uppercase (text-transform) | Render text in capital letters without changing the source |
| petites majuscules | small caps | Capitals drawn at lowercase height |
| le texte en italique | italic / oblique | Slanted letterforms, true italic or synthetic oblique |
| la longueur des lignes | measure (line length) | Characters per line, ideally 45 to 75 for reading |
| la police variable | variable font | One font file with adjustable axes such as weight and width |
| la police avec des empattements | serif | Typeface with small strokes at letter ends |
| la police sans empattements | sans-serif | Typeface without those end strokes |
| la police à chasse fixe | monospace | Typeface where every character has the same width |
| le texte justifié | justified text | Text aligned to both edges with adjusted word spacing |
| la césure automatique | hyphenation | Breaking long words with hyphens at line ends |
| le texte qui clignote au chargement de la police | FOUT / font-display: swap | Fallback font shown, then swapped when the web font loads |

## Color and visual effects

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| les couleurs du site | color palette | The defined set of colors used across the design |
| les variables de couleurs | design tokens | Named reusable values for color, spacing, type and more |
| la couleur principale | primary color (brand color) | Dominant color that identifies the brand |
| la couleur d'accent | accent color | Highlight color used sparingly for emphasis |
| les gris neutres | neutral palette | Greys and near-greys used for text and surfaces |
| le contraste entre texte et fond | contrast ratio | Luminance ratio between foreground and background |
| le dégradé | gradient | Smooth blend between two or more colors |
| le dégradé en rond / en cône | radial / conic gradient | Gradient spreading from a point or rotating around it |
| l'effet verre | glassmorphism | Translucent frosted-glass surfaces over a blurred background |
| flou derrière | backdrop blur (backdrop-filter) | Blurs whatever is behind a translucent element |
| le grain, l'effet bruit | grain / noise texture | Fine random texture overlay that adds tactile depth |
| la lueur | glow | Soft light halo around an element |
| l'ombre | box-shadow (drop shadow) | Shadow cast by an element to suggest depth |
| les niveaux d'ombre | shadow elevation | Scale of shadows that signals how high a surface floats |
| le mode sombre | dark mode | Alternate dark color scheme for low-light use |
| le thème clair / sombre | light / dark theme | Switchable color schemes applied through tokens |
| la transparence | opacity / alpha | Degree of see-through, from 0 to 1 |
| le fond qui se mélange | blend mode (mix-blend-mode) | How layers combine their colors, such as multiply or screen |
| les bords arrondis | border-radius | Rounded corners on an element |
| le contour | border / outline | Line around an element, outline sits outside the box |
| le filtre sur l'image | CSS filter | Effects such as blur, brightness or grayscale on an element |
| le coin sombre de l'image | vignette | Darkening toward the edges of a frame |
| le flou d'arrière-plan sur une photo | depth of field | Focal blur that separates subject from background |
| la couleur qui change selon la saturation | saturation | Intensity or purity of a color |
| clair ou foncé | lightness (luminance) | How bright or dark a color is |
| la teinte | hue | Position of a color on the color wheel |
| les couleurs qui vont bien ensemble | color harmony | Combinations such as complementary or analogous colors |
| la couleur au-dessus d'une image pour la foncer | overlay (scrim) | Semi-transparent layer that improves text legibility on images |

## Motion

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| l'animation qui ralentit à la fin | ease-out | Easing that starts fast and decelerates to rest |
| l'animation qui démarre doucement | ease-in | Easing that starts slow and accelerates |
| la courbe de l'animation | easing curve (cubic-bezier) | Function describing speed over the course of an animation |
| l'effet ressort, rebond | spring animation | Physics-based motion with stiffness, damping and overshoot |
| la vitesse de l'animation | duration | Length of time an animation takes |
| le délai avant de démarrer | delay | Wait before an animation begins |
| les éléments qui apparaissent l'un après l'autre | stagger | Offset start times so items animate in sequence |
| ça s'anime quand on scrolle | scroll-triggered animation | Animation fired when an element enters the viewport |
| le truc qui bouge quand on scroll | scroll-linked animation | Animation whose progress is tied to scroll position |
| l'effet de profondeur au scroll | parallax | Layers moving at different speeds to simulate depth |
| la transition entre deux pages | page transition | Animated change between routes or views |
| les petites animations sur les boutons | micro-interaction | Small, focused feedback animation on a single action |
| quand on passe la souris dessus | hover state | Appearance of an element while the pointer is over it |
| le bouton qui fait pop | scale-up with spring (pop effect) | Quick overshooting scale on appear or press |
| l'apparition en fondu | fade-in | Opacity animating from 0 to 1 |
| l'apparition qui glisse | slide-in / reveal animation | Element moves into place while appearing |
| le texte qui défile en boucle | marquee (ticker) | Continuously scrolling horizontal strip of content |
| les étapes de l'animation | keyframes | Defined states between which the animation interpolates |
| l'animation en boucle | infinite loop (animation-iteration-count) | Animation that repeats without ending |
| l'animation qui joue une fois | one-shot animation | Plays a single time then stops |
| le chargement animé | loading animation (spinner) | Motion that shows work is in progress |
| l'effet de typing | typewriter effect | Text revealed one character at a time |
| le compteur qui monte | count-up animation | Number animating from a start value to a target |
| l'animation fluide à 60 images | 60 fps (frame rate) | Smooth motion at sixty frames per second |
| l'animation qui saccade | jank (dropped frames) | Stutter caused by frames missing their budget |
| animer sans faire laguer | GPU-accelerated transform | Animating transform and opacity to avoid layout work |
| ceux qui n'aiment pas les animations | prefers-reduced-motion | Media query respecting the user's reduced-motion setting |
| le morphing d'une forme à une autre | morph / shared element transition | One element transforming into another across states |
| la caméra qui suit | tracking shot / camera follow | Film term, used for a view that moves with the subject |

## Components

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| le menu en haut | navbar (navigation bar) | Top bar holding the main site links |
| le menu en haut qui reste | sticky header | Navbar that stays visible while scrolling |
| le menu hamburger | hamburger menu | Three-line icon that toggles a collapsed menu |
| le gros bouton d'action | CTA (call to action) | Prominent button that prompts the key action |
| le bouton principal / secondaire | primary / secondary button | Button variants ranked by emphasis |
| la carte | card | Contained block grouping related content |
| la fenêtre qui s'ouvre par-dessus | modal (dialog) | Overlay window that blocks the page until dismissed |
| le panneau qui glisse sur le côté | drawer (side sheet) | Panel sliding in from an edge |
| la petite notif qui apparaît | toast (snackbar) | Brief non-blocking message that auto-dismisses |
| la bulle d'info au survol | tooltip | Small hint shown on hover or focus |
| la bulle qui s'ouvre au clic | popover | Floating panel anchored to a trigger |
| les sections qui se déplient | accordion | Stacked panels that expand and collapse |
| les onglets | tabs | Switch between views within the same area |
| le carrousel d'images | carousel (slider) | Horizontally cycling set of items |
| le placeholder gris pendant le chargement | skeleton loader | Gray placeholder shapes mimicking content while loading |
| l'écran quand il n'y a rien | empty state | Designed view shown when there is no data |
| les erreurs sous les champs | form validation | Checking input and showing errors beside fields |
| la petite pastille | badge | Small label or count attached to an element |
| le petit tag arrondi | pill (chip) | Fully rounded compact label or filter |
| l'interrupteur | toggle (switch) | Control for turning a setting on or off |
| le menu déroulant | dropdown (select) | List of options revealed from a trigger |
| la barre de progression | progress bar | Visual indicator of completion |
| le fil d'Ariane | breadcrumb | Trail showing the user's location in the hierarchy |
| la pagination | pagination | Splitting content into numbered pages |
| le défilement infini | infinite scroll | Loading more content as the user nears the end |
| la barre de recherche | search input (combobox) | Field with query entry and often suggestions |
| le bandeau cookies | cookie banner (consent banner) | Notice asking consent for tracking |
| l'avatar rond | avatar | Round image or initials representing a user |

## Responsive

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| responsiv / adaptatif | responsive design | Layout that adapts to any screen size |
| les points de rupture | breakpoints | Widths at which the layout changes |
| d'abord pour mobile | mobile-first | Write base styles for phones, enhance for larger screens |
| la mise en page fluide | fluid layout | Sizing in relative units so layout flows with the width |
| les composants qui s'adaptent à leur conteneur | container queries | Styles that respond to the parent's size, not the viewport |
| les règles selon la taille d'écran | media queries | CSS conditions based on viewport or device traits |
| la zone où on tape avec le doigt | touch target | Tappable area, at least 44 by 44 px recommended |
| la taille de l'écran | viewport | The visible area of the browser window |
| la hauteur de l'écran | viewport height (vh / dvh) | Unit relative to viewport height, dvh adjusts to mobile bars |
| la largeur de l'écran | viewport width (vw) | Unit relative to viewport width |
| l'encoche du téléphone | safe area insets | Regions to avoid under notches and home indicators |
| la balise pour le mobile | meta viewport tag | HTML tag that sets mobile scaling |
| les images qui changent selon l'écran | responsive images (srcset) | Serving different image sizes per device |
| l'image nette sur écran retina | high-DPI (2x) asset | Image with doubled pixel density |
| le tel en paysage | landscape orientation | Device held with the wide side horizontal |
| le tel en portrait | portrait orientation | Device held with the tall side vertical |
| tout passe en une colonne sur mobile | stacking (single-column collapse) | Multi-column layout turning into vertical flow |
| ça déborde sur le côté | horizontal overflow | Content wider than the viewport causing sideways scroll |
| pas de scroll horizontal | overflow-x: hidden (no horizontal scroll) | Prevent sideways scrolling, ideally by fixing the cause |
| le menu qui change sur mobile | adaptive navigation | Nav pattern that swaps form by breakpoint |
| la taille qui s'ajuste toute seule | clamp() sizing | Value that scales between a min and a max |
| tablette | tablet breakpoint | Mid-range width, roughly 768 to 1024 px |
| le grand écran | desktop / wide breakpoint | Large layouts, roughly 1280 px and above |
| les pixels de l'écran | CSS pixel / device pixel ratio | Logical pixel versus physical pixels on the device |

## Accessibility

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| accessible aux handicapés | accessibility (a11y) | Usable by people with disabilities |
| la norme d'accessibilité | WCAG 2.2 AA | Web Content Accessibility Guidelines at level AA |
| le HTML propre | semantic HTML | Using elements by meaning, such as nav, main, button |
| les attributs pour les lecteurs d'écran | ARIA attributes | Roles and properties that expose meaning to assistive tech |
| le contour quand on clique | focus state (focus ring) | Visible indicator of the focused element |
| naviguer au clavier | keyboard navigation | Operating the whole interface without a mouse |
| l'ordre de tabulation | tab order | Sequence in which Tab moves focus |
| la description de l'image | alt text | Text alternative for an image |
| les lecteurs d'écran | screen reader | Software that reads the interface aloud |
| le contraste suffisant | sufficient color contrast | At least 4.5 to 1 for normal text under AA |
| pour ceux qui n'aiment pas les animations | reduced motion support | Honoring prefers-reduced-motion by toning down animation |
| le lien pour sauter le menu | skip link | First link letting keyboard users jump to main content |
| les titres bien hiérarchisés | heading hierarchy | Logical h1 to h6 outline of the page |
| le texte caché pour les lecteurs d'écran | visually hidden text (sr-only) | Text present for assistive tech but not shown |
| le piège de focus dans la modale | focus trap | Keeping focus inside an open dialog |
| rendre le focus à l'ouverture | focus management | Moving and restoring focus on UI changes |
| annoncer un changement | live region (aria-live) | Area whose updates screen readers announce |
| les labels des champs | form labels | Text programmatically tied to an input |
| le texte du lien explicite | descriptive link text | Link wording that makes sense out of context |
| les sous-titres de la vidéo | captions | Text synchronized with video audio |
| la langue de la page | lang attribute | Declares the page language for assistive tech |
| ne pas dépendre de la couleur seule | non-color cues | Conveying state with icons or text, not only color |
| zoomer jusqu'à 200% | text resize and zoom support | Content stays usable when enlarged |
| taille des zones cliquables | target size | Minimum size of interactive controls |

## Coding and dev workflow

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| nettoyer le code | refactor | Restructure code without changing behavior |
| ça marchait avant et plus maintenant | regression | A previously working behavior that broke |
| le cas bizarre | edge case | Unusual input or condition at the limits |
| les types | type safety (TypeScript types) | Compile-time guarantees about data shapes |
| comment l'app retient les données | state management | How application state is stored and updated |
| l'état local du composant | local state | State owned by a single component |
| la route du back | API endpoint | URL where the server exposes an operation |
| la requête vers le serveur | HTTP request (fetch) | Call from the client to a server |
| les clés secrètes | environment variables | Config and secrets injected at runtime, kept out of code |
| le fichier de config des secrets | .env file | Local file holding environment variables |
| le nettoyeur de code | linter (ESLint) | Tool that flags code problems and style issues |
| le formateur automatique | formatter (Prettier) | Tool that enforces consistent code layout |
| tester une petite fonction | unit test | Test of one piece of logic in isolation |
| tester le parcours complet | end-to-end (e2e) test | Test driving the real app like a user |
| tester que les morceaux marchent ensemble | integration test | Test of several modules working together |
| mettre en ligne | deploy | Release a build to a live environment |
| revenir à la version d'avant | rollback | Restore the previous working release |
| l'environnement de test | staging | Pre-production environment mirroring production |
| la prod | production | The live environment real users see |
| le build | build (bundle) | Compiled, optimized output of the source |
| la branche | branch (git) | Parallel line of commits for isolated work |
| fusionner | merge | Combine one branch's changes into another |
| la demande de fusion | pull request (PR) | Proposal to merge changes, with review |
| le conflit de code | merge conflict | Overlapping edits git cannot combine automatically |
| le bug qui revient par moments | flaky behavior (race condition) | Nondeterministic failure, often timing related |
| les logs | logging | Recorded runtime messages for diagnosis |
| déboguer | debug | Find and fix the cause of faulty behavior |
| la dépendance | dependency | External package the project relies on |
| le cache | caching | Storing results to avoid recomputation or refetching |
| la perf | performance optimization | Reducing load time, memory or CPU use |
| optimiser le chargement | lazy loading | Deferring loading until the resource is needed |
| valider les entrées | input validation | Checking user data before trusting it |
| la sécurité des mots de passe | authentication (auth) | Verifying who the user is |
| les droits d'accès | authorization (permissions) | Deciding what an authenticated user may do |

## Backend and APIs

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| le truc qui envoie les données au serveur | POST request | HTTP method that sends data to the server to create something |
| le truc qui récupère les données | GET request | HTTP method that reads data without changing it |
| le truc qui modifie une donnée existante | PUT / PATCH request | HTTP method that replaces or partially updates a resource |
| le truc qui supprime une donnée | DELETE request | HTTP method that removes a resource |
| l'API qui suit les règles classiques | REST API | API that exposes resources through URLs and standard HTTP methods |
| l'API où on demande exactement ce qu'on veut | GraphQL | Query language where the client specifies the exact fields it needs |
| le code de réponse (200, 404, 500) | HTTP status code | Number that tells whether a request succeeded or failed and why |
| le format des données échangées | JSON payload | Structured body of data sent in a request or response |
| l'intermédiaire entre le front et la base | middleware | Code that runs between the request and the final handler |
| le truc qui limite le nombre d'appels | rate limiting | Capping how many requests a client can make in a time window |
| le truc qui prévient quand un événement arrive | webhook | HTTP callback the server sends to a URL when an event happens |
| le serveur qui envoie en direct | WebSockets (server-sent events) | Persistent connection for real-time server-to-client updates |
| l'ancienne version de l'API | API versioning | Keeping old and new API contracts side by side with a version tag |
| les règles autorisées pour appeler l'API depuis un autre site | CORS | Browser policy that controls cross-origin requests |
| la file d'attente des tâches | job queue (message queue) | Buffer that lets work be processed asynchronously by workers |
| le truc qui tourne tout seul à heure fixe | cron job (scheduled task) | Task that runs automatically on a recurring schedule |
| le serveur sans serveur | serverless function | Code run on demand by a cloud provider, with no server to manage |

## Databases and data

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| la base de données avec des tableaux | relational database (SQL) | Data stored in tables with rows, columns and relations |
| la base sans tableaux | NoSQL database | Non-relational store, such as documents or key-value pairs |
| la structure de la base | schema | Definition of tables, fields and their types |
| changer la structure de la base | migration | Versioned script that evolves the database schema |
| la clé unique d'une ligne | primary key | Column that uniquely identifies each row |
| le lien entre deux tables | foreign key | Column that references a row in another table |
| relier deux tables dans une requête | join | Query that combines rows from several tables |
| accélérer les recherches | index | Structure that speeds up lookups on a column |
| plein de requêtes pour rien | N+1 query problem | One query per item instead of a single batched query |
| faire plusieurs modifs d'un coup ou rien du tout | transaction | Group of operations that all succeed or all roll back |
| les règles pour que la base reste cohérente | constraints (unique, not null) | Rules the database enforces on stored data |
| remplir la base avec des données de départ | seeding | Loading initial or sample data into a database |
| faire une copie de la base | backup / dump | Saved copy of the database to restore later |
| supprimer sans vraiment supprimer | soft delete | Marking a row as deleted instead of removing it |
| l'outil qui parle à la base à ma place | ORM | Library that maps database tables to code objects |
| charger les données par morceaux | batching (bulk insert) | Processing many records in one operation |
| nettoyer les données | data cleaning (normalization) | Fixing inconsistencies and standardizing values |
| le fichier tableur de données | CSV file | Plain-text table with values separated by commas |

## DevOps, CI/CD and cloud

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| le truc qui teste et déploie automatiquement | CI/CD pipeline | Automated flow that builds, tests and releases code |
| les tests qui tournent à chaque push | continuous integration (CI) | Automatically building and testing every change |
| le deploy automatique | continuous deployment (CD) | Automatically releasing every validated change |
| le conteneur | Docker container | Packaged app with its dependencies, isolated from the host |
| le fichier qui décrit le conteneur | Dockerfile | Recipe of instructions used to build a container image |
| lancer plusieurs conteneurs ensemble | Docker Compose | Tool that defines and runs multi-container setups |
| le truc qui gère plein de conteneurs | Kubernetes (orchestration) | System that schedules and scales containers across machines |
| décrire l'infra en code | infrastructure as code (IaC) | Managing servers and cloud resources through versioned files |
| le serveur dans le cloud | cloud instance (VM) | Virtual machine rented from a cloud provider |
| le stockage de fichiers dans le cloud | object storage (S3 bucket) | Cloud storage for files addressed by key |
| le nom de domaine | domain name (DNS) | Readable address mapped to a server by the DNS system |
| le cadenas https | SSL/TLS certificate | Certificate that enables encrypted HTTPS connections |
| le truc qui répartit le trafic | load balancer | Distributes incoming requests across several servers |
| agrandir automatiquement le serveur | autoscaling | Adding or removing capacity based on load |
| le déploiement sans coupure | zero-downtime deployment | Releasing a new version without interrupting service |
| activer une fonction pour certains users seulement | feature flag | Switch that turns a feature on or off without redeploying |
| surveiller que le site tourne | monitoring (uptime check) | Continuously checking health and availability |
| l'alerte quand ça plante | alerting | Automatic notification when a metric crosses a threshold |

## Security and authentication

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| se connecter avec Google | OAuth / social login | Delegated sign-in through a third-party identity provider |
| le jeton de connexion | JWT (access token) | Signed token proving the identity of a logged-in user |
| rester connecté | session / refresh token | Mechanism that keeps a user signed in over time |
| chiffrer les mots de passe | password hashing (bcrypt) | One-way transformation so real passwords are never stored |
| le code reçu par SMS | two-factor authentication (2FA) | Second proof of identity beyond the password |
| les rôles admin et user | role-based access control (RBAC) | Permissions assigned according to a user's role |
| la faille où on injecte du code dans le champ | SQL injection | Attack that slips malicious SQL into an input |
| la faille où on injecte du script dans la page | XSS (cross-site scripting) | Attack that runs malicious JavaScript in other users' browsers |
| la faille où un site fait agir l'utilisateur à son insu | CSRF | Attack that tricks a logged-in user into sending unwanted requests |
| nettoyer ce que l'utilisateur écrit | sanitization (escaping) | Neutralizing dangerous characters in user input |
| chiffrer les données | encryption (at rest / in transit) | Encoding data so only authorized parties can read it |
| la clé API qui ne doit pas fuiter | secret management | Storing credentials securely, never in the repository |
| bloquer après trop d'essais de mot de passe | brute-force protection | Limiting repeated login attempts to stop guessing attacks |
| les en-têtes de sécurité | security headers (CSP, HSTS) | HTTP headers that harden the browser against attacks |
| la règle de sécurité sur les lignes de la base | row-level security (RLS) | Database policy that limits which rows each user can access |
| vérifier les failles des librairies | dependency audit (vulnerability scan) | Checking packages for known security issues |
| donner le minimum de droits | principle of least privilege | Granting only the permissions strictly needed |
| garder une trace de qui a fait quoi | audit log | Tamper-resistant record of sensitive actions |

## Testing and quality

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| faire semblant d'appeler le serveur | mock | Fake stand-in for a dependency used during a test |
| les fausses données pour les tests | fixture (test data) | Fixed data set that gives tests a known starting state |
| le test qui vérifie que rien n'a cassé | regression test | Test that guards against a previously fixed bug returning |
| le test rapide pour voir si ça démarre | smoke test | Minimal check that the main features work at all |
| combien de code est testé | code coverage | Percentage of code executed by the test suite |
| écrire le test avant le code | test-driven development (TDD) | Writing a failing test first, then the code that passes it |
| le test qui compare à une capture | snapshot test | Test that compares output to a stored reference |
| le test qui regarde si l'écran a changé | visual regression test | Comparing screenshots to detect unwanted UI changes |
| le test qui clique comme un humain | browser automation (Playwright) | Scripted control of a real browser for UI tests |
| le test qui échoue parfois sans raison | flaky test | Test that passes and fails inconsistently on the same code |
| les cas de test | test case | One scenario with inputs and an expected result |
| ce qu'on attend comme résultat | assertion | Statement a test checks to be true |
| tester avec des valeurs au hasard | fuzzing (property-based testing) | Testing with generated inputs to find unexpected failures |
| la relecture du code par un collègue | code review | Peer inspection of a change before it is merged |
| tester la charge | load test | Simulating many users to measure behavior under stress |
| les critères pour dire que c'est fini | acceptance criteria | Conditions a feature must meet to be considered done |
| un faux serveur pour tester | stub (test double) | Simplified replacement returning canned responses |

## Performance and reliability

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| le temps que ça met à répondre | latency | Delay between a request and its response |
| combien de requêtes ça supporte | throughput | Number of requests handled per unit of time |
| le site qui met du temps à s'afficher | page load time (Core Web Vitals) | User-centered metrics such as LCP, CLS and INP |
| le truc qui met les fichiers près des users | CDN | Network that serves static files from locations near users |
| réduire la taille des fichiers | minification / compression | Shrinking assets to cut transfer size |
| compresser les images | image optimization (WebP, AVIF) | Serving smaller modern image formats |
| charger plus tard ce qui sert pas tout de suite | code splitting | Splitting the bundle so code loads on demand |
| éviter de refaire les mêmes appels | memoization | Caching a function result for identical inputs |
| ne pas appeler à chaque frappe | debounce | Delaying an action until input has paused |
| limiter la fréquence d'un événement | throttle | Capping how often a handler may run |
| la fuite de mémoire | memory leak | Memory that is never released and keeps growing |
| le goulot d'étranglement | bottleneck | The slowest part that limits overall speed |
| mesurer où ça rame | profiling | Measuring where time and memory are spent |
| ça doit tenir si beaucoup d'utilisateurs | scalability | Ability to handle growth in load |
| le site doit rester en ligne | high availability | Design that keeps service running despite failures |
| réessayer si ça échoue | retry with backoff | Repeating a failed call with growing delays |
| l'appel qui attend trop longtemps | timeout | Limit after which a pending operation is abandoned |
| l'appli qui continue en mode dégradé | graceful degradation | Keeping core features working when parts fail |

## Git and version control

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| sauvegarder mes changements | commit | Snapshot of changes recorded in the history |
| le message du commit | commit message | Short description of what a commit changes |
| récupérer les changements des autres | git pull (fetch) | Downloading remote changes, pull also merges them |
| cloner le projet | git clone | Copying a remote repository to the local machine |
| mettre de côté mes modifs | git stash | Temporarily shelving uncommitted changes |
| annuler le dernier commit | git revert / reset | Undoing a commit, revert adds a new one and reset rewinds |
| refaire l'historique proprement | git rebase | Replaying commits on top of another base for a linear history |
| écraser plusieurs commits en un | squash | Combining several commits into one |
| piocher un commit d'une autre branche | cherry-pick | Applying one specific commit onto the current branch |
| le dépôt | repository (repo) | Project storage holding the files and full history |
| le dépôt principal sur GitHub | remote (origin) | The shared copy of the repository on a server |
| la branche principale | main branch (trunk) | Default branch that holds the stable code |
| les fichiers qu'on ne veut pas suivre | .gitignore | File listing paths git should not track |
| le point de version | tag (release) | Named marker on a commit, such as v1.2.0 |
| voir qui a modifié une ligne | git blame | Showing the last author of each line |
| voir ce qui a changé | git diff | Comparing two versions of the code |
| l'historique des changements | commit history (git log) | Chronological list of past commits |
| les petites branches de fonctionnalité | feature branch | Short-lived branch for one piece of work |
| le fork du projet de quelqu'un d'autre | fork | Personal copy of another repository on the hosting platform |

## False friends and register

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| actuellement | currently | At this moment; not "actually", which means "in fact" |
| eventuellement | possibly / if needed | Optionally; not "eventually", which means "in the end" |
| demander | ask / request | To ask for something; not "demand", which is forceful |
| la librairie | library | Reusable code package; "librairie" in French is a bookshop |
| le delai | deadline / time limit | Allowed time for something; not "delay", which is lateness |
| le controle | check / validation (or UI control) | Verification of a value, or a widget such as a slider |
| une donnee sensible | sensitive data | Private or confidential data; not "sensible" (reasonable) |
| un champ unique | single field / unique field | One field only, or a field whose values must not repeat, by context |
| ca ne supporte pas | does not support / cannot handle | Fails to handle a case; not "tolerate" |
| definir une valeur | define / set a value | Declare or assign a value |
| fais-moi un bouton | Add a button | Plain imperative for a build request, not "Could you please make me..." |
| vire le truc | Remove it | Imperative for delete, with the target named |
| regarde pourquoi ca plante | Investigate why it crashes | Imperative for a read-only diagnosis |

## Mobile apps

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| l'appli sur telephone | mobile app (iOS and Android) | Application installed on a phone |
| le menu en bas | bottom tab bar | Primary navigation fixed at the bottom of the screen |
| glisser pour rafraichir | pull-to-refresh | Dragging a list down to reload it |
| glisser sur le cote | swipe gesture | Horizontal finger movement that triggers an action |
| la vibration au clic | haptic feedback | Small vibration confirming a touch |
| la notif | push notification | Message sent to the device by the server |
| l'ecran de lancement | splash screen | Screen shown while the app starts |
| ca marche sans internet | offline mode | App stays usable without a network connection |
| l'autorisation de la camera | runtime permission | Access the user grants the app while it runs |
| ouvrir l'appli depuis un lien | deep link | Link that opens a specific screen inside the app |
| la zone sous l'encoche | safe area insets | Screen margins that avoid the notch and system bars |
| mettre sur le store | app store release | Publishing a build on the App Store or Google Play |
| connexion avec l'empreinte | biometric authentication | Sign-in with fingerprint or face recognition |
| garder l'ecran allume | keep-awake (screen wake lock) | Preventing the screen from sleeping |
| ca rame sur telephone | janky scrolling (dropped frames) | Choppy rendering below 60 frames per second |

## AI and LLM apps

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| le prompt de depart | system prompt | Fixed instructions that set the model's behaviour |
| la memoire de la conversation | context window | Maximum text the model can read at once |
| il invente des trucs | hallucination | Model output that is fluent but false |
| la reponse qui s'affiche petit a petit | streaming response | Output sent token by token as it is generated |
| le niveau de creativite | temperature | Parameter controlling randomness of the output |
| chercher dans mes documents | retrieval-augmented generation (RAG) | Fetching relevant documents and giving them to the model |
| decouper les documents | chunking | Splitting documents into pieces before indexing |
| la base de vecteurs | vector database | Store that finds items by embedding similarity |
| transformer le texte en nombres | embeddings | Numeric vectors that capture the meaning of text |
| entrainer le modele sur mes donnees | fine-tuning | Further training a model on custom examples |
| faire appel a un outil | tool use (function calling) | Model asks the app to run a defined function |
| le format de reponse force | structured output (JSON schema) | Reply constrained to a fixed machine-readable shape |
| les garde-fous | guardrails | Checks that block unsafe or off-topic inputs and outputs |
| tester la qualite des reponses | evals (evaluation suite) | Repeatable tests that score model answers |
| le cout par message | token usage and cost | Number of tokens billed per request |
| quelques exemples dans le prompt | few-shot prompting | Giving example input and output pairs in the prompt |

## SEO and content

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| le titre dans Google | title tag | HTML title shown as the search result headline |
| la description sous le lien | meta description | Summary shown under the title in search results |
| l'apercu quand on partage | Open Graph tags | Metadata controlling the link preview on social networks |
| le plan du site pour Google | XML sitemap | File listing the URLs for search engines to crawl |
| bloquer Google sur une page | robots.txt / noindex | Rules that stop crawling or indexing |
| l'adresse propre de la page | clean URL slug | Short readable end of a page address |
| eviter les doublons | canonical tag | Declares the preferred URL among duplicates |
| les donnees pour les etoiles dans Google | structured data (JSON-LD) | Machine-readable markup enabling rich results |
| le mot cle principal | target keyword | Main search term a page aims to rank for |
| les liens qui pointent vers mon site | backlinks | Inbound links from other sites |
| les titres h1 h2 | heading hierarchy | Ordered h1 to h6 structure of a page |
| les liens entre mes pages | internal linking | Links between pages of the same site |
| la vitesse pour Google | Core Web Vitals | Google's loading, interactivity and stability metrics |
| le texte qui s'affiche avant de cliquer | snippet | Excerpt shown for a page in search results |
| la version pour chaque langue | hreflang tags | Markup mapping page versions to languages and regions |
| le texte de la page | body copy | Main written content of a page |

## Data visualization

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| le graphique en barres | bar chart | Compares values across categories with bars |
| la courbe | line chart | Shows a value changing over time |
| le camembert | pie chart (donut chart) | Shows shares of a whole |
| le nuage de points | scatter plot | Plots two variables as points to show correlation |
| la carte de chaleur | heatmap | Colour-coded grid showing intensity of values |
| les axes | axes (x-axis, y-axis) | Reference lines carrying the scales |
| la legende | legend | Key that maps colours or symbols to series |
| la petite bulle au survol | chart tooltip on hover | Popup with the exact value of a data point |
| le tableau de bord | dashboard | Screen that gathers key metrics and charts |
| le chiffre cle | KPI card | Card showing one headline metric |
| la mini courbe dans une cellule | sparkline | Tiny inline chart without axes |
| zoomer sur une periode | brush and zoom (range selector) | Selecting a time range to magnify |
| la couleur selon la valeur | color scale (sequential palette) | Mapping value magnitude to a colour gradient |
| cacher une serie | series toggle | Clicking a legend item to show or hide a series |
| les donnees qui se mettent a jour | live data refresh | Chart that updates as new data arrives |
| une palette lisible pour les daltoniens | colorblind-safe palette | Colours distinguishable with colour vision deficiency |

## Common typos and franglais

| As typed | Means |
|---|---|
| responsiv | responsive |
| responsive mobile first | mobile-first responsive design |
| anim | animation |
| animer le truc | add an animation to the element |
| le bouton qui fait pop | button with a spring scale-up (pop) effect |
| le truc qui bouge quand on scroll | scroll-linked or parallax animation |
| flou derriere | backdrop blur (glassmorphism) |
| le menu en haut qui reste | sticky navbar |
| le hero | hero section |
| la nav | navbar (navigation) |
| le footer en bas | page footer |
| faire un fade | fade-in or fade-out transition |
| le hover | hover state |
| smooth | smooth easing (ease-out transition) |
| le truc qui slide | slide transition or carousel |
| le glass | glassmorphism surface |
| le blur | blur effect (filter or backdrop-filter) |
| le truc qui scale | scale transform |
| padding / marge | padding (inside) or margin (outside), ask which |
| les ombres douces | soft box-shadow with low opacity and large blur |
| la police stylée | distinctive display typeface |
| mettre en dark | dark mode theme |
| le truc de chargement | loading indicator or skeleton loader |
| le loader | loading spinner or skeleton |
| faire un refacto | refactor |
| mettre en prod | deploy to production |
| le push | git push to the remote |
| fix le bug | fix the defect at its root cause |
| le truc cliquable | interactive element (button or link) |
| l'effet wahou | high-impact visual flourish, keep scoped to what was asked |
| le css | stylesheet (CSS) |
| le js | JavaScript |
