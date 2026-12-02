#!/bin/sh
# Déclinaisons allégées des photos de la page d'accueil, servies par l'attribut srcset.
# L'original n'est jamais modifié : les déclinaisons sont créées à côté de lui.
#
#   scripts/photos-home.sh vignette images/chemin/photo.webp [autre photo...]
#       Vignettes de la grille « Sur le terrain » : recadrage centré au format 3:4 (celui de la grille),
#       en 480 et 800 px de large -> photo-vignette-480.webp et photo-vignette-800.webp
#
#   scripts/photos-home.sh largeurs 640,1080 images/photo.webp [autre photo...]
#       Même cadrage que l'original, aux largeurs demandées -> photo-640.webp et photo-1080.webp
#
# Une photo plus étroite que la largeur demandée n'est pas agrandie : la déclinaison est faite
# à sa largeur réelle, et son nom porte cette largeur. Le script affiche chaque fichier créé
# avec ses dimensions, à reporter dans srcset, width et height.
# Outils : cwebp (brew install webp) et sips (fourni avec macOS).
set -eu

QUALITE=80

dimension() { sips -g "$1" "$2" | awk '/pixel/ { print $2 }'; }

# decliner <photo> <suffixe> <largeurs séparées par des virgules> <recadrage 3:4 : oui ou non>
decliner() {
    photo=$1; suffixe=$2; largeurs=$3; recadrer=$4
    base=${photo%.*}
    largeur=$(dimension pixelWidth "$photo")
    hauteur=$(dimension pixelHeight "$photo")

    # Zone gardée : toute la photo, ou la plus grande zone 3:4 centrée.
    zone_l=$largeur; zone_h=$hauteur; zone_x=0; zone_y=0
    if [ "$recadrer" = oui ]; then
        if [ $((largeur * 4)) -gt $((hauteur * 3)) ]; then
            zone_l=$((hauteur * 3 / 4)); zone_x=$(((largeur - zone_l) / 2))
        else
            zone_h=$((largeur * 4 / 3)); zone_y=$(((hauteur - zone_h) / 2))
        fi
    fi

    faites=""
    for demandee in $(echo "$largeurs" | tr ',' ' '); do
        cible=$demandee
        [ "$cible" -gt "$zone_l" ] && cible=$zone_l
        case " $faites " in *" $cible "*) continue ;; esac
        faites="$faites $cible"

        sortie="${base}${suffixe}-${cible}.webp"
        cwebp -quiet -q "$QUALITE" -crop "$zone_x" "$zone_y" "$zone_l" "$zone_h" -resize "$cible" 0 "$photo" -o "$sortie"
        echo "$sortie  $(dimension pixelWidth "$sortie") x $(dimension pixelHeight "$sortie")  $(($(wc -c < "$sortie") / 1024)) Ko"
    done
}

mode=${1:-}
case "$mode" in
    vignette)
        shift
        for photo in "$@"; do decliner "$photo" "-vignette" "480,800" oui; done
        ;;
    largeurs)
        largeurs=${2:?"largeurs manquantes, par exemple 640,1080"}
        shift 2
        for photo in "$@"; do decliner "$photo" "" "$largeurs" non; done
        ;;
    *)
        sed -n '2,15p' "$0" | sed 's/^# \{0,1\}//'
        exit 1
        ;;
esac
