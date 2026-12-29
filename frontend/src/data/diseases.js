// General guidance, keyed by the model's class ids. Each language entry is
// [disease name, typical symptoms, what to do]. Healthy classes need no entry.
// Translations are not yet reviewed by native-speaking agronomists.

export const crops = {
  apple: { en: 'Apple', es: 'Manzano', fr: 'Pommier', hi: 'सेब' },
  blueberry: { en: 'Blueberry', es: 'Arándano', fr: 'Myrtille', hi: 'ब्लूबेरी' },
  cherry: { en: 'Cherry', es: 'Cerezo', fr: 'Cerisier', hi: 'चेरी' },
  corn: { en: 'Corn (maize)', es: 'Maíz', fr: 'Maïs', hi: 'मक्का' },
  grape: { en: 'Grape', es: 'Vid', fr: 'Vigne', hi: 'अंगूर' },
  orange: { en: 'Orange', es: 'Naranjo', fr: 'Oranger', hi: 'संतरा' },
  peach: { en: 'Peach', es: 'Melocotonero', fr: 'Pêcher', hi: 'आड़ू' },
  pepper: { en: 'Bell pepper', es: 'Pimiento', fr: 'Poivron', hi: 'शिमला मिर्च' },
  potato: { en: 'Potato', es: 'Patata', fr: 'Pomme de terre', hi: 'आलू' },
  raspberry: { en: 'Raspberry', es: 'Frambuesa', fr: 'Framboisier', hi: 'रसभरी' },
  soybean: { en: 'Soybean', es: 'Soja', fr: 'Soja', hi: 'सोयाबीन' },
  squash: { en: 'Squash', es: 'Calabaza', fr: 'Courge', hi: 'कद्दू वर्ग' },
  strawberry: { en: 'Strawberry', es: 'Fresa', fr: 'Fraisier', hi: 'स्ट्रॉबेरी' },
  tomato: { en: 'Tomato', es: 'Tomate', fr: 'Tomate', hi: 'टमाटर' },
};

export const healthyName = { en: 'Healthy', es: 'Sana', fr: 'Saine', hi: 'स्वस्थ' };

