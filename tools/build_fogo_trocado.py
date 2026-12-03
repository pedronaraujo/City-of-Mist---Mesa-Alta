"""Gera o JSON-fonte da aventura Fogo Trocado (Adventure) para o sistema city-of-mist.

Uso: python3 tools/build_fogo_trocado.py && node tools/pack.mjs
"""
import hashlib, json, os, re, unicodedata
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CASE = "fogo-trocado"
MOD = "modules/mesa-alta"
AS = f"{MOD}/assets/{CASE}"
OUT = os.path.join(ROOT, "src", "packs", CASE)
STATS = {"systemId": "city-of-mist", "systemVersion": "4.5.3", "coreVersion": "13.351",
         "createdTime": 1795600000000, "modifiedTime": 1795600000000, "lastModifiedBy": None,
         "compendiumSource": None, "duplicateSource": None}


def gid(*parts):
    h = hashlib.sha1(("fogotrocado|" + "|".join(parts)).encode()).hexdigest()
    alpha = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    n = int(h, 16)
    s = ""
    for _ in range(16):
        n, r = divmod(n, 62)
        s += alpha[r]
    return s


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


# ------------------------------------------------------------------ pastas
def folder(name, typ, color, parent=None):
    return {"_id": gid("folder", typ, name, parent or ""), "name": name, "type": typ, "folder": parent, "sorting": "a",
            "sort": 0, "color": color, "description": "", "flags": {}, "_stats": STATS}


# Pasta do caso (cor própria do caso) com subpastas de cor padrão, iguais em todos os casos da Mesa Alta
CASE_COLOR = "#d4572a"
SUB = {"adv": ("Adversários", "#a8195f"), "npc": ("NPCs", "#0e6f78"), "amb": ("Ambientação", "#2b2540"), "map": ("Battlemaps", "#3a5a9c")}
ROOT_F = {"Actor": folder("Fogo Trocado", "Actor", CASE_COLOR), "Scene": folder("Fogo Trocado", "Scene", CASE_COLOR)}
F = {
    "adv": folder(SUB["adv"][0], "Actor", SUB["adv"][1], ROOT_F["Actor"]["_id"]),
    "npc": folder(SUB["npc"][0], "Actor", SUB["npc"][1], ROOT_F["Actor"]["_id"]),
    "amb": folder(SUB["amb"][0], "Scene", SUB["amb"][1], ROOT_F["Scene"]["_id"]),
    "map": folder(SUB["map"][0], "Scene", SUB["map"][1], ROOT_F["Scene"]["_id"]),
    "jou": folder("Fogo Trocado", "JournalEntry", CASE_COLOR),
}


# ------------------------------------------------------------------ atores
def spectrum(owner, name, tier):
    return {"_id": gid(owner, "sp", name), "name": name, "type": "spectrum", "img": "icons/svg/target.svg",
            "system": {"description": "", "locked": False, "version": "1", "free_content": False,
                       "locale_name": "", "systemName": "", "sourceBook": "", "maxTier": tier},
            "effects": [], "folder": None, "sort": 0, "ownership": {"default": 0}, "flags": {}, "_stats": STATS}


def move(owner, sub, name, text, hide=False):
    return {"_id": gid(owner, "mv", sub, name), "name": name, "type": "gmmove", "img": "icons/svg/item-bag.svg",
            "system": {"description": text, "locked": False, "version": "1", "free_content": False, "locale_name": "",
                       "systemName": "", "sourceBook": "", "subtype": sub, "taglist": [], "statuslist": [],
                       "hideName": hide, "header": "symbols" if hide else "text", "superMoveId": ""},
            "effects": [], "folder": None, "sort": 0, "ownership": {"default": 0}, "flags": {}, "_stats": STATS}


def actor(key, name, fold, token, portrait=None, mythos="", logos="", short="", bio="", spectra=(), moves=(),
          collective=0, disposition=-1):
    aid = gid("actor", key)
    img = f"{AS}/retratos/{portrait}.webp" if portrait else f"{AS}/tokens/{token}.webp"
    items = [spectrum(key, n, t) for n, t in spectra] + [move(key, *m) for m in moves]
    return {
        "_id": aid, "name": name, "type": "threat", "img": img, "folder": F[fold]["_id"], "sort": 0,
        "system": {"locked": False, "biography": bio, "description": "", "short_description": short, "gmnotes": "",
                   "crewThemes": [], "version": "1", "alias": "?????", "useAlias": False, "finalized": False,
                   "mythos": mythos, "logos": logos, "age": 0, "residence": "", "pronouns": "",
                   "is_template": False, "template_ids": [], "collectiveSize": collective,
                   "defaultTags": [], "defaultStatuses": []},
        "prototypeToken": {
            "name": name.split(" — ")[0].split(" (")[0], "displayName": 20, "actorLink": collective == 0,
            "appendNumber": collective > 0,
            "texture": {"src": f"{AS}/tokens/{token}.webp", "scaleX": 1, "scaleY": 1, "fit": "contain"},
            "width": 1, "height": 1, "lockRotation": True, "disposition": disposition, "displayBars": 0,
            "sight": {"enabled": True, "range": 0, "visionMode": "basic"}, "ring": {"enabled": False}},
        "items": items, "effects": [], "ownership": {"default": 0}, "flags": {}, "_stats": STATS}


def P(*paras):
    return "".join(f"<p>{x}</p>" for x in paras)


