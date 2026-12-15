# Moment d'activité de chaque espèce, pour le mode Jour / Nuit de mue : 'jour', 'nuit' ou 'les-deux'.
# Les espèces « les deux » restent pleines dans les deux modes. Par défaut : reptiles le jour, amphibiens la nuit.
NUIT = {
    'hemidactylus-turcicus', 'euleptes-europaea',  # geckos nocturnes
    'bufo-bufo', 'bufo-spinosus', 'epidalea-calamita', 'bufotes-viridis', 'alytes-obstetricans',
    'discoglossus-pictus', 'discoglossus-sardus', 'pelobates-cultripes', 'pelobates-fuscus', 'pelodytes-punctatus',
    'hyla-arborea', 'hyla-meridionalis', 'hyla-sarda', 'rana-temporaria', 'rana-dalmatina', 'rana-arvalis', 'rana-pyrenaica',
    'salamandra-salamandra', 'salamandra-corsica', 'speleomantes-strinatii', 'euproctus-montanus', 'calotriton-asper',
}
LES_DEUX = {
    'tarentola-mauritanica',  # chasse sous les lampadaires mais se chauffe aussi au soleil
    'anguis-fragilis',  # surtout au crépuscule et après la pluie
    'coronella-girondica',  # crépusculaire
    'vipera-aspis',  # crépusculaire en plein été
    'pelophylax-ridibundus', 'pelophylax-lessonae', 'pelophylax-esculentus', 'pelophylax-perezi',  # grenouilles vertes : au soleil le jour, chantent la nuit
    'lithobates-catesbeianus', 'xenopus-laevis', 'bombina-variegata',
    'salamandra-atra',  # sort de jour par temps de pluie
    'ichthyosaura-alpestris', 'lissotriton-helveticus', 'lissotriton-vulgaris', 'triturus-cristatus', 'triturus-marmoratus',  # tritons : visibles de jour dans les mares
}


def activite(sid, groupe):
    if sid in NUIT: return 'nuit'
    if sid in LES_DEUX: return 'les-deux'
    return 'jour'
