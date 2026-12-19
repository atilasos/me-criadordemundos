# Executar uma vez, a solo, de pé no solo de um mundo plano novo.
execute if entity @s[tag=pargo_autor] run tellraw @s {"rawtext":[{"text":"Já usaste a preparação neste mundo. Usa uma cópia limpa para recomeçar."}]}
execute if entity @s[type=player,tag=!pargo_autor] at @s align xyz positioned ~0.5 ~ ~0.5 run function pargo/montar
