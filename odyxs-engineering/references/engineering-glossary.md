# Glossary: engineering, 3D modelling and rendering

Same rules as `glossary.md`: swap casual or franglais wording for the exact term, keep the intent, never add requirements.

## Propulsion and engine cycles

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| le moteur méthane-oxygène | methalox engine (LCH4/LOX) | Liquid rocket engine burning liquid methane and liquid oxygen |
| le moteur fusée à carburant liquide | liquid rocket engine | Engine fed with liquid propellants from tanks |
| le carburant et le comburant | propellants (fuel and oxidiser) | The substances burned and ejected to make thrust |
| l'oxygène liquide | LOX (liquid oxygen) | Cryogenic oxidiser, about 90 K at ambient pressure |
| le méthane liquide | LCH4 (liquid methane) | Cryogenic fuel, about 111 K at ambient pressure |
| très froid, liquéfié | cryogenic | Stored or handled far below ambient temperature |
| le cycle où une partie du carburant fait tourner la turbine puis est rejeté | gas-generator cycle | Open cycle where a gas generator drives the turbine and its exhaust is dumped overboard or into the nozzle |
| le cycle où la turbine renvoie tout dans la chambre | staged combustion cycle | Closed cycle where turbine exhaust is burned again in the main chamber |
| le cycle sans brûleur, chauffé par le refroidissement | expander cycle | Cycle where coolant heated in the jacket drives the turbine |
| sans pompe, poussé par la pression des réservoirs | pressure-fed cycle | Tank pressure alone feeds the chamber |
| la force du moteur | thrust | Force produced by the exhaust momentum and exit pressure |
| la poussée par kilo de propergol par seconde | specific impulse (Isp) | Thrust per unit weight flow of propellant, in seconds |
| la vitesse à laquelle les gaz sortent | effective exhaust velocity | Thrust divided by propellant mass flow, equal to Isp × g0 |
| la quantité de propergol par seconde | mass flow rate | Propellant mass passing per unit time |
| le rapport oxygène sur carburant | mixture ratio (O/F) | Oxidiser mass flow divided by fuel mass flow |
| trop de carburant | fuel-rich | Mixture ratio below stoichiometric |
| trop d'oxygène | oxidiser-rich | Mixture ratio above stoichiometric |
| la version pour le vide | vacuum variant | Engine with a high-expansion nozzle for use in space |
| la version au niveau de la mer | sea-level variant | Engine with a shorter nozzle usable in the atmosphere |
| l'efficacité de la combustion | characteristic velocity (c*) | Chamber pressure × throat area divided by mass flow |
| l'efficacité de la tuyère | thrust coefficient (Cf) | Thrust divided by chamber pressure × throat area |
| le bilan des débits | mass-flow balance | Check that pump outflow equals the sum of all consumers |
| le démarrage étape par étape | start sequence | Ordered valve, spin-up and ignition events |
| l'arrêt du moteur | shutdown sequence (cutoff) | Ordered events that stop the engine safely |

