# Executar no mosaico central. Não duplicar os NPCs em caso de repetição.
execute positioned ~ ~ ~3 unless entity @e[type=npc,r=1] run summon npc Lia ~ ~ ~
execute positioned ~ ~ ~3 run tag @e[type=npc,r=1,c=1] add pargo_lia
execute positioned ~-3 ~ ~8 unless entity @e[type=npc,r=1] run summon npc Rui ~ ~ ~
execute positioned ~-3 ~ ~8 run tag @e[type=npc,r=1,c=1] add pargo_rui
execute positioned ~ ~ ~17 unless entity @e[type=npc,r=1] run summon npc Eva ~ ~ ~
execute positioned ~ ~ ~17 run tag @e[type=npc,r=1,c=1] add pargo_eva
function pargo/conversas
