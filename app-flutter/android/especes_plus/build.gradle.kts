// Pack d'espèces « plus » : photos des espèces en option, livrées à la demande par Google Play.
// Le contenu (src/main/assets/pack/) est copié par « node app-flutter/donnees.js » (jamais versionné).
plugins {
    id("com.android.asset-pack")
}

assetPack {
    packName.set("especes_plus")
    dynamicDelivery {
        deliveryType.set("on-demand")
    }
}