## Combustion chamber, nozzle and cooling

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| là où ça brûle | combustion chamber | Volume where the propellants mix and burn |
| l'endroit le plus serré | throat | Minimum-area section where the flow reaches Mach 1 |
| la partie qui se resserre | convergent section | Duct accelerating the gas up to the throat |
| la partie qui s'évase | divergent section | Nozzle part accelerating the supersonic flow |
| le rapport entre la sortie et le col de la tuyère | expansion ratio (area ratio) | Nozzle exit area divided by throat area |
| la tuyère en forme de cloche | bell nozzle (Rao / parabolic contour) | Contoured nozzle turning radial flow at the throat into near-axial flow at the exit |
| la tuyère en cône | conical nozzle | Straight-walled divergent section |
| la rallonge de tuyère | nozzle extension | Added divergent section, often cooled differently |
| les anneaux autour de la tuyère | stiffener rings | Rings that keep a thin nozzle wall in shape |
| la plaque qui pulvérise les propergols | injector (injector plate) | Part that meters, atomises and mixes propellants |
| les petits trous de l'injecteur | injector orifices (elements) | Individual openings or coaxial elements in the face plate |
| le dôme au-dessus de l'injecteur | injector dome (LOX dome) | Cavity distributing propellant to the injector |
| le collecteur en anneau | manifold | Chamber distributing or collecting flow around a part |
| le refroidissement par le carburant dans la paroi | regenerative cooling | Coolant flows through wall channels before injection |
| les petits canaux dans la paroi | cooling channels | Passages milled or formed in the chamber wall |
| la double paroi de refroidissement | cooling jacket | Outer structure closing the coolant passages |
| le film de carburant sur la paroi | film cooling | Thin fuel-rich layer protecting the wall |
| la tuyère qui rayonne la chaleur | radiative cooling | Heat rejected by glowing to the surroundings |
| les gaz de turbine injectés dans la tuyère | turbine exhaust film cooling | Turbine exhaust injected along the nozzle wall |
| la paroi intérieure en cuivre | copper alloy liner | High-conductivity inner wall of the chamber |
| l'allumeur à étincelle | spark igniter (or torch igniter) | Lights the propellants with a spark or small pilot flame |
| le liquide qui s'enflamme tout seul | hypergolic igniter (TEA-TEB) | Pyrophoric fluid igniting on contact with oxygen |
| la flamme qui sort | exhaust plume | Visible and invisible jet leaving the nozzle |
| le décollement des gaz dans la tuyère | flow separation | Flow leaving the wall when ambient pressure is too high |

## Turbomachinery

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| le petit brûleur qui alimente la turbine | gas generator | Combustor producing hot gas to drive the turbine |
| la pompe à turbine | turbopump | Pump driven by a gas turbine on a shared assembly |
| la turbine | turbine | Rotor extracting work from hot gas |
| la roue de la pompe | impeller | Centrifugal rotor raising propellant pressure |
| la petite vis à l'entrée de la pompe | inducer | Axial stage ahead of the impeller that limits cavitation |
| l'escargot autour de la roue | volute | Spiral casing collecting pump or turbine flow |
| l'axe commun | shaft | Rotating member linking turbine and pumps |
| le joint entre les deux propergols | inter-propellant seal (purged seal) | Seal and purge keeping fuel and oxidiser apart along the shaft |
| les roulements | bearings | Supports of the rotating shaft |
| le réducteur entre la turbine et les pompes | gearbox | Gear train giving pumps different speeds |
| la vitesse de rotation | shaft speed (rpm) | Rotations per minute of the turbopump |
| les bulles qui abîment la pompe | cavitation | Vapour bubbles forming and collapsing at low pressure |
| la marge avant cavitation à l'entrée de la pompe | NPSH (net positive suction head) | Inlet head available above the vapour pressure |
| la pression à la sortie de la pompe | pump discharge pressure | Pressure delivered downstream of the pump |
| la puissance de la turbine contre celle des pompes | turbopump power balance | Turbine power equals pump power plus losses |
| l'échappement de la turbine | turbine exhaust duct | Duct carrying spent turbine gas overboard or into the nozzle |
| les gaz chauds vers la turbine | hot-gas duct | Line from gas generator to turbine inlet |
| la température à l'entrée de la turbine | turbine inlet temperature | Gas temperature the turbine blades must accept |