export const diseases = {
  'Apple___Apple_scab': {
    en: ['Apple scab', 'Olive-green to black velvety spots on leaves and fruit; leaves yellow and drop early.', 'Rake and destroy fallen leaves, prune for airflow, plant resistant varieties and protect new growth with a registered fungicide in spring.'],
    es: ['Sarna del manzano', 'Manchas aterciopeladas de verde oliva a negro en hojas y frutos; las hojas amarillean y caen pronto.', 'Retire y destruya las hojas caídas, pode para ventilar, use variedades resistentes y proteja los brotes en primavera con un fungicida autorizado.'],
    fr: ['Tavelure du pommier', 'Taches veloutées vert olive à noires sur feuilles et fruits ; les feuilles jaunissent et tombent tôt.', 'Ramassez et détruisez les feuilles tombées, taillez pour aérer, plantez des variétés résistantes et protégez les jeunes pousses au printemps avec un fongicide homologué.'],
    hi: ['सेब का स्कैब', 'पत्तियों और फलों पर जैतूनी-हरे से काले मखमली धब्बे; पत्तियाँ पीली होकर जल्दी गिरती हैं।', 'गिरी पत्तियाँ हटाकर नष्ट करें, हवा के लिए छँटाई करें, प्रतिरोधी किस्में लगाएँ और वसंत में नई बढ़त पर पंजीकृत फफूंदनाशी लगाएँ।'],
  },
  'Apple___Black_rot': {
    en: ['Black rot', 'Purple spots that grow into brown "frog-eye" rings on leaves; rotting, mummified fruit and branch cankers.', 'Cut out dead wood and cankers, remove mummified fruit and apply a registered fungicide from bud break.'],
    es: ['Podredumbre negra', 'Manchas moradas que forman anillos pardos en «ojo de rana»; frutos podridos y momificados y chancros en ramas.', 'Corte la madera muerta y los chancros, retire los frutos momificados y aplique un fungicida autorizado desde la brotación.'],
    fr: ['Pourriture noire', 'Taches pourpres évoluant en anneaux bruns « œil-de-grenouille » ; fruits pourris et momifiés, chancres sur les branches.', 'Supprimez le bois mort et les chancres, retirez les fruits momifiés et appliquez un fongicide homologué dès le débourrement.'],
    hi: ['ब्लैक रॉट', 'बैंगनी धब्बे जो भूरे "मेंढक-आँख" जैसे छल्लों में बदलते हैं; सड़े, सूखे फल और टहनियों पर घाव।', 'सूखी लकड़ी और घाव काटें, सूखे फल हटाएँ और कलियाँ फूटने से पंजीकृत फफूंदनाशी लगाएँ।'],
  },
  'Apple___Cedar_apple_rust': {
    en: ['Cedar apple rust', 'Bright orange-yellow spots on the upper leaf, with small tube-like growths underneath.', 'Remove nearby junipers or their galls where practical, grow resistant varieties and spray a registered fungicide around flowering.'],
    es: ['Roya del manzano', 'Manchas amarillo-anaranjadas vivas en el haz, con pequeñas estructuras tubulares en el envés.', 'Si es posible, elimine los enebros cercanos o sus agallas, cultive variedades resistentes y aplique un fungicida autorizado hacia la floración.'],
    fr: ['Rouille grillagée du pommier', 'Taches orange vif sur le dessus des feuilles, petites excroissances tubulaires dessous.', 'Éliminez si possible les genévriers proches ou leurs galles, choisissez des variétés résistantes et traitez autour de la floraison avec un fongicide homologué.'],
    hi: ['सीडर एप्पल रस्ट', 'पत्ती के ऊपर चमकीले नारंगी-पीले धब्बे और नीचे छोटी नली जैसी संरचनाएँ।', 'संभव हो तो पास के जूनिपर या उनकी गाँठें हटाएँ, प्रतिरोधी किस्में उगाएँ और फूल आने के समय पंजीकृत फफूंदनाशी छिड़कें।'],
  },
  'Cherry_(including_sour)___Powdery_mildew': {
    en: ['Powdery mildew', 'White powdery patches on leaves, which curl and distort.', 'Prune for airflow and light, avoid excess nitrogen and apply sulphur or another registered fungicide at the first signs.'],
    es: ['Oídio', 'Zonas blancas polvorientas en las hojas, que se enrollan y deforman.', 'Pode para dar aire y luz, evite el exceso de nitrógeno y aplique azufre u otro fungicida autorizado a los primeros síntomas.'],
    fr: ['Oïdium', 'Feutrage blanc poudreux sur les feuilles, qui s’enroulent et se déforment.', 'Taillez pour l’air et la lumière, évitez l’excès d’azote et appliquez du soufre ou un autre fongicide homologué dès les premiers signes.'],
    hi: ['पाउडरी मिल्ड्यू', 'पत्तियों पर सफ़ेद चूर्ण जैसे धब्बे; पत्तियाँ मुड़ और बिगड़ जाती हैं।', 'हवा और धूप के लिए छँटाई करें, अधिक नाइट्रोजन से बचें और पहले लक्षण पर गंधक या अन्य पंजीकृत फफूंदनाशी लगाएँ।'],
  },
  'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot': {
    en: ['Gray leaf spot', 'Long rectangular grey-to-tan lesions that run parallel to the leaf veins.', 'Rotate away from maize, manage crop residue, use resistant hybrids and spray only if lesions spread before tasselling.'],
    es: ['Mancha gris de la hoja', 'Lesiones rectangulares alargadas, grises o pardas, paralelas a los nervios.', 'Rote con otros cultivos, gestione los rastrojos, use híbridos resistentes y trate solo si avanza antes de la floración masculina.'],
    fr: ['Cercosporiose (tache grise)', 'Longues lésions rectangulaires gris-beige, parallèles aux nervures.', 'Alternez avec d’autres cultures, gérez les résidus, semez des hybrides résistants et ne traitez que si les lésions progressent avant la floraison.'],
    hi: ['ग्रे लीफ स्पॉट', 'नसों के समानांतर लंबे आयताकार धूसर-भूरे धब्बे।', 'मक्का के बाद दूसरी फसल लें, अवशेष प्रबंधन करें, प्रतिरोधी संकर बोएँ और नर फूल से पहले रोग फैले तो ही छिड़काव करें।'],
  },
  'Corn_(maize)___Common_rust_': {
    en: ['Common rust', 'Small reddish-brown powdery pustules scattered on both sides of the leaf.', 'Plant resistant hybrids and scout regularly; a fungicide is worthwhile only for early, heavy infections.'],
    es: ['Roya común', 'Pequeñas pústulas polvorientas pardo-rojizas en ambas caras de la hoja.', 'Siembre híbridos resistentes y revise con frecuencia; el fungicida solo compensa en infecciones tempranas y fuertes.'],
    fr: ['Rouille commune', 'Petites pustules poudreuses brun-rouge sur les deux faces de la feuille.', 'Semez des hybrides résistants et surveillez ; un fongicide ne se justifie que pour des attaques précoces et fortes.'],
    hi: ['कॉमन रस्ट', 'पत्ती के दोनों ओर छोटे लाल-भूरे चूर्णी फफोले।', 'प्रतिरोधी संकर बोएँ और नियमित निगरानी करें; फफूंदनाशी केवल जल्दी और भारी संक्रमण पर उपयोगी है।'],
  },
  'Corn_(maize)___Northern_Leaf_Blight': {
    en: ['Northern leaf blight', 'Large cigar-shaped grey-green lesions that turn tan.', 'Use resistant hybrids, rotate crops, reduce infected residue and consider a fungicide if lesions reach upper leaves early.'],
    es: ['Tizón foliar del norte', 'Lesiones grandes en forma de puro, verde grisáceas, que se vuelven pardas.', 'Use híbridos resistentes, rote, reduzca los rastrojos infectados y valore un fungicida si llega pronto a las hojas superiores.'],
    fr: ['Helminthosporiose du Nord', 'Grandes lésions en fuseau, gris-vert puis beiges.', 'Semez des hybrides résistants, faites des rotations, réduisez les résidus infectés et envisagez un fongicide si les feuilles hautes sont vite atteintes.'],
    hi: ['नॉर्दर्न लीफ ब्लाइट', 'सिगार के आकार के बड़े धूसर-हरे धब्बे जो बाद में भूरे होते हैं।', 'प्रतिरोधी संकर लगाएँ, फसल चक्र अपनाएँ, संक्रमित अवशेष घटाएँ और ऊपरी पत्तियों तक जल्दी पहुँचे तो फफूंदनाशी पर विचार करें।'],
  },
  'Grape___Black_rot': {
    en: ['Black rot', 'Brown leaf spots with dark borders and black dots; berries shrivel into hard black mummies.', 'Remove mummified fruit and infected shoots, open the canopy and protect from bud break to veraison with a registered fungicide.'],
    es: ['Podredumbre negra', 'Manchas pardas con borde oscuro y puntos negros; las bayas se secan en momias negras.', 'Retire frutos momificados y brotes afectados, aclare el follaje y proteja desde la brotación al envero con un fungicida autorizado.'],
    fr: ['Black-rot', 'Taches brunes à bord sombre avec points noirs ; les baies se dessèchent en momies noires.', 'Retirez les baies momifiées et les rameaux atteints, aérez le feuillage et protégez du débourrement à la véraison avec un fongicide homologué.'],
    hi: ['ब्लैक रॉट', 'गहरे किनारे और काले बिंदुओं वाले भूरे धब्बे; अंगूर सूखकर कड़े काले हो जाते हैं।', 'सूखे फल और संक्रमित टहनियाँ हटाएँ, पत्तियों का घनापन घटाएँ और कलियाँ फूटने से रंग बदलने तक पंजीकृत फफूंदनाशी लगाएँ।'],
  },
  'Grape___Esca_(Black_Measles)': {
    en: ['Esca (black measles)', '"Tiger-stripe" yellow and brown bands between the veins; spotted berries and sudden wilting.', 'There is no cure. Mark and remove badly affected vines or wood, prune in dry weather and protect large pruning wounds.'],
    es: ['Yesca', 'Franjas amarillas y pardas «atigradas» entre nervios; bayas moteadas y marchitez repentina.', 'No tiene cura. Marque y elimine cepas o madera muy afectadas, pode en tiempo seco y proteja las heridas grandes.'],
    fr: ['Esca', 'Bandes jaunes et brunes « tigrées » entre les nervures ; baies tachetées et flétrissement brutal.', 'Il n’existe pas de traitement curatif. Repérez et supprimez les ceps ou le bois très atteints, taillez par temps sec et protégez les grosses plaies.'],
    hi: ['एस्का (ब्लैक मीज़ल्स)', 'नसों के बीच "बाघ-धारी" जैसी पीली-भूरी पट्टियाँ; चित्तीदार अंगूर और अचानक मुरझाना।', 'इसका कोई इलाज नहीं। बुरी तरह प्रभावित बेल या लकड़ी हटाएँ, सूखे मौसम में छँटाई करें और बड़े घावों की रक्षा करें।'],
  },
  'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)': {
    en: ['Leaf blight (Isariopsis leaf spot)', 'Irregular dark brown patches on older leaves, leading to early leaf drop.', 'Clear fallen leaves, improve airflow, avoid wetting the canopy and apply a registered fungicide if it spreads.'],
    es: ['Tizón de la hoja (Isariopsis)', 'Manchas irregulares pardo oscuro en hojas viejas, con caída prematura.', 'Retire las hojas caídas, mejore la ventilación, no moje el follaje y aplique un fungicida autorizado si avanza.'],
    fr: ['Brûlure des feuilles (Isariopsis)', 'Plages brun foncé irrégulières sur les vieilles feuilles, chute précoce.', 'Ramassez les feuilles tombées, aérez, évitez de mouiller le feuillage et traitez avec un fongicide homologué si la maladie progresse.'],
    hi: ['लीफ ब्लाइट (आइसेरियोप्सिस)', 'पुरानी पत्तियों पर अनियमित गहरे भूरे धब्बे और समय से पहले पत्ती झड़ना।', 'गिरी पत्तियाँ हटाएँ, हवा का संचार बढ़ाएँ, पत्तियाँ गीली न करें और फैलने पर पंजीकृत फफूंदनाशी लगाएँ।'],
  },
  'Orange___Haunglongbing_(Citrus_greening)': {
    en: ['Huanglongbing (citrus greening)', 'Blotchy, lopsided yellowing of leaves; small, misshapen, bitter fruit.', 'Serious and incurable. Contact your plant health authority, control the psyllid insect that spreads it and use certified nursery trees.'],
    es: ['Huanglongbing (enverdecimiento de los cítricos)', 'Amarilleo moteado y asimétrico; frutos pequeños, deformes y amargos.', 'Grave e incurable. Avise a sanidad vegetal, controle el psílido que la transmite y use plantones certificados.'],
    fr: ['Huanglongbing (verdissement des agrumes)', 'Jaunissement en plages asymétriques ; fruits petits, déformés et amers.', 'Maladie grave et incurable. Prévenez le service de protection des végétaux, maîtrisez le psylle vecteur et plantez des arbres certifiés.'],
    hi: ['हुआंगलोंगबिंग (सिट्रस ग्रीनिंग)', 'पत्तियों पर असमान चित्तीदार पीलापन; छोटे, टेढ़े, कड़वे फल।', 'गंभीर और लाइलाज। पौध-संरक्षण विभाग को सूचित करें, इसे फैलाने वाले सिल्ला कीट को नियंत्रित करें और प्रमाणित पौधे लगाएँ।'],
  },
  'Peach___Bacterial_spot': {
    en: ['Bacterial spot', 'Small angular dark spots that drop out leaving holes; pitted fruit.', 'Plant tolerant varieties, avoid excess nitrogen and overhead water, and ask locally about copper sprays during dormancy.'],
    es: ['Mancha bacteriana', 'Pequeñas manchas angulosas oscuras que se desprenden dejando agujeros; frutos picados.', 'Use variedades tolerantes, evite el exceso de nitrógeno y el riego por aspersión, y consulte el uso de cobre en reposo.'],
    fr: ['Tache bactérienne', 'Petites taches sombres anguleuses qui tombent en laissant des trous ; fruits piqués.', 'Plantez des variétés tolérantes, évitez l’excès d’azote et l’arrosage par aspersion, et renseignez-vous sur le cuivre en repos végétatif.'],
    hi: ['जीवाणु धब्बा', 'छोटे कोणीय काले धब्बे जो झड़कर छेद छोड़ते हैं; गड्ढेदार फल।', 'सहनशील किस्में लगाएँ, अधिक नाइट्रोजन और ऊपर से सिंचाई से बचें, और सुप्त अवस्था में तांबे के छिड़काव पर स्थानीय सलाह लें।'],
  },
  'Pepper,_bell___Bacterial_spot': {
    en: ['Bacterial spot', 'Small water-soaked spots that turn dark with yellow margins; raised scabs on fruit.', 'Use clean seed and transplants, rotate for 2–3 years, avoid working wet plants and apply copper early if advised.'],
    es: ['Mancha bacteriana', 'Pequeñas manchas acuosas que oscurecen con halo amarillo; costras en los frutos.', 'Use semilla y plántulas sanas, rote 2–3 años, no manipule plantas mojadas y aplique cobre pronto si se lo recomiendan.'],
    fr: ['Gale bactérienne', 'Petites taches d’aspect huileux devenant sombres à halo jaune ; croûtes sur les fruits.', 'Utilisez des semences et plants sains, faites une rotation de 2 à 3 ans, ne touchez pas les plants mouillés et appliquez du cuivre tôt si conseillé.'],
    hi: ['जीवाणु धब्बा', 'पानी से भीगे छोटे धब्बे जो पीले किनारे के साथ काले पड़ते हैं; फलों पर उभरी पपड़ी।', 'स्वस्थ बीज और पौध लें, 2–3 साल का फसल चक्र रखें, गीले पौधों को न छेड़ें और सलाह हो तो जल्दी तांबा छिड़कें।'],
  },
  'Potato___Early_blight': {
    en: ['Early blight', 'Dark spots with concentric "target" rings, starting on the older lower leaves.', 'Rotate crops, keep plants well fed and watered, remove infected debris and apply a registered fungicide when spots appear.'],
    es: ['Tizón temprano', 'Manchas oscuras con anillos concéntricos, primero en las hojas bajas.', 'Rote cultivos, mantenga las plantas bien nutridas y regadas, retire restos infectados y aplique un fungicida autorizado al aparecer manchas.'],
    fr: ['Alternariose', 'Taches sombres en anneaux concentriques, d’abord sur les feuilles du bas.', 'Faites des rotations, nourrissez et arrosez bien, retirez les débris infectés et appliquez un fongicide homologué dès les premières taches.'],
    hi: ['अगेती झुलसा', 'गोल छल्लेदार गहरे धब्बे, जो पहले नीचे की पुरानी पत्तियों पर आते हैं।', 'फसल चक्र अपनाएँ, पौधों को पर्याप्त पोषण और पानी दें, संक्रमित अवशेष हटाएँ और धब्बे दिखते ही पंजीकृत फफूंदनाशी लगाएँ।'],
  },
  'Potato___Late_blight': {
    en: ['Late blight', 'Large water-soaked patches that turn brown, with white mould underneath in humid weather; tuber rot.', 'Act immediately: remove infected plants, apply a registered fungicide to the rest, avoid wet foliage and use certified seed.'],
    es: ['Tizón tardío (mildiu)', 'Grandes manchas acuosas que se vuelven pardas, con moho blanco en el envés; pudrición del tubérculo.', 'Actúe ya: retire las plantas infectadas, trate el resto con un fungicida autorizado, evite mojar el follaje y use semilla certificada.'],
    fr: ['Mildiou', 'Grandes plages huileuses qui brunissent, duvet blanc dessous par temps humide ; pourriture des tubercules.', 'Agissez vite : éliminez les plants atteints, protégez les autres avec un fongicide homologué, évitez de mouiller le feuillage et utilisez des plants certifiés.'],
    hi: ['पछेती झुलसा', 'पानी से भीगे बड़े धब्बे जो भूरे होते हैं, नमी में नीचे सफ़ेद फफूंद; कंद सड़ना।', 'तुरंत कार्रवाई करें: संक्रमित पौधे हटाएँ, बाकी पर पंजीकृत फफूंदनाशी छिड़कें, पत्तियाँ गीली न रखें और प्रमाणित बीज लें।'],
  },
  'Squash___Powdery_mildew': {
    en: ['Powdery mildew', 'White powdery coating on leaves that later yellow and dry.', 'Space plants well, grow resistant varieties and treat early with sulphur, potassium bicarbonate or a registered fungicide.'],
    es: ['Oídio', 'Polvo blanco sobre las hojas, que luego amarillean y se secan.', 'Deje buen espacio entre plantas, use variedades resistentes y trate pronto con azufre, bicarbonato potásico o un fungicida autorizado.'],
    fr: ['Oïdium', 'Feutrage blanc sur les feuilles, qui jaunissent puis sèchent.', 'Espacez les plants, choisissez des variétés résistantes et traitez tôt au soufre, au bicarbonate de potassium ou avec un fongicide homologué.'],
    hi: ['पाउडरी मिल्ड्यू', 'पत्तियों पर सफ़ेद चूर्ण की परत, बाद में पत्तियाँ पीली होकर सूख जाती हैं।', 'पौधों में पर्याप्त दूरी रखें, प्रतिरोधी किस्में उगाएँ और जल्दी गंधक, पोटैशियम बाइकार्बोनेट या पंजीकृत फफूंदनाशी से उपचार करें।'],
  },
  'Strawberry___Leaf_scorch': {
    en: ['Leaf scorch', 'Many small purple blotches that merge until the leaf looks burnt.', 'Remove old infected leaves after harvest, water at soil level, renew old beds and use resistant varieties.'],
    es: ['Quemadura de la hoja', 'Muchas manchitas moradas que se unen hasta dar aspecto quemado.', 'Retire las hojas afectadas tras la cosecha, riegue a ras de suelo, renueve las plantaciones viejas y use variedades resistentes.'],
    fr: ['Brûlure des feuilles', 'Nombreuses petites taches pourpres qui fusionnent jusqu’à un aspect grillé.', 'Retirez les feuilles atteintes après récolte, arrosez au sol, renouvelez les vieilles planches et choisissez des variétés résistantes.'],
    hi: ['लीफ स्कॉर्च', 'कई छोटे बैंगनी धब्बे जो मिलकर पत्ती को झुलसा हुआ बना देते हैं।', 'तुड़ाई के बाद संक्रमित पत्तियाँ हटाएँ, ज़मीन के स्तर पर पानी दें, पुरानी क्यारियाँ बदलें और प्रतिरोधी किस्में लें।'],
  },
  'Tomato___Bacterial_spot': {
    en: ['Bacterial spot', 'Small dark, greasy-looking spots with yellow halos; scabby fruit.', 'Start with clean seed and plants, avoid overhead water, rotate crops and remove badly infected plants.'],
    es: ['Mancha bacteriana', 'Pequeñas manchas oscuras de aspecto graso con halo amarillo; frutos con costras.', 'Parta de semilla y plantas sanas, evite el riego por aspersión, rote y retire las plantas muy afectadas.'],
    fr: ['Gale bactérienne', 'Petites taches sombres d’aspect gras à halo jaune ; fruits galeux.', 'Partez de semences et plants sains, évitez l’aspersion, faites des rotations et éliminez les plants très atteints.'],
    hi: ['जीवाणु धब्बा', 'पीले घेरे वाले छोटे काले चिकने धब्बे; पपड़ीदार फल।', 'स्वस्थ बीज और पौध से शुरू करें, ऊपर से सिंचाई न करें, फसल चक्र अपनाएँ और बहुत संक्रमित पौधे हटाएँ।'],
  },
  'Tomato___Early_blight': {
    en: ['Early blight', 'Brown spots with concentric rings on lower leaves, surrounded by yellowing.', 'Remove lower infected leaves, mulch, stake plants, rotate crops and apply a registered fungicide if it advances.'],
    es: ['Tizón temprano', 'Manchas pardas con anillos concéntricos en hojas bajas, rodeadas de amarillo.', 'Quite las hojas bajas afectadas, acolche, entutore, rote y aplique un fungicida autorizado si avanza.'],
    fr: ['Alternariose', 'Taches brunes en cibles sur les feuilles basses, entourées de jaune.', 'Retirez les feuilles basses atteintes, paillez, tuteurez, faites des rotations et traitez avec un fongicide homologué si elle progresse.'],
    hi: ['अगेती झुलसा', 'निचली पत्तियों पर छल्लेदार भूरे धब्बे, जिनके चारों ओर पीलापन होता है।', 'निचली संक्रमित पत्तियाँ हटाएँ, पलवार बिछाएँ, पौधों को सहारा दें, फसल चक्र अपनाएँ और बढ़ने पर पंजीकृत फफूंदनाशी लगाएँ।'],
  },
  'Tomato___Late_blight': {
    en: ['Late blight', 'Greasy grey-green patches turning brown, white mould underneath; firm brown rot on fruit.', 'Spreads very fast. Bag and remove infected plants, protect the others with a registered fungicide and keep leaves dry.'],
    es: ['Tizón tardío (mildiu)', 'Manchas grasas verde grisáceas que se oscurecen, moho blanco debajo; pudrición firme en frutos.', 'Se propaga muy rápido. Embolse y retire las plantas infectadas, proteja las demás con un fungicida autorizado y mantenga las hojas secas.'],
    fr: ['Mildiou', 'Plages huileuses gris-vert brunissant, duvet blanc dessous ; pourriture brune ferme des fruits.', 'Progression très rapide. Ensachez et retirez les plants atteints, protégez les autres avec un fongicide homologué et gardez le feuillage sec.'],
    hi: ['पछेती झुलसा', 'चिकने धूसर-हरे धब्बे जो भूरे होते हैं, नीचे सफ़ेद फफूंद; फल पर सख्त भूरी सड़न।', 'बहुत तेज़ी से फैलता है। संक्रमित पौधे थैले में बंद कर हटाएँ, बाकी पर पंजीकृत फफूंदनाशी लगाएँ और पत्तियाँ सूखी रखें।'],
  },
  'Tomato___Leaf_Mold': {
    en: ['Leaf mould', 'Pale yellow patches above with olive-brown velvety mould underneath, mostly in greenhouses.', 'Lower humidity and ventilate, space and prune plants, avoid wetting leaves and grow resistant varieties.'],
    es: ['Moho de la hoja', 'Zonas amarillo pálido en el haz y moho aterciopelado pardo oliva en el envés, sobre todo en invernadero.', 'Reduzca la humedad y ventile, espacie y pode, no moje las hojas y use variedades resistentes.'],
    fr: ['Cladosporiose', 'Plages jaune pâle dessus, feutrage brun olive dessous, surtout sous serre.', 'Réduisez l’humidité et aérez, espacez et taillez, évitez de mouiller les feuilles et cultivez des variétés résistantes.'],
    hi: ['लीफ मोल्ड', 'ऊपर हल्के पीले धब्बे और नीचे जैतूनी-भूरी मखमली फफूंद, अधिकतर पॉलीहाउस में।', 'नमी घटाएँ और हवा दें, दूरी और छँटाई रखें, पत्तियाँ गीली न करें और प्रतिरोधी किस्में उगाएँ।'],
  },
  'Tomato___Septoria_leaf_spot': {
    en: ['Septoria leaf spot', 'Many small round spots with grey centres and dark edges, starting low on the plant.', 'Remove affected leaves, mulch to stop soil splash, rotate crops and use a registered fungicide if needed.'],
    es: ['Septoriosis', 'Muchas manchas redondas pequeñas con centro gris y borde oscuro, desde abajo.', 'Retire las hojas afectadas, acolche para evitar salpicaduras, rote y use un fungicida autorizado si hace falta.'],
    fr: ['Septoriose', 'Nombreuses petites taches rondes à centre gris et bord sombre, en partant du bas.', 'Retirez les feuilles atteintes, paillez contre les éclaboussures, faites des rotations et traitez au besoin avec un fongicide homologué.'],
    hi: ['सेप्टोरिया पत्ती धब्बा', 'धूसर केंद्र और गहरे किनारे वाले कई छोटे गोल धब्बे, जो नीचे से शुरू होते हैं।', 'प्रभावित पत्तियाँ हटाएँ, मिट्टी के छींटे रोकने को पलवार बिछाएँ, फसल चक्र अपनाएँ और ज़रूरत पर पंजीकृत फफूंदनाशी लगाएँ।'],
  },
  'Tomato___Spider_mites Two-spotted_spider_mite': {
    en: ['Two-spotted spider mite', 'Fine yellow speckling, bronzing and thin webbing under the leaves.', 'Wash leaf undersides with water, protect natural predators and use insecticidal soap or a registered miticide.'],
    es: ['Araña roja (dos manchas)', 'Punteado amarillo fino, bronceado y telarañas en el envés.', 'Lave el envés con agua, proteja a los depredadores naturales y use jabón insecticida o un acaricida autorizado.'],
    fr: ['Tétranyque à deux points', 'Fin piqueté jaune, bronzage et toiles légères sous les feuilles.', 'Douchez le dessous des feuilles, préservez les prédateurs naturels et utilisez un savon insecticide ou un acaricide homologué.'],
    hi: ['दो-धब्बेदार मकड़ी माइट', 'बारीक पीले बिंदु, कांस्य रंग और पत्तियों के नीचे पतला जाला।', 'पत्तियों के निचले भाग पानी से धोएँ, प्राकृतिक शत्रु कीटों को बचाएँ और कीटनाशी साबुन या पंजीकृत माइटनाशी लगाएँ।'],
  },
  'Tomato___Target_Spot': {
    en: ['Target spot', 'Brown spots with faint concentric rings on leaves and sunken spots on fruit.', 'Improve airflow, remove debris, rotate crops and apply a registered fungicide if it spreads.'],
    es: ['Mancha diana', 'Manchas pardas con anillos tenues en hojas y manchas hundidas en frutos.', 'Mejore la ventilación, retire restos, rote y aplique un fungicida autorizado si se extiende.'],
    fr: ['Corynesporiose (tache cible)', 'Taches brunes à anneaux discrets sur les feuilles, taches creuses sur les fruits.', 'Aérez, retirez les débris, faites des rotations et traitez avec un fongicide homologué si elle s’étend.'],
    hi: ['टारगेट स्पॉट', 'पत्तियों पर हल्के छल्लों वाले भूरे धब्बे और फलों पर धँसे धब्बे।', 'हवा का संचार बढ़ाएँ, अवशेष हटाएँ, फसल चक्र अपनाएँ और फैलने पर पंजीकृत फफूंदनाशी लगाएँ।'],
  },
  'Tomato___Tomato_Yellow_Leaf_Curl_Virus': {
    en: ['Yellow leaf curl virus', 'Small leaves curling upward with yellow margins; stunted plants that set little fruit.', 'No cure. Remove infected plants, control whiteflies, use insect netting and grow resistant varieties.'],
    es: ['Virus del rizado amarillo (cuchara)', 'Hojas pequeñas enrolladas hacia arriba con bordes amarillos; plantas enanas con poco fruto.', 'Sin cura. Retire las plantas infectadas, controle la mosca blanca, use mallas y cultive variedades resistentes.'],
    fr: ['Virus des feuilles jaunes en cuillère', 'Petites feuilles enroulées vers le haut à bord jaune ; plants nains peu productifs.', 'Aucun remède. Arrachez les plants atteints, maîtrisez les aleurodes, posez des filets et cultivez des variétés résistantes.'],
    hi: ['पीला पत्ती मोड़ विषाणु', 'ऊपर की ओर मुड़ी, पीले किनारे वाली छोटी पत्तियाँ; बौने पौधे और कम फल।', 'कोई इलाज नहीं। संक्रमित पौधे हटाएँ, सफ़ेद मक्खी नियंत्रित करें, कीट-जाली लगाएँ और प्रतिरोधी किस्में उगाएँ।'],
  },
  'Tomato___Tomato_mosaic_virus': {
    en: ['Tomato mosaic virus', 'Mottled light and dark green leaves, sometimes narrow or distorted.', 'No cure. Remove infected plants, wash hands and tools, avoid tobacco contact and use resistant varieties and clean seed.'],
    es: ['Virus del mosaico del tomate', 'Hojas con mosaico verde claro y oscuro, a veces estrechas o deformes.', 'Sin cura. Retire las plantas, lave manos y herramientas, evite el contacto con tabaco y use variedades resistentes y semilla sana.'],
    fr: ['Virus de la mosaïque de la tomate', 'Feuilles marbrées de vert clair et foncé, parfois étroites ou déformées.', 'Aucun remède. Éliminez les plants atteints, lavez mains et outils, évitez le contact avec le tabac et utilisez des variétés résistantes et des semences saines.'],
    hi: ['टमाटर मोज़ेक विषाणु', 'हल्के-गहरे हरे चितकबरे पत्ते, कभी संकरे या विकृत।', 'कोई इलाज नहीं। संक्रमित पौधे हटाएँ, हाथ और औज़ार धोएँ, तंबाकू के संपर्क से बचें और प्रतिरोधी किस्में तथा स्वच्छ बीज लें।'],
  },
};
