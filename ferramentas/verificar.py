"""Verificações estáticas do cenário e do pacote. Não simula o motor Bedrock."""
import json
import re
import unittest
from collections import deque
from itertools import product
from uuid import UUID
from zipfile import ZipFile

from empacotar import PACK, SAIDA, ficheiros


def comandos(nome):
    caminho = PACK / "functions" / "pargo" / (nome + ".mcfunction")
    return [s for s in caminho.read_text(encoding="utf-8").splitlines()
            if s and not s.startswith("#")]


def relativo(s):
    if not re.fullmatch(r"~(-?\d+)?", s):
        raise ValueError(f"Coordenada inesperada {s}")
    return int(s[1:] or 0)


def grelha():
    mundo = {}
    for linha in comandos("paisagem") + comandos("protecao"):
        op, *coords, bloco = linha.split()
        if op != "fill" or len(coords) != 6 or not bloco.startswith("minecraft:"):
            raise ValueError(linha)
        x, y, z, X, Y, Z = map(relativo, coords)
        if not (-15 <= x <= X <= 15 and -3 <= y <= Y <= 13 and -3 <= z <= Z <= 28):
            raise ValueError(linha)
        for pos in product(range(x, X+1), range(y, Y+1), range(z, Z+1)):
            mundo[pos] = bloco.split(":")[1]
    return mundo


def vizinhos(x, z):
    return [(x+1, z), (x-1, z), (x, z+1), (x, z-1)]


class Verificar(unittest.TestCase):
    def setUp(self):
        self.m = grelha()

    def test_pacote(self):
        with ZipFile(SAIDA) as pacote:
            self.assertIsNone(pacote.testzip())
            self.assertCountEqual(pacote.namelist(), [p.relative_to(PACK).as_posix() for p in ficheiros()])
            for p in ficheiros():
                self.assertEqual(pacote.read(p.relative_to(PACK).as_posix()), p.read_bytes())
            dados = json.loads(pacote.read("manifest.json"))
            modulo, = dados["modules"]
            self.assertEqual(modulo["type"], "data")
            self.assertNotEqual(UUID(dados["header"]["uuid"]), UUID(modulo["uuid"]))
            self.assertEqual(modulo["version"], dados["header"]["version"])

    def test_chamadas(self):
        visitadas = set()

        def visitar(nome, pais):
            self.assertNotIn(nome, pais)
            visitadas.add(nome)
            for linha in comandos(nome):
                self.assertFalse(linha.startswith("/"))
                if "function " in linha:
                    filha = linha.split("function pargo/")[1]
                    visitar(filha, pais + [nome])

        visitar("preparar", [])
        self.assertEqual(visitadas, {p.stem for p in ficheiros() if p.suffix == ".mcfunction"})
        self.assertIn("tag=!pargo_autor", comandos("preparar")[-1])
        self.assertIn("tag @s add pargo_autor", comandos("montar"))

    def test_areas_e_contornos(self):
        for bloco, dimensoes, perimetro in [("gold_block", (4, 3), 14), ("diamond_block", (6, 2), 16)]:
            piso = {(x, z) for (x, y, z), b in self.m.items() if b == bloco and y == -1}
            self.assertEqual(len(piso), 12)
            self.assertEqual(tuple(len(set(eixo)) for eixo in zip(*piso)), dimensoes)
            self.assertEqual(sum(v not in piso for p in piso for v in vizinhos(*p)), perimetro)
        self.assertEqual(max(y for x, y, z in self.m) + 1, 14)
        self.assertEqual(self.m[0, 11, 17], "sea_lantern")

    def test_oficinas_e_protecao(self):
        oficinas = {(x, z) for x in range(-12, 13) for z in range(6, 12) if abs(x) >= 5}
        self.assertEqual(len(oficinas), 2 * 8 * 6)
        for x, z in product(range(-15, 16), range(-3, 23)):
            if (x, z) in oficinas:
                self.assertEqual(self.m[x, -2, z], "allow")
                self.assertIn(self.m[x, -1, z], {"quartz_block", "iron_block"})
                self.assertNotIn((x, 0, z), self.m)
            else:
                self.assertEqual(self.m[x, -2, z], "deny")

    def test_percurso_e_guias(self):
        self.assertEqual(self.m[0, -1, 0], "obsidian")
        guias = {}
        for cmd in comandos("guias"):
            if "summon npc" in cmd:
                x, y, z = map(relativo, cmd.split()[2:5])
                self.assertEqual(y, 0)
                guias[cmd.split("summon npc ")[1].split()[0]] = (x, z)
        self.assertEqual(guias, {"Lia": (0, 3), "Rui": (-3, 8), "Eva": (0, 17)})
        # Procurar caminhos a pé com dois blocos livres, sem atravessar NPCs.
        livres = {(x, z) for x in range(-14, 15) for z in range(-3, 22)
                  if self.m.get((x, -1, z), "air") != "air"
                  and all(self.m.get((x, y, z), "air") == "air" for y in (0, 1))}
        self.assertTrue(set(guias.values()) <= livres)
        fila = deque([(0, 0)])
        visita = set()
        while fila:
            p = fila.popleft()
            if p not in visita and p in livres and p not in guias.values():
                visita.add(p)
                fila.extend(vizinhos(*p))
        for ponto in guias.values():
            self.assertTrue(visita.intersection(vizinhos(*ponto)))
        self.assertTrue({(-9, 8), (9, 8), (-7, 17), (7, 17), (0, 21)} <= visita)

    def test_conversas(self):
        cenas = json.loads((PACK / "dialogue/scene.json").read_text(encoding="utf-8"))
        cenas = cenas["minecraft:npc_dialogue"]["scenes"]
        self.assertEqual(len(cenas), 3)
        ligacoes = comandos("conversas")
        self.assertEqual({c["scene_tag"] for c in cenas}, {"pargo_lia", "pargo_rui", "pargo_eva"})
        for cena in cenas:
            nome = cena["scene_tag"]
            self.assertIn(f"dialogue change @e[type=npc,tag={nome},r=32,c=1] {nome}", ligacoes)
            self.assertTrue(any(c.endswith(" add " + nome) for c in comandos("guias")))
            self.assertEqual(len(cena["buttons"]), 2)
            for botao in cena["buttons"]:
                self.assertLessEqual(len(botao["name"]), 12)
                for cmd in botao["commands"]:
                    acao, alvo, dados = cmd.split(" ", 2)
                    self.assertIn(acao, ("/title", "/tellraw"))
                    self.assertEqual(alvo, "@initiator")
                    if acao == "/tellraw":
                        self.assertTrue(json.loads(dados)["rawtext"][0]["text"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
