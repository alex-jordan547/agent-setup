# rec-lib.sh : fonctions de tournage d'un onglet Dia (source ce fichier, après avoir fixé T et OUT).
#   T=<préfixe de l'onglet dans `cdp.mjs list`>  OUT=<dossier des prises>  source rec-lib.sh
# Règles : l'onglet doit rester VISIBLE pendant la prise (onglet en arrière-plan = aucune image) ; masquer le nom du club
# et le pseudo avant de filmer (mask), retirer le masque après (unmask) ; un seul screencast tenu par prise (rec.mjs).
S=${${(%):-%x}:A:h:h}
# Mac : Dia. PC (WSL) : le Chrome Windows « Chrome CDP » (profil à part, jamais de fenêtre Autoriser),
# lancé par `schtasks.exe /run /tn "Chrome CDP"` et joignable grâce au réseau WSL « mirrored ».
[[ -z $CDP_PORT_FILE ]] && grep -qi microsoft /proc/version 2>/dev/null && CDP_PORT_FILE=/mnt/c/Users/admin/AppData/Local/ChromeCDP/DevToolsActivePort
export CDP_PORT_FILE="${CDP_PORT_FILE:-$HOME/Library/Application Support/Dia/User Data/DevToolsActivePort}"
CDP=~/.agents/skills/chrome-cdp/scripts/cdp.mjs
c(){ node $CDP "$@"; }
# flou CSS sur les données personnelles visibles (Web App EA : nom du club, pseudo) ; ajouter les sélecteurs d'un autre site
MASK_CSS=${MASK_CSS:-".view-navbar-clubinfo-name,.tileContent .username{filter:blur(8px)!important}"}
mask(){ c eval $T "(()=>{let s=document.getElementById('rec-mask');if(!s){s=document.createElement('style');s.id='rec-mask';document.head.appendChild(s)}s.textContent='$MASK_CSS';return 'masked'})()" >/dev/null; }
unmask(){ c eval $T '(()=>{document.getElementById("rec-mask")?.remove();return 1})()' >/dev/null; }
front(){ c evalraw $T Page.bringToFront >/dev/null; v=$(c eval $T 'document.visibilityState'); [ "$v" = "visible" ] || { echo "ONGLET CACHÉ : la prise serait vide"; return 1; }; }
rec_start(){ mkdir -p $OUT; rm -rf $OUT/take-$1; node $S/tools/rec.mjs $T $OUT/take-$1 > $OUT/rec-$1.log 2>&1 & sleep 2; }
rec_stop(){ touch $OUT/take-$1/STOP; sleep 1.5; tail -1 $OUT/rec-$1.log; (cd $OUT && zsh $S/tools/encode.sh take-$1 $1.mp4 | tail -1); }
# clic sur l'élément dont le texte vaut exactement $1 (le dernier visible), par coordonnées
tclk(){ xy=$(c eval $T "(()=>{const e=[...document.querySelectorAll('*')].filter(e=>e.offsetParent&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()==='$1'));const x=e[e.length-1];if(!x)return '';x.scrollIntoView({block:'nearest'});const r=x.getBoundingClientRect();return Math.round(r.x+r.width/2)+' '+Math.round(r.y+r.height/2)})()"); [ -z "$xy" ] && { echo "introuvable: $1"; return 1; }; c clickxy $T ${=xy} >/dev/null; }
# clic sur le dernier bouton visible dont le texte correspond à l'expression $1
btn(){ xy=$(c eval $T "(()=>{const b=Array.from(document.querySelectorAll('button')).filter(b=>b.offsetParent&&new RegExp('$1').test(b.innerText.replace(/\\s+/g,' ').trim()));const x=b[b.length-1];if(!x)return '';x.scrollIntoView({block:'nearest'});const r=x.getBoundingClientRect();return Math.round(r.x+r.width/2)+' '+Math.round(r.y+r.height/2)})()"); [ -z "$xy" ] && { echo "bouton introuvable: $1"; return 1; }; c clickxy $T ${=xy} >/dev/null; }
btns(){ c eval $T '(()=>JSON.stringify([...document.querySelectorAll("button")].filter(b=>b.offsetParent).map(b=>b.innerText.replace(/\s+/g," ").trim()).filter(Boolean)))()'; }
txt(){ c eval $T "document.body.innerText.replace(/\\n+/g,' | ').slice(${2:-0},${1:-600})"; }
shot(){ c shot $T $OUT/$1.png >/dev/null && echo $OUT/$1.png; }
