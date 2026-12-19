# Função interna. A posição é o centro do mosaico de entrada.
function pargo/paisagem
function pargo/protecao
function pargo/guias
setworldspawn ~ ~ ~
tag @s add pargo_autor
tellraw @s {"rawtext":[{"text":"Confere a torre, dois pátios e três guias. Desliga o World Builder para testar a visita."}]}