## Feed systems, valves and plumbing

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| les tuyaux qui amènent les propergols | feed lines | Lines from tank interface to pumps and chamber |
| le gros tuyau | main feed duct | Large line carrying most of a propellant |
| les petits tuyaux | small-bore lines | Purge, sensing, bleed and pilot lines |
| le schéma de toutes les tuyauteries et vannes | P&ID (piping and instrumentation diagram) | Diagram of lines, valves, equipment and instruments |
| les points de connexion des tuyaux | port | Defined inlet or outlet where a line connects |
| la vanne principale | main propellant valve | Valve admitting propellant to the chamber |
| la vanne qui ne laisse passer que dans un sens | check valve | Valve blocking reverse flow |
| la vanne électrique pilotée | solenoid valve | Electrically operated valve, often piloting larger ones |
| le moteur qui ouvre la vanne | valve actuator | Device driving a valve open or closed |
| le balayage à l'hélium ou à l'azote | purge | Inert gas flow clearing lines and cavities |
| refroidir les tuyaux avant de démarrer | chill-down | Pre-cooling lines and pumps with cryogen |
| la fuite volontaire pour refroidir | bleed line | Small outlet venting warm or gaseous propellant |
| la vidange | drain line | Line emptying residual liquid |
| le raccord avec des boulons | flange | Bolted ring joint between lines or parts |
| le joint entre deux brides | gasket (seal) | Element sealing a joint |
| le gros écrou de raccord des petits tuyaux | B-nut (flared fitting) | Threaded nut and sleeve on small tubing |
| le raccord en T ou en Y | tee / wye fitting | Junction splitting or merging flow |
| le changement de diamètre | reducer | Fitting joining two diameters |
| le tuyau accordéon qui absorbe les mouvements | bellows (expansion joint) | Corrugated section absorbing motion and thermal expansion |
| le flexible tressé | braided flex hose | Flexible hose with metal overbraid |
| le collier qui tient le tuyau | loop clamp (P-clamp) | Cushioned clamp fixing a line to structure |
| le coude trop serré | tight bend radius | Bend below the usual minimum multiple of diameter |
| la boucle pour absorber la dilatation | expansion loop | Routed loop giving a line flexibility |
| la vitesse du liquide dans le tuyau | line flow velocity | Volume flow divided by bore area |
| la perte de pression | pressure drop | Pressure lost through lines, valves, injector and jacket |

## Structures, materials and manufacturing

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| le cadre qui transmet la poussée | thrust frame (thrust structure) | Structure carrying thrust into the vehicle |
| le bloc au centre qui encaisse la poussée | thrust takeout | Fitting transferring thrust to the gimbal |
| le cardan qui oriente le moteur | gimbal | Pivoting mount letting the engine swivel |
| l'orientation du moteur pour diriger la poussée | thrust vector control (TVC) | Steering by gimballing the engine or deflecting exhaust |
| les vérins qui font bouger le moteur | gimbal actuators (EMA or hydraulic) | Linear actuators setting pitch and yaw |
| les bouts articulés du vérin | rod-end spherical bearings | Ball joints at actuator ends |
| la chape avec l'axe | clevis and pin | Forked fitting joined by a pin |
| les barres de la structure | struts | Members carrying mainly axial load |
| la contrainte dans la paroi due à la pression | hoop stress (σ = p·r/t) | Circumferential stress in a thin-walled cylinder under pressure |
| la marge de solidité | safety factor | Strength divided by applied stress |
| la dilatation quand ça chauffe ou refroidit | thermal expansion | Dimension change with temperature |
| l'acier inox | stainless steel (304L, 316L, 321) | Corrosion-resistant steels for lines and structure |
| l'alliage pour le très chaud | nickel superalloy (Inconel 718) | Alloy keeping strength at high temperature |
| l'alu qui se soude | 6061 aluminium | Weldable aluminium alloy |
| l'alu très résistant mais non soudable | 7075 aluminium | High-strength alloy not suited to fusion welding |
| le titane | Ti-6Al-4V | Common titanium alloy |
| la soudure | weld bead (TIG / orbital) | Fused joint with its visible seam |
| le découpage du tube pour épouser l'autre | saddle cut (fish-mouth / coped end) | Tube end shaped to fit another tube |
| la corrosion entre deux métaux différents | galvanic corrosion | Corrosion driven by dissimilar metals in contact |
| la rondelle qui isole les métaux | isolation washer (galvanic isolator) | Non-conductive layer between dissimilar metals |
| les boulons à douze pans | 12-point (double-hex) bolts | Compact high-torque aerospace bolt heads |
| les écrous qui ne se desserrent pas | self-locking nuts | Nuts with prevailing torque |
| le fil de fer qui bloque les boulons | lockwire (safety wire) | Wire through fastener heads preventing loosening |
| le trait de peinture de contrôle de serrage | torque stripe (torque seal) | Paint mark showing a fastener has not moved |
| l'isolation en mousse ou en feuille dorée | foam insulation / MLI (multi-layer insulation) | Thermal insulation on cold or hot parts |
| le bouclier contre la chaleur | heat shield | Barrier protecting parts from radiation and hot gas |
| les fils et les connecteurs | wiring harness and connectors | Bundled cables with their terminations |
| les capteurs de pression et de température | pressure transducers and thermocouples | Instruments mounted on sensor bosses |
| le bossage pour visser un capteur | sensor boss | Local thickening with a threaded port |
| la liste des pièces | bill of materials (BOM) | Table of parts, quantities, materials and mass |