ACTORS = [
    actor("angelo", "Ângelo Varma — Agni", "adv", "angelo-varma", "angelo-varma", "Agni",
          "O faz-tudo da Mesa Alta", "Queima os negócios corruptos da Mesa. Chefe da Sessão 2.",
          P("Homem negro de quarenta e poucos anos, cabeça raspada, terno barato. Adotado pelos Varma ainda menino. Por quinze anos levou as oferendas da Mesa até os deuses e nunca teve cadeira.",
            "<strong>Quer:</strong> que a Mesa sinta o preço do que ele carregou, e que o irmão o veja de igual para igual.",
            "<strong>Tem:</strong> o terceiro celular de Vicente (presente de \"um amigo da Mesa\", Lucas Laufer) e a lista de cada negócio sujo.",
            "<strong>Trava:</strong> Convencido fica em 2 sem o laudo do IML ou a prova do fogo falso. Vencido sem morrer e confrontado com a marca, vira aliado no apagão.",
            "<em>“Aquele fogo não era meu. Meu fogo sabe o nome do que come.”</em>"),
          [("Ferido", 6), ("Convencido", 4)],
          [("custom", "Fogo que escolhe", "As chamas de $name só comem o que é corrupto: cofres, arquivos, servidores. Quase nunca pessoas."),
           ("custom", "As três chamas (Fase 2)", "Com Ferido 4, $name assume a forma das três chamas e age duas vezes por rodada."),
           ("hard", "Incendiar o chão", "[queimado-2] em todos ao redor."),
           ("hard", "Explodir um contêiner", "Um contêiner explode e muda o terreno da luta."),
           ("hard", "Fogo que devora", "Uma tag de história de um PJ queima e fica inútil até o fim da cena."),
           ("soft", "Cercar com fogo", "Um anel de chamas separa um PJ do grupo.", True),
           ("soft", "Queimar uma prova", "A prova na mão de um PJ começa a arder.", True),
           ("soft", "Sumir na fumaça", "$name some na fumaça e reaparece em outro ponto.", True)], disposition=0),
    actor("ivo", "Ivo Varma — Indra", "adv", "ivo-varma", "ivo-varma", "Indra",
          "Dono da Varma Vajra, membro da Mesa Alta", "Matou Vicente e pôs o fogo falso. Perigo social.",
          P("Irmão mais velho, filho de sangue dos Varma, família de origem indiana. Grisalho, sempre de capa de chuva. Aparece na TV a cada tragédia como o homem que salva.",
            "<strong>Tem:</strong> o vajra (uma arma de choque feita por Tobias), a equipe de choque e as câmeras.",
            "<strong>Trava:</strong> Desmascarado fica em 3 até os PJs terem o terceiro celular e o laudo. Atacá-lo em público sobe a Reputação de Herói dele: ele vira mártir.",
            "<em>“A Cidade dorme tranquila porque alguém fica acordado. Esse alguém sou eu.”</em>"),
          [("Desmascarado", 5)],
          [("custom", "Herói da Cidade", "Atacar $name diante das câmeras o fortalece: a Cidade vê um herói atacado."),
           ("hard", "Comprar o silêncio", "$name compra o silêncio de um aliado dos PJs."),
           ("hard", "A imprensa", "$name joga a imprensa contra os PJs: [desacreditado-2]."),
           ("hard", "O vajra", "Um toque da arma de choque: [atordoado-3]."),
           ("soft", "Oferecer um favor", "$name oferece dinheiro e proteção antes de pedir.", True),
           ("soft", "Falar do irmão", "$name muda de assunto para o irmão.", True)], disposition=0),
    actor("nadja", "Nadja Serpa — a naga", "adv", "nadja-serpa", "nadja-serpa", "Takshaka",
          "Cambista do porto, cúmplice do desvio", "Suspeita plantada. Chefe da Sessão 1.",
          P("Mulher de origem chinesa, magra, olhos que não piscam, anéis em todos os dedos. Por sua casa de câmbio passou cada centavo desviado por Vicente. Tem certeza de que é a próxima a morrer.",
            "<strong>Poupada:</strong> revela o caminho do dinheiro: os desvios passavam pelas empresas de Ivo.",
            "<em>“Eu saí de um incêndio uma vez. Não vou queimar agora.”</em>"),
          [("Ferido", 5), ("Encurralado", 4)],
          [("custom", "Elemento dela", "Na água, $name some e volta sempre por trás. Ela aplica [afogado-3] em quem arrasta."),
           ("custom", "Troca de pele (Fase 2)", "Com Ferido 3, $name troca de pele, apaga 2 marcas e o esgoto inunda."),
           ("hard", "Bote do fundo", "Mordida venenosa: [envenenado-2]."),
           ("hard", "Para a correnteza", "Arrasta alguém para a correnteza."),
           ("hard", "Enrolar e esmagar", "[imobilizado-3]."),
           ("soft", "Sumir no escuro", "$name mergulha e some.", True),
           ("soft", "Derrubar uma comporta", "Uma comporta cai e separa o grupo.", True),
           ("soft", "Soltar o dinheiro", "Notas boiando para todo lado distraem os PJs.", True)], disposition=-1),
    actor("vritra", "Vritra — o apagão", "adv", "vritra", None, "Vritra",
          "O luto de Tobias que represa a Cidade", "Chefe da Sessão 3, com Tobias no centro.",
          P("O escuro tem peso e corpo, e engole tudo o que brilha. Para os dormentes, é um apagão histórico com falta d'água.",
            "<strong>Quatro caminhos:</strong> unir os irmãos (vapor e espuma), acalmar Tobias, destruir o Mythos (vitória amarga) ou Prometeu devolver a luz.",
            "<em>“Se a Cidade não devolve meu filho, por que eu devolveria a luz dela?”</em>"),
          [("Represado", 8), ("Irmãos Unidos", 4), ("Luto Acalmado", 4), ("Mythos Partido", 5), ("Luz Devolvida", 4)],
          [("custom", "A serpente se ergue (Fase 2)", "Com Represado 4, todo dano dos PJs cai 1, a menos que venha do caminho escolhido."),
           ("hard", "Apagar a luz", "Um PJ fica sem luz: tags visuais não valem na cena."),
           ("hard", "Sugar o fôlego", "[exausto-3]."),
           ("hard", "Engolir um aliado", "Um aliado NPC some na escuridão."),
           ("soft", "Cortar uma saída", "Uma saída desaparece no escuro.", True),
           ("soft", "Separar o grupo", "O escuro separa o grupo.", True),
           ("soft", "A Cidade pisca", "A Cidade inteira pisca.", True)], disposition=-1),
    actor("equipe", "Equipe de choque de Ivo", "adv", "equipe-de-choque", None, "", "Seguranças da Varma Vajra",
          "Escaramuças em 1.2, 2.2, 2.5 e 3.3.",
          P("Escudos, armas de choque, disciplina. Na 2.5, chegam com ordem de não deixar testemunhas.",
            "<em>“Ordem do senhor Varma. Área isolada.”</em>"),
          [("Ferido", 3), ("Dispersos", 3)],
          [("hard", "Choque que derruba", "[atordoado-2]."),
           ("hard", "Parede de escudos", "Formam uma parede de escudos e fecham a passagem."),
           ("soft", "Reforço", "Chamam reforço pelo rádio.", True),
           ("soft", "Isolar a área", "Isolam a área com fita e viaturas.", True)], collective=2),
    actor("saqueadores", "Saqueadores no apagão", "adv", "saqueadores", None, "", "Multidão na Cidade às escuras",
          "Cena 3.3.", P("A Névoa os protege: ninguém lembra de nada amanhã.", "<em>“Sem luz, sem câmera, sem dono.”</em>"),
          [("Ferido", 2)],
          [("hard", "Cercar", "Cercam um PJ e arrancam um item."),
           ("soft", "Pânico", "Espalham pânico.", True), ("soft", "Bloquear a rua", "Bloqueiam a rua.", True)],
          collective=3, disposition=0),
    actor("mesa", "A Mesa Alta", "adv", "mesa", None, "", "O clube dos deuses",
          "Perigo social da cena 3.5.",
          P("<strong>Trava:</strong> Convencida só pode completar na cena 3.5 Amanhecer. Com a verdade provada, troca os irmãos: Ângelo ganha o lugar de Ivo. Sem provas, Ivo fica, mas vigiado.",
            "<em>“Um de vocês mentiu para os deuses. A Cidade já sabe qual.”</em>"),
          [("Convencida", 4)], [], disposition=0),
]
NPCS = [
    ("tobias", "Tobias Trindade — Tvashtr", "tobias-trindade", "tobias-trindade", "Tvashtr", "Engenheiro, dono da Forja Trindade",
     "O contratante: “Tragam-me Agni.” Pai de Vicente. Fez o vajra de Ivo. <strong>Confiança de Tobias</strong> (relógio de 4, contado ao contrário): esconder a verdade dele tira 2 marcas. <strong>Represa de Tvashtr</strong> (oculto, 6): ao fechar, o Vritra nasce.",
     "<em>“Uma ferramenta não escolhe a mão que a usa.”</em>"),
    ("raul", "Sargento Raul Ferraz — Prometeu", "raul-ferraz", "raul-ferraz", "Prometeu (despertando)", "Bombeiro",
     "Sobreviveu a um fogo de Ângelo. Relógio de despertar oculto (aliado / instável / ameaça): marca em 1.3 e em 2.4. Desperto, sente o fogo quando ele começa.",
     "<em>“Fogo tem vontade. Esse da Galeria não tinha.”</em>"),
    ("perita", "Perita do IML", "perita", None, "", "Perita criminal",
     "Cena 2.1: revela a descarga elétrica no pescoço de Vicente.", "<em>“Queimadura? Isso aqui não é de fogo.”</em>"),
    ("lojista", "Lojista da Galeria", "lojista", None, "", "Dona de uma loja queimada",
     "Cena 1.2: a prova viva de que esse fogo comeu inocentes.", "<em>“Eu não devia nada a ninguém. Por que queimaram a minha loja?”</em>"),
    ("reporter", "Repórter de TV", "reporter", None, "", "Repórter",
     "Segue Ivo a cada tragédia. Na 3.4, suas câmeras podem desmascará-lo.", "<em>“Ivo Varma, de novo, o primeiro a chegar.”</em>"),
    ("vicente", "Vicente Trindade — Vishvarupa", "vicente", None, "Vishvarupa", "Contador da Mesa (a vítima)",
     "Desviava dinheiro dos deuses pelas empresas de Ivo. Três celulares, três livros: o oficial, o da Mesa e o secreto.",
     "<em>“Se eu cair, você cai comigo.”</em>"),
]
for key, name, tok, por, myth, logos, bio, fala in NPCS:
    ACTORS.append(actor(key, name, "npc", tok, por, myth, logos, "", P(bio, fala), disposition=0))
