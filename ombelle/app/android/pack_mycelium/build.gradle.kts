// mycelium dans ombelle : données, photos et schémas, livrés à la demande par Google Play.
// Le contenu (src/main/assets/mycelium/) est copié par ombelle/preparer_packs.sh (jamais versionné).
plugins {
    id("com.android.asset-pack")
}

assetPack {
    packName.set("pack_mycelium")
    dynamicDelivery {
        deliveryType.set("on-demand")
    }
}