## CAD and 3D modelling

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| le modèle 3D | 3D model (mesh) | Geometry made of vertices, edges and faces |
| le dessin technique précis | CAD model | Dimensioned solid or surface model |
| les pièces rangées les unes dans les autres | assembly tree (hierarchy) | Parent and child structure of parts |
| le modèle piloté par des variables | parametric model | Geometry rebuilt from named dimensions |
| faire tourner un profil pour faire la pièce | revolve (lathe) | Surface generated by rotating a profile |
| pousser une forme le long d'un chemin | sweep | Profile extruded along a curve |
| tirer une face | extrude | Extend a face or profile into volume |
| découper une forme avec une autre | boolean difference | Subtract one solid from another |
| arrondir les arêtes | fillet | Rounded transition between faces |
| casser les arêtes en biais | chamfer / bevel | Angled transition between faces |
| la géométrie qui n'est pas fermée | non-manifold geometry | Mesh that does not bound a clean volume |
| les faces à l'envers | flipped normals | Faces oriented inward |
| les formes simples posées ensemble | primitives | Basic cubes, cylinders and spheres |
| les copies liées | instances | Objects sharing one geometry |
| l'échelle pas appliquée | unapplied scale | Object transform not baked into the mesh |
| le niveau de détail | level of detail (LOD) | Geometry density chosen for the viewing distance |
| le fichier 3D pour le web | glTF / GLB | Open 3D interchange format |
| la vue en coupe | cutaway (section view) | Model opened to show internals |
| la vue éclatée | exploded view | Parts separated along assembly axes |
| l'ordre de montage | assembly sequence | Order in which parts can be installed |

## Blender

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| le script Blender | bpy script | Python script using Blender's API |
| lancer Blender sans fenêtre | headless (background) mode | Running Blender from the command line with no interface |
| piloter Blender depuis Claude | Blender MCP | Server letting an assistant run code in a live Blender |
| les dossiers de la scène | collections | Named groups organising objects |
| l'objet vide qui marque un point | empty | Object with a transform and no geometry |
| le truc qui modifie sans toucher au maillage | modifier | Non-destructive operation on geometry |
| les nœuds pour générer des formes | Geometry Nodes | Procedural modelling system |
| les règles qui lient les objets | constraints | Rules driving one object's transform from another |
| les valeurs qui pilotent d'autres valeurs | drivers | Expressions linking properties |
| le squelette pour animer | rig (armature) | Control structure that moves parts |
| les images clés | keyframes | Values set at specific frames |
| les propriétés perso sur l'objet | custom properties | User data stored on an object |
| le test de collision rapide | BVH tree overlap | Spatial hierarchy used to detect intersecting meshes |
| la simulation de fumée et de liquide | Mantaflow | Blender's fluid and smoke solver |
| calculer la simulation à l'avance | bake | Precompute and cache results |

