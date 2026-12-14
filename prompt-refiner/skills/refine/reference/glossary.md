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