AID = {a["_id"]: a for a in ACTORS}
A = {k_: gid("actor", k_) for k_ in ["angelo", "ivo", "nadja", "vritra", "equipe", "saqueadores", "mesa",
                                      "tobias", "raul", "perita", "lojista", "reporter", "vicente"]}
# ------------------------------------------------------------------ cenas
def scene(key, name, fold, img, w, h, grid=100, battle=False, walls=(), lights=(), tokens=(), darkness=0.0, weather="",
          sort=0, thumb=None):
    sid = gid("scene", key)
    return {
        "_id": sid, "name": name, "folder": F[fold]["_id"], "sort": sort, "navigation": False, "navOrder": sort, "navName": "",
        "active": False, "img": None,
        "background": {"src": img, "anchorX": 0.5, "anchorY": 0.5, "offsetX": 0, "offsetY": 0, "fit": "fill",
                       "scaleX": 1, "scaleY": 1, "rotation": 0, "tint": "#ffffff", "alphaThreshold": 0},
        "foreground": None, "foregroundElevation": 20,
        "thumb": thumb or img.replace("/cenas/", "/thumbs/").replace("/mapas/", "/thumbs/mapa-"),
        "width": w, "height": h, "padding": 0, "initial": {"x": w // 2, "y": h // 2, "scale": 0.5}, "backgroundColor": "#000000",
        "grid": {"type": 0, "size": grid, "style": "solidLines", "thickness": 1, "color": "#000000", "alpha": 0.2,
                 "distance": 1, "units": "m"},
        "tokenVision": battle,
        "fog": {"exploration": battle, "overlay": None, "colors": {"explored": None, "unexplored": None}},
        "environment": {"darknessLevel": darkness, "darknessLock": False,
                        "globalLight": {"enabled": not battle, "alpha": 0.5, "bright": False, "color": None, "coloration": 1,
                                        "luminosity": 0, "saturation": 0, "contrast": 0, "shadows": 0, "darkness": {"min": 0, "max": 1}},
                        "cycle": True},
        "weather": weather, "drawings": [], "tokens": list(tokens), "lights": list(lights), "notes": [], "sounds": [],
        "regions": [], "templates": [], "tiles": [], "walls": list(walls), "playlist": None, "playlistSound": None,
        "journal": None, "journalEntryPage": None, "ownership": {"default": 0}, "flags": {}, "_stats": STATS}


def W(skey, i, pts, s, kind="wall"):
    """Polilinha em coordenadas de exibição (largura 1200) -> paredes."""
    out = []
    for j in range(len(pts) - 1):
        (x1, y1), (x2, y2) = pts[j], pts[j + 1]
        c = [round(x1 * s), round(y1 * s), round(x2 * s), round(y2 * s)]
        see = 0 if kind in ("glass", "rail") else 20
        out.append({"_id": gid(skey, "w", str(i), str(j)), "c": c, "move": 20, "sight": see, "light": see,
                    "sound": 0 if kind in ("glass", "rail") else 20, "door": {"door": 1, "secret": 2}.get(kind, 0), "ds": 0,
                    "dir": 0, "threshold": {"light": None, "sight": None, "sound": None, "attenuation": False}, "flags": {}})
    return out


def walls(skey, s, spec):
    out = []
    for i, (kind, pts) in enumerate(spec):
        out += W(skey, i, pts, s, kind)
    return out


def L(skey, i, x, y, s, dim, bright, color, alpha=0.2, anim=None):
    return {"_id": gid(skey, "l", str(i)), "x": round(x * s), "y": round(y * s), "rotation": 0, "walls": True, "vision": False,
            "elevation": 0, "hidden": False,
            "config": {"negative": False, "priority": 0, "alpha": alpha, "angle": 360, "bright": bright, "color": color,
                       "coloration": 1, "dim": dim, "attenuation": 0.5, "luminosity": 0.5, "saturation": 0, "contrast": 0,
                       "shadows": 0, "animation": {"type": anim, "speed": 3, "intensity": 3, "reverse": False},
                       "darkness": {"min": 0, "max": 1}}, "flags": {}}


def T(skey, i, akey, x, y, s, grid, hidden=False):
    a = AID[A[akey]]
    pt = a["prototypeToken"]
    return {"_id": gid(skey, "t", str(i)), "name": pt["name"], "actorId": a["_id"], "actorLink": pt["actorLink"],
            "x": round(x * s - grid / 2), "y": round(y * s - grid / 2), "elevation": 0, "width": 1, "height": 1,
            "texture": dict(pt["texture"]), "hidden": hidden, "disposition": pt["disposition"], "displayName": 20,
            "displayBars": 0, "lockRotation": True, "rotation": 0, "alpha": 1, "locked": False,
            "sight": {"enabled": True, "range": 0, "visionMode": "basic"}, "ring": {"enabled": False},
            "delta": {}, "flags": {}}


from PIL import Image as _Img


def size_of(rel):
    return _Img.open(os.path.join(ROOT, "assets", CASE, rel)).size


SCENES = []
AMB = [("capa", "0.1 Capa", "capa-do-caso", "rain"),
       ("abertura", "0.2 Abertura", "abertura-do-caso", "rain"),
       ("cortinas", "0.3 Por trás das cortinas", "por-tras-das-cortinas", "rain"),
       ("forja", "1.1 Forja Trindade — os ganchos", "forja-trindade", ""),
       ("galeria", "1.2 Galeria Floresta — o que sobrou", "galeria-floresta", "rain"),
       ("quartel", "1.3 Quartel de bombeiros — o sobrevivente", "quartel-de-bombeiros", ""),
       ("cambio", "1.4 Casa de câmbio de Serpa", "casa-de-cambio", "rain"),
       ("esgoto", "1.5 A fuga pelo esgoto", "esgoto", ""),
       ("iml", "2.1 IML — a primeira charada", "iml", ""),
       ("apto", "2.2 Apartamento de Vicente", "apartamento-de-vicente", ""),
       ("torre", "2.3 Torre Varma — a oferta", "torre-varma", "rain"),
       ("charada", "2.4 Charada e lista", "charada-e-lista", "rain"),
       ("galpao", "2.5 Galpão alfandegário", "galpao-alfandegario", ""),
       ("forja2", "2.6 De volta à Forja", "forja-trindade", ""),
       ("apagao", "3.1 A Cidade apaga", "a-cidade-apaga", ""),
       ("prep", "3.2 Preparação", "preparacao", ""),
       ("travessia", "3.3 Travessia no escuro", "travessia-no-escuro", ""),
       ("subestacao", "3.4 Subestação Leste", "subestacao-leste", ""),
       ("amanhecer", "3.5 Amanhecer", "amanhecer", "rain"),
       ("contracapa", "Fim — Contracapa", "contracapa", "rain")]
for i, (k, n, img, wx) in enumerate(AMB):
    w, h = size_of(f"cenas/{img}.webp")
    sc = scene(k, n, "amb", f"{AS}/cenas/{img}.webp", w, h, weather=wx, sort=i * 10)
    if img == "forja-trindade":
        sc["thumb"] = f"{AS}/thumbs/forja-trindade.webp"
    SCENES.append(sc)

WARM = "#ffcc66"; AMBER = "#ffb347"; WHITE = "#ffffff"; TEAL = "#3fd0dc"; PINK = "#ff8a7a"; FIRE = "#ff7a2a"
RED = "#ff3a3a"; BLUE = "#4a7dff"; GREEN = "#d8ffd0"
s = 3520 / 1200  # mapas 3520x2352 exibidos com 1200 px


def rect(x1, y1, x2, y2):
    return ("wall", [(x1, y1), (x2, y1), (x2, y2), (x1, y2), (x1, y1)])


def vline_doors(x, y0, y1, doors):
    """Parede vertical em x, de y0 a y1, com portas (ya, yb)."""
    out, cur = [], y0
    for a, b in doors:
        out += [("wall", [(x, cur), (x, a)]), ("door", [(x, a), (x, b)])]
        cur = b
    return out + [("wall", [(x, cur), (x, y1)])]


# --- 1.2 Galeria Floresta
k = "map-galeria"
ROWS = [140, 210, 280, 350, 420, 490, 560, 610]
DOORS = [((a + b) / 2 - 14, (a + b) / 2 + 14) for a, b in zip(ROWS, ROWS[1:])]
spec = [("wall", [(395, 140), (125, 140), (125, 610), (395, 610)]),
        ("wall", [(805, 140), (1075, 140), (1075, 610), (805, 610)]),
        ("wall", [(395, 100), (580, 100)]), ("door", [(580, 100), (620, 100)]), ("wall", [(620, 100), (805, 100)]),
        ("wall", [(395, 100), (395, 140)]), ("wall", [(805, 100), (805, 140)]),
        ("rail", [(395, 612), (515, 612)]), ("door", [(515, 612), (690, 612)]), ("rail", [(690, 612), (805, 612)])]
spec += vline_doors(395, 140, 610, DOORS) + vline_doors(805, 140, 610, DOORS)
for y in ROWS[1:-1]:
    spec += [("wall", [(125, y), (395, y)]), ("wall", [(805, y), (1075, y)])]
SCENES.append(scene(k, "1.2 Galeria Floresta", "map", f"{AS}/mapas/galeria-floresta.webp", 3520, 2352,
    grid=100, battle=True, darkness=0.55, weather="rain", sort=10, walls=walls(k, s, spec),
    lights=[L(k, i, x, y, s, 3, 1, PINK, 0.25) for i, (x, y) in enumerate(
        [(427, 148), (773, 148), (427, 282), (773, 282), (427, 405), (773, 405), (428, 530), (772, 530),
         (415, 628), (786, 628), (523, 622), (677, 622), (600, 80)])],
    tokens=[T(k, 0, "equipe", 560, 660, s, 100, True), T(k, 1, "equipe", 640, 660, s, 100, True),
            T(k, 2, "lojista", 470, 560, s, 100)]))

# --- 1.5 Esgoto
k = "map-esgoto"
spec = [("wall", [(100, 250), (485, 250), (485, 335)]), ("wall", [(700, 335), (700, 250), (850, 250)]),
        ("door", [(850, 250), (890, 250)]), ("wall", [(890, 250), (1100, 250), (1100, 320)]),
        ("wall", [(100, 250), (100, 340)]), ("door", [(100, 340), (100, 540)]), ("wall", [(100, 540), (100, 645)]),
        ("wall", [(100, 645), (1135, 645), (1135, 560)])]
SCENES.append(scene(k, "1.5 A fuga pelo esgoto", "map", f"{AS}/mapas/esgoto.webp", 3520, 2352,
    grid=100, battle=True, darkness=0.7, sort=20, walls=walls(k, s, spec),
    lights=[L(k, 0, 870, 120, s, 4, 2, WARM, 0.3), L(k, 1, 1150, 385, s, 5, 2, TEAL, 0.3),
            L(k, 2, 600, 300, s, 4, 1, TEAL, 0.2, "wave"), L(k, 3, 300, 440, s, 3, 1, TEAL, 0.15, "wave"),
            L(k, 4, 900, 440, s, 3, 1, TEAL, 0.15, "wave")],
    tokens=[T(k, 0, "nadja", 600, 440, s, 100, True)]))

# --- 2.2 Apartamento de Vicente
k = "map-apto"
spec = [("wall", [(105, 95), (595, 95)]), ("door", [(595, 95), (632, 95)]), ("wall", [(632, 95), (1080, 95), (1080, 200)]),
        ("glass", [(1080, 200), (1080, 340)]), ("wall", [(1080, 340), (1080, 445), (1000, 445), (1000, 635)]),
        ("wall", [(105, 95), (105, 180)]), ("glass", [(105, 180), (105, 340)]), ("wall", [(105, 340), (105, 635)]),
        ("glass", [(105, 635), (405, 635)]), ("door", [(405, 635), (490, 635)]), ("glass", [(490, 635), (690, 635)]),
        ("door", [(690, 635), (775, 635)]), ("glass", [(775, 635), (1000, 635)]),
        ("wall", [(105, 357), (555, 357)]), ("wall", [(655, 357), (1080, 357)]),
        ("wall", [(910, 357), (910, 395)]), ("door", [(910, 395), (910, 435)]), ("wall", [(910, 435), (910, 445), (1000, 445)]),
        ("rail", [(145, 760), (975, 760)]), ("wall", [(145, 640), (145, 760)]), ("wall", [(975, 640), (975, 760)])]
spec += vline_doors(555, 95, 635, [(300, 345), (440, 485)]) + vline_doors(655, 95, 635, [(300, 345), (440, 485)])
SCENES.append(scene(k, "2.2 Apartamento de Vicente", "map", f"{AS}/mapas/apartamento-de-vicente.webp", 3520, 2352,
    grid=120, battle=True, darkness=0.5, sort=30, walls=walls(k, s, spec),
    lights=[L(k, 0, 405, 225, s, 3, 1, WARM, 0.25), L(k, 1, 503, 428, s, 3, 1, WARM, 0.25),
            L(k, 2, 1047, 180, s, 2, 1, WARM, 0.25), L(k, 3, 740, 470, s, 2, 1, WHITE, 0.2),
            L(k, 4, 612, 120, s, 2, 1, AMBER, 0.25), L(k, 5, 160, 680, s, 2, 1, WARM, 0.25),
            L(k, 6, 965, 680, s, 2, 1, WARM, 0.25), L(k, 7, 330, 20, s, 2, 1, WARM, 0.2),
            L(k, 8, 622, 20, s, 2, 1, WARM, 0.2), L(k, 9, 877, 20, s, 2, 1, WARM, 0.2)],
    tokens=[T(k, 0, "equipe", 300, 270, s, 120, True), T(k, 1, "equipe", 800, 250, s, 120, True)]))

# --- 2.5 Galpão alfandegário
k = "map-galpao"
BLOCKS = [(25, 165, 165, 335), (200, 170, 390, 380), (200, 380, 345, 470), (135, 345, 165, 460), (50, 460, 165, 500),
          (55, 510, 120, 640), (125, 570, 190, 640), (195, 590, 295, 640), (200, 450, 265, 560), (355, 165, 410, 345),
          (445, 170, 550, 295), (450, 295, 625, 395), (700, 170, 760, 240), (730, 245, 850, 280), (705, 290, 815, 345),
          (820, 280, 850, 400), (800, 140, 915, 215), (885, 140, 920, 300), (970, 145, 1070, 330), (1075, 145, 1150, 240),
          (900, 340, 1070, 420), (1110, 315, 1150, 480), (790, 450, 950, 565), (1005, 480, 1145, 585), (920, 585, 1145, 645)]
spec = [("wall", [(15, 655), (480, 655)]), ("door", [(480, 655), (680, 655)]),
        ("wall", [(680, 655), (1185, 655), (1185, 15), (15, 15), (15, 655)]),
        ("wall", [(15, 150), (195, 150)]), ("door", [(195, 150), (235, 150)]), ("wall", [(235, 150), (240, 150), (240, 15)])]
spec += [rect(*b) for b in BLOCKS]
SCENES.append(scene(k, "2.5 Galpão alfandegário", "map", f"{AS}/mapas/galpao-alfandegario.webp", 3520, 2352,
    grid=100, battle=True, darkness=0.6, sort=40, walls=walls(k, s, spec),
    lights=[L(k, i, x, y, s, 3, 1, WARM, 0.25) for i, (x, y) in enumerate(
        [(100, 665), (335, 665), (580, 620), (830, 665), (1100, 665), (165, 155), (430, 155), (770, 155), (1165, 140),
         (180, 245), (430, 295), (585, 410), (860, 340), (1085, 372), (990, 492), (1165, 580), (180, 400), (950, 245),
         (30, 520), (655, 30), (840, 30), (1010, 30), (400, 30)])],
    tokens=[T(k, 0, "angelo", 600, 480, s, 100, True), T(k, 1, "equipe", 530, 710, s, 100, True),
            T(k, 2, "equipe", 600, 710, s, 100, True), T(k, 3, "equipe", 670, 710, s, 100, True)]))

# --- 3.3 Avenida no apagão
k = "map-avenida"
spec = [("wall", [(0, 250), (320, 250), (320, 0)]), ("wall", [(1200, 250), (855, 250), (855, 0)]),
        ("wall", [(0, 540), (100, 540), (100, 650), (370, 650), (370, 802)]), ("rail", [(115, 555), (260, 555)]),
        ("wall", [(1200, 545), (885, 545), (885, 600), (848, 600), (848, 802)]),
        ("rail", [(860, 320), (905, 345), (1000, 455), (1120, 465)])]
SCENES.append(scene(k, "3.3 Avenida no apagão", "map", f"{AS}/mapas/avenida-no-apagao.webp", 3520, 2352,
    grid=90, battle=True, darkness=0.75, sort=50, walls=walls(k, s, spec),
    lights=[L(k, 0, 338, 225, s, 4, 2, FIRE, 0.35, "torch"), L(k, 1, 818, 230, s, 4, 2, FIRE, 0.35, "torch"),
            L(k, 2, 310, 605, s, 4, 2, FIRE, 0.35, "torch"), L(k, 3, 830, 605, s, 4, 2, FIRE, 0.35, "torch"),
            L(k, 4, 950, 300, s, 3, 1, RED, 0.3, "siren"), L(k, 5, 1010, 350, s, 3, 1, BLUE, 0.3, "siren"),
            L(k, 6, 1090, 400, s, 3, 1, RED, 0.3, "siren"), L(k, 7, 1130, 320, s, 5, 2, WHITE, 0.25)],
    tokens=[T(k, 0, "saqueadores", 300, 560, s, 90, True), T(k, 1, "saqueadores", 360, 210, s, 90, True),
            T(k, 2, "saqueadores", 780, 600, s, 90, True), T(k, 3, "equipe", 960, 420, s, 90, True),
            T(k, 4, "equipe", 1060, 440, s, 90, True)]))

# --- 3.4 Subestação Leste (luzes ocultas: é o apagão; revele quando a luz voltar)
k = "map-subestacao"
spec = [("rail", [(565, 665), (45, 665), (45, 40), (1155, 40), (1155, 665), (990, 665)]), ("rail", [(910, 665), (700, 665)]),
        ("door", [(565, 665), (695, 665)]),
        ("wall", [(380, 515), (630, 515), (630, 640), (530, 640)]), ("door", [(530, 640), (500, 640)]),
        ("wall", [(500, 640), (380, 640), (380, 515)]), ("rail", [(935, 110), (1115, 110), (1115, 465), (935, 465), (935, 110)]),
        rect(808, 555, 900, 620)]
for x in (375, 520, 660):
    for y in (140, 280, 415):
        spec.append(rect(x, y, x + 80, y + 57))
lights = [L(k, i, x, y, s, 3, 1, GREEN, 0.2) for i, (x, y) in enumerate(
    [(293, 35), (500, 35), (770, 35), (55, 150), (55, 345), (65, 565), (170, 645), (435, 645), (840, 645), (1030, 645),
     (1145, 145), (1145, 345), (1135, 565), (358, 133), (612, 133), (358, 270), (612, 270), (358, 405), (612, 405),
     (1015, 490), (515, 600), (960, 230), (960, 378)])]
for l_ in lights:
    l_["hidden"] = True
SCENES.append(scene(k, "3.4 Subestação Leste", "map", f"{AS}/mapas/subestacao-leste.webp", 3520, 2352,
    grid=80, battle=True, darkness=0.85, sort=60, walls=walls(k, s, spec), lights=lights,
    tokens=[T(k, 0, "tobias", 600, 365, s, 80), T(k, 1, "vritra", 560, 360, s, 80, True),
            T(k, 2, "ivo", 630, 705, s, 80, True), T(k, 3, "equipe", 590, 720, s, 80, True),
            T(k, 4, "equipe", 670, 720, s, 80, True), T(k, 5, "reporter", 720, 700, s, 80, True)]))
SC = {sc["_id"]: sc for sc in SCENES}
S = {sc_k: gid("scene", sc_k) for sc_k in [a[0] for a in AMB] + ["map-galeria", "map-esgoto", "map-apto", "map-galpao",
                                                                   "map-avenida", "map-subestacao"]}

# ------------------------------------------------------------------ journal
md = open(os.path.join(ROOT, "src", CASE, "caso.md"), encoding="utf-8").read()
md = re.sub(r"^# Fogo Trocado\n+.*?Pedro Tostes\n", "", md, flags=re.S)
md = re.sub(r"^\*\*Estilo visual[.:]\*\*.*\n", "", md, flags=re.M)
md = md.split("\n## Créditos")[0]
md = re.sub(r"^  - ", "    - ", md, flags=re.M)
_l = md.split("\n"); _o = []
for _i, _ln in enumerate(_l):
    _o.append(_ln)
    if _ln == "" and _i > 0 and _l[_i - 1].startswith(">") and _i + 1 < len(_l) and _l[_i + 1].startswith(">"):
        _o.append("<!-- -->"); _o.append("")
md = "\n".join(_o)

PORTRAITS = {"angelo-varma-retrato": "angelo-varma", "ivo-varma-retrato": "ivo-varma", "tobias-trindade-retrato": "tobias-trindade",
             "nadja-serpa-retrato": "nadja-serpa", "raul-ferraz-retrato": "raul-ferraz"}
ART_SCENE = {"por-tras-das-cortinas": "cortinas", "forja-trindade-ambientacao": "forja",
             "1-2-galeria-floresta-ambientacao": "galeria", "galeria-floresta-battlemap": "map-galeria",
             "1-3-quartel-de-bombeiros-ambientacao": "quartel", "1-4-casa-de-cambio-ambientacao": "cambio",
             "1-5-esgoto-ambientacao": "esgoto", "esgoto-battlemap": "map-esgoto", "2-1-iml-ambientacao": "iml",
             "2-2-apartamento-de-vicente-ambientacao": "apto", "apartamento-de-vicente-battlemap": "map-apto",
             "2-3-torre-varma-ambientacao": "torre", "2-4-charada-e-lista-ambientacao": "charada",
             "2-5-galpao-alfandegario-ambientacao": "galpao", "galpao-alfandegario-battlemap": "map-galpao",
             "3-1-a-cidade-apaga-ambientacao": "apagao", "3-2-preparacao-ambientacao": "prep",
             "3-3-travessia-no-escuro-ambientacao": "travessia", "avenida-no-apagao-battlemap": "map-avenida",
             "3-4-subestacao-leste-ambientacao": "subestacao", "subestacao-leste-battlemap": "map-subestacao",
             "3-5-amanhecer-ambientacao": "amanhecer"}
USED = set()


def link_scene(key):
    sc = SC[S[key]]
    return f'<p class="adc-cap">@UUID[Scene.{sc["_id"]}]{{Abrir a cena: {sc["name"]}}}</p>'


def fig(m):
    s_ = slug(m.group(1))
    if s_ in PORTRAITS:
        return f'\n<div class="adc-portrait"><img src="{AS}/retratos/{PORTRAITS[s_]}.webp"></div>\n'
    key = ART_SCENE.get(s_)
    if key is None:
        return "\n"
    USED.add(s_)
    sc = SC[S[key]]
    cls = "adc-fig adc-map" if key.startswith("map-") else "adc-fig"
    return f'\n<figure class="{cls}"><img src="{sc["background"]["src"]}"></figure>{link_scene(key)}\n'


md = re.sub(r"> \*\*Arte — (.+?)\*\*\s*\n+```text\n.*?```", fig, md, flags=re.S)
assert USED == set(ART_SCENE), set(ART_SCENE) - USED
# 1.1 e 2.6 usam a arte da Forja (sem prompt próprio): link direto para as cenas
md = md.replace("#### 1.1 Forja Trindade", link_scene("forja") + "\n\n#### 1.1 Forja Trindade", 1)
md = md.replace("#### 2.6 De volta à Forja", link_scene("forja2") + "\n\n#### 2.6 De volta à Forja", 1)
html = markdown.markdown(md, extensions=["tables", "sane_lists"])


def bq(m):
    inner = m.group(1)
    txt = re.sub("<.*?>", "", inner).strip()
    cls = "adc-box"
    for key, c in [("Leia em voz alta", "adc-aloud"), ("Post-it", "adc-postit"), ("Resumo", "adc-summary")]:
        if txt.startswith(key):
            cls = c
            break
    if cls == "adc-postit":
        inner = re.sub(r"<p><strong>Post-it — Dicas</strong></p>", '<p class="adc-postit-h">Dicas</p>', inner)
    return f'<blockquote class="{cls}">{inner}</blockquote>'


html = re.sub(r"<blockquote>(.*?)</blockquote>", bq, html, flags=re.S)
html = re.sub(r"<p><strong>(Falas[^<]*)</strong></p>\s*<ul>(.*?)</ul>",
              r'<div class="adc-falas"><p class="adc-falas-h">\1</p><ul>\2</ul></div>', html, flags=re.S)
html = re.sub(r'(<h3>[^<]*</h3>)((?:(?!<h3>).)*?)(<div class="adc-portrait"><img src="[^"]+"></div>)',
              lambda m: m.group(1) + m.group(3) + m.group(2), html, flags=re.S)
html = re.sub(r"(?<=[.”)\"]) <strong>(Mythos|Quer|Tem|Como interpretar):</strong>",
              r"<br><strong>\1:</strong>", html)


def actor_link(key, label="Abrir a ficha"):
    return f'<p class="adc-cap">@UUID[Actor.{A[key]}]{{{label}}}</p>'


for prefix, key in [("Ângelo Varma", "angelo"), ("Ivo Varma", "ivo"), ("Tobias Trindade", "tobias"),
                    ("Nadja Serpa", "nadja"), ("Sargento Raul Ferraz", "raul")]:
    html, n_ = re.subn(r"(<h3>" + re.escape(prefix) + r"[^<]*</h3>)", lambda m: m.group(1) + actor_link(key), html, count=1)
    assert n_ == 1, prefix
for name, key in [("Nadja Serpa, a naga", "nadja"), ("Ângelo Varma, Agni", "angelo"), ("Vritra, o apagão", "vritra"),
                  ("Equipe de choque de Ivo", "equipe"), ("Saqueadores no apagão", "saqueadores")]:
    html, n_ = re.subn(r"(<p><strong>" + re.escape(name) + r"</strong>.*?</p>)", lambda m: m.group(1) + actor_link(key), html, count=1, flags=re.S)
    assert n_ == 1, name
html, n_ = re.subn(r"(<h3>Perigos sociais</h3>)", lambda m: m.group(1) + "".join(
    f'<p class="adc-cap">@UUID[Actor.{A[k_]}]{{{n_}}}</p>' for k_, n_ in
    [("ivo", "Ivo Varma"), ("mesa", "A Mesa Alta"), ("tobias", "Tobias Trindade (relógios)")]), html, count=1)
assert n_ == 1
html, n_ = re.subn(r"(<h3>Figurantes</h3>)", lambda m: m.group(1) + "".join(
    f'<p class="adc-cap">@UUID[Actor.{A[k_]}]{{{n_}}}</p>' for k_, n_ in
    [("perita", "Perita do IML"), ("lojista", "Lojista da Galeria"), ("reporter", "Repórter de TV"),
     ("vicente", "Vicente Trindade (a vítima)")]), html, count=1)
assert n_ == 1

OPEN = {"Visão geral": "abertura-do-caso", "Sessão 1": "galeria-floresta", "Sessão 2": "iml",
        "Sessão 3": "a-cidade-apaga", "Provas": "subestacao-leste", "Apêndice": "amanhecer"}
chunks = re.split(r"(?=<h2>)", html)
pages = []
for ch in chunks:
    m = re.match(r"<h2>(.*?)</h2>", ch)
    if not m:
        continue
    title = m.group(1)
    body = ch[m.end():]
    hero = next((v for k_, v in OPEN.items() if title.startswith(k_)), None)
    if hero:
        body = f'<figure class="adc-hero"><img src="{AS}/cenas/{hero}.webp"></figure>' + body
    pages.append((title, body))
    if title.startswith("Ganchos"):
        pages.append(("O Iceberg do Caso", f'<figure class="adc-fig"><img src="{AS}/journal/iceberg.webp"></figure>'
                      '<p>Cada fio vermelho é uma saída: de uma cena, a galera pode seguir para qualquer polaroide ligada a ela. Os post-its marcam os ganchos, a virada e o epílogo.</p>'))

JID = gid("journal", "guia")
journal = {
    "_id": JID, "name": "Fogo Trocado — Guia do MC", "folder": F["jou"]["_id"], "sort": 0, "categories": [],
    "pages": [{"_id": gid("page", t), "name": re.sub("<.*?>", "", t), "type": "text", "sort": (i + 1) * 100000,
               "title": {"show": True, "level": 1},
               "text": {"format": 1, "content": f'<div class="mesa-alta fogo-trocado">{b}</div>', "markdown": ""},
               "image": {}, "video": {"controls": True, "volume": 0.5}, "src": None, "system": {},
               "ownership": {"default": -1}, "flags": {}, "_stats": STATS, "category": None}
              for i, (t, b) in enumerate(pages)],
    "ownership": {"default": 0}, "flags": {}, "_stats": STATS}

# ------------------------------------------------------------------ aventura
ADV = gid("adventure", CASE)
n_adv = sum(1 for a in ACTORS if a["folder"] == F["adv"]["_id"])
n_npc = len(ACTORS) - n_adv
n_map = sum(1 for sc in SCENES if sc["tokenVision"])
adventure = {
    "_id": ADV, "_key": f"!adventures!{ADV}", "name": "Fogo Trocado", "img": f"{AS}/cenas/capa-do-caso.webp",
    "caption": "Um caso de City of Mist em três sessões, com foco em combate",
    "description": "<p>A Cidade queima aos pedaços, e cada fogo escolhe o que come. Um contador morreu no último incêndio, e o pai dele quer o incendiário entregue nas suas mãos. Mas fogo tem dono, e na Mesa Alta toda culpa tem um endereço.</p>"
                   f"<p>Importa: o Guia do MC completo com o iceberg do caso, {len(AMB)} cenas de ambientação, {n_map} battlemaps com paredes, portas e luzes, "
                   f"{n_adv} Perigos com espectros, travas e movimentos, {n_npc} NPCs e tokens já posicionados (adversários ocultos).</p>",
    "actors": ACTORS, "combats": [], "items": [], "journal": [journal], "scenes": SCENES, "tables": [], "macros": [],
    "cards": [], "playlists": [], "folders": list(ROOT_F.values()) + list(F.values()), "sort": 40, "flags": {}, "_stats": STATS, "folder": None}

os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    os.remove(os.path.join(OUT, f))
json.dump(adventure, open(os.path.join(OUT, "Fogo_Trocado.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("atores", len(ACTORS), "cenas", len(SCENES), "páginas", len(pages))