## Rendering, lighting and FX

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| le rendu réaliste | photorealistic render | Image indistinguishable in intent from a photograph |
| le rendu avec lancer de rayons de Blender | Cycles | Blender's physically based path tracer |
| le rendu rapide | EEVEE | Blender's real-time rasterisation engine |
| le nombre de passes | samples | Rays per pixel controlling noise |
| enlever le grain | denoising | Filtering render noise |
| la transformation des couleurs pour l'affichage | view transform (AgX / Filmic) | Mapping from render values to display colours |
| vérifier ce qui est cramé | False Color view | Exposure visualisation by colour bands |
| trop clair, cramé | clipped highlights (overexposure) | Values beyond the displayable range |
| le matériau réaliste | PBR material (Principled BSDF) | Physically based shader model |
| la brillance ou le mat | roughness | Spread of reflections on a surface |
| le métal brossé ou tourné | anisotropy | Reflections stretched along a direction |
| la couleur de chauffe près des soudures | heat tint (heat-affected zone) | Oxide colours on heated metal |
| les grands panneaux lumineux de studio | softboxes (area lights) | Broad sources giving soft reflections |
| la lumière principale, d'appoint, de contour | key / fill / rim light | Roles in a three-point setup |
| l'image d'environnement | HDRI environment | High-range image lighting the scene |
| le flou d'arrière-plan | depth of field | Range of distances in focus |
| le flou de mouvement | motion blur | Smear from movement during exposure |
| la vidéo qui tourne autour | turntable | Orbit animation of the model |
| les losanges dans la flamme | shock diamonds | Repeating shock and expansion pattern in an off-design plume |
| le disque de choc au milieu du jet | Mach disk | Normal shock forming in a strongly off-design plume |
| la lueur du métal chaud | blackbody emission | Glow colour set by temperature |
| l'air qui tremble derrière la flamme | heat shimmer (heat haze) | Refraction from hot gas |
| la retouche finale | compositing | Grade, glare and layers applied after rendering |

## Checks and verification

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| la détection de collisions entre pièces | clash detection (interference check) | Finds parts that intersect or violate clearance |
| l'espace minimum entre deux pièces | clearance | Smallest gap between two surfaces |
| les pièces qui flottent | floating (unsupported) parts | Parts touching nothing that holds them |
| le tuyau qui ne touche pas sa sortie | open end | Line end not joined to a port |
| les tuyaux qui se traversent | interpenetration (overlap) | Volumes occupying the same space |
| vérifier que tout est relié comme sur le schéma | connectivity check (connection graph) | Compares built connections with the P&ID |
| bouger le moteur à fond pour vérifier | range-of-motion check | Repeat checks at motion limits |
| le corps qui bouge d'un bloc | rigid body | Group of parts moving together |
| le point autour duquel ça pivote | pivot point | Centre or axis of rotation |
| les images qui prouvent que c'est bon | proof shots (verification renders) | Views that actually show the checked feature |
| la comparaison avant après | old-versus-new comparison | Same view of both versions |
| comparer les tailles avec l'ancien modèle | dimensional diff | Difference in measured dimensions |
| la tolérance | tolerance | Allowed deviation from nominal |
| l'étape où on attend le OK | approval gate | Stop point pending review |
| le modèle pour montrer, pas pour fabriquer | concept (visualisation) model | Model not intended for manufacture or operation |

## Engineering typos and franglais

| French / casual phrasing | Professional English term | One-line meaning |
|---|---|---|
| metalox, méthalox | methalox | Liquid methane and liquid oxygen |
| turbo pompe, turbopomp | turbopump | Turbine-driven pump |
| nozle, nozzel, tuyere | nozzle | Divergent exhaust duct |
| throttle / throat (confusion) | throttle vs throat | Thrust control versus narrowest nozzle section |
| gimball, cardant | gimbal | Pivoting mount |
| belows, soufflé métallique | bellows | Corrugated flexible joint |
| le piping | piping (plumbing) | Lines and fittings |
| les bolts | bolts | Threaded fasteners |
| le welding | welding | Joining by fusion |
| les fittings | fittings | Line connectors and junctions |
| renderer le modèle | render the model | Produce the image from the scene |
| modeliser | model | Build the geometry |
| clasher | clash (interfere) | Intersect another part |
| le mesh | mesh | Polygon geometry |
| shading bizarre | shading artefacts | Visible errors from normals or topology |
