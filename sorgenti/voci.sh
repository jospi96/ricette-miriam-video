cd /home/claude/corto/voice
for e in febbre mamma2 parigi corso mondo pasqua libro ristorante festa stella nozze spiaggia master camper; do [ -f LN/$e.ok ] || EPS=$e bash lunghe.sh; done; echo VOCI FINITE
