"""Gera o JSON-fonte da aventura Último Lugar à Mesa (Adventure) para o sistema city-of-mist.

Uso: python3 tools/build_ultimo_lugar_a_mesa.py && node tools/pack.mjs
NPCs que voltam de outros casos usam retratos e tokens das pastas desses casos.
"""
import hashlib, json, os, re, unicodedata
import markdown
from PIL import Image as _Img

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CASE = "ultimo-lugar-a-mesa"
MOD = "modules/mesa-alta"
AS = f"{MOD}/assets/{CASE}"
OUT = os.path.join(ROOT, "src", "packs", CASE)
STATS = {"systemId": "city-of-mist", "systemVersion": "4.5.3", "coreVersion": "13.351",
         "createdTime": 1796600000000, "modifiedTime": 1796600000000, "lastModifiedBy": None,
         "compendiumSource": None, "duplicateSource": None}


def gid(*parts):
    h = hashlib.sha1(("ultimolugar|" + "|".join(parts)).encode()).hexdigest()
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


CASE_COLOR = "#8a6a1f"
SUB = {"adv": ("Adversários", "#a8195f"), "npc": ("NPCs", "#0e6f78"), "amb": ("Ambientação", "#2b2540"), "map": ("Battlemaps", "#3a5a9c")}
ROOT_F = {"Actor": folder("Último Lugar à Mesa", "Actor", CASE_COLOR), "Scene": folder("Último Lugar à Mesa", "Scene", CASE_COLOR)}
F = {
    "adv": folder(SUB["adv"][0], "Actor", SUB["adv"][1], ROOT_F["Actor"]["_id"]),
    "npc": folder(SUB["npc"][0], "Actor", SUB["npc"][1], ROOT_F["Actor"]["_id"]),
    "amb": folder(SUB["amb"][0], "Scene", SUB["amb"][1], ROOT_F["Scene"]["_id"]),
    "map": folder(SUB["map"][0], "Scene", SUB["map"][1], ROOT_F["Scene"]["_id"]),
    "jou": folder("Último Lugar à Mesa", "JournalEntry", CASE_COLOR),
}

# retratos e tokens: (caso, nome). Os que voltam de outros casos apontam para a pasta de origem.
OTHER = {"hugo": ("asas-de-cera", "hugo-corvino-o-emissario"), "ray": ("asas-de-cera", "ray-solaris"),
         "isadora": ("asas-de-cera", "isadora-iset"), "seth": ("asas-de-cera", "seth-desmond"),
         "leona": ("asas-de-cera", "leona-sekh"), "plaut": ("a-casa-sempre-ganha", "augusto-plaut"),
         "denis": ("a-casa-sempre-ganha", "denis-bacarat"), "victor": ("a-casa-sempre-ganha", "victor-gordian"),
         "angelo": ("fogo-trocado", "angelo-varma"), "ivo": ("fogo-trocado", "ivo-varma"),
         "tezca": ("reflexos-no-espelho", "teo-tezca"), "frida": ("o-som-da-chuva", "dra-frida-vanir"),
         "natan": ("o-som-da-chuva", "prof-natan-arcanjo")}


def art(key, name, kind):
    case, n = OTHER.get(key, (CASE, name))
    return f"{MOD}/assets/{case}/{kind}/{n}.webp"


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
    tok = art(key, token, "tokens")
    img = art(key, portrait, "retratos") if portrait else tok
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
            "texture": {"src": tok, "scaleX": 1, "scaleY": 1, "fit": "contain"},
            "width": 1, "height": 1, "lockRotation": True, "disposition": disposition, "displayBars": 0,
            "sight": {"enabled": True, "range": 0, "visionMode": "basic"}, "ring": {"enabled": False}},
        "items": items, "effects": [], "ownership": {"default": 0}, "flags": {}, "_stats": STATS}


def P(*paras):
    return "".join(f"<p>{x}</p>" for x in paras)


ACTORS = [
    actor("laufer", "Lucas Laufer — Loki", "adv", "lucas-laufer", "lucas-laufer", "Loki",
          "Dono da agência de gestão de crise", "O vilão final da campanha. Chefe da Sessão 3.",
          P("O socialite divertido do <em>Asas de Cera</em>, hoje dono da agência que abafa os escândalos dos ricos e dos deuses. Todo mundo deve um favor a ele e ninguém o leva a sério. Matou Plaut e armou a guerra entre Zeus e Odin.",
            "<strong>Intocável:</strong> está protegido de tudo o que previu (deuses, membros, Portais da Mesa, aliados dos PJs). Só os PJs o ferem.",
            "<strong>Trava:</strong> Ferido não passa de 2 enquanto Desmascarado não completar. Cada vez que ele troca de forma, Desmascarado volta um nível.",
            "<strong>Ajudam os PJs:</strong> a tag forjada por Vulcano, a tag <em>Vera conhece o Lucas</em>, a sombra da forma verdadeira.",
            "<em>“Eu não falei para não confiarem em ninguém?”</em>"),
          [("Desmascarado", 3), ("Ferido", 5)],
          [("custom", "Rei da mentira", "$name só pode ser ferido por quem ele não previu: os PJs. Aliados dos PJs apenas ajudam."),
           ("hard", "Rosto emprestado", "Assume o rosto de um aliado ou de um PJ. Um ataque à forma errada fere o aliado: [ferido-3] nele."),
           ("hard", "Duas cópias", "Cria duas cópias que atacam junto."),
           ("hard", "O que vocês perderam", "Lembra a um PJ o que ele perdeu na campanha: [culpa-3]."),
           ("hard", "Trocar de lugar", "Troca de lugar com um PJ."),
           ("hard", "Cobrar o favor", "Só se o favor sem nome não foi cobrado no tribunal: o PJ que deve a ele baixa a arma por uma rodada."),
           ("soft", "Mudar de forma", "$name muda de forma.", True),
           ("soft", "Uma cadeira à mesa", "Oferece aos PJs uma cadeira à mesa.", True),
           ("soft", "Rir", "$name ri.", True),
           ("soft", "Uma verdade", "Diz uma verdade no meio das mentiras.", True)]),
    actor("helena", "Ministra Helena Cronídia — Zeus", "adv", "ministra-helena-cronidia", "ministra-helena-cronidia", "Zeus",
          "Presidente da corte mais alta da Cidade", "A Lei. Perigo social com trava.",
          P("Mulher negra de sessenta e poucos anos, cabelo grisalho curto, óculos de leitura numa corrente. Cumpre tudo o que promete, inclusive as ameaças.",
            "<strong>Trava:</strong> Convencida (de que existe um terceiro) não passa de 2 sem uma prova de terceiro (a câmera, a agenda ou o contrato). Só completa no tribunal, com o álibi de Arauto. Ao completar, ela hesita, e é nesse segundo que Loki ataca.",
            "<em>“Eu não peço que gostem de mim. Peço que jurem e cumpram.”</em>"),
          [("Convencida", 4)],
          [("custom", "Juramento", "Quem mente para $name depois de jurar sente o ar ficar elétrico."),
           ("hard", "Punir a mentira", "Exige um juramento e pune a mentira: [perjuro-3]."),
           ("hard", "Mandado", "Expede um mandado contra um PJ."),
           ("soft", "Cortar a palavra", "$name corta a palavra.", True),
           ("soft", "Acompanhar", "Manda Arauto \"acompanhar\" a galera.", True)], disposition=0),
    actor("hugo", "Hugo Corvino — Odin", "adv", "hugo-corvino-o-emissario", "hugo-corvino-o-emissario", "Odin",
          "O emissário de Odin (é o próprio Odin)", "Acima da lei. Perigo social com trava.",
          P("O velho alto de sobretudo cinza, chapéu de aba larga e tapa-olho. Apresenta-se como emissário de Odin e é o próprio deus, disfarçado de viajante. Revelado na cena 2.3.",
            "<strong>Trava:</strong> Convencido (de que existe um terceiro) não passa de 2 antes da revelação na 2.3. Ao completar, entrega o nome do \"amigo preocupado\".",
            "<em>“Eu não sigo vocês. Eu só chego antes.”</em>"),
          [("Convencido", 4)],
          [("custom", "O olho que tudo vê", "$name sabe um segredo de cada pessoa com quem fala."),
           ("hard", "Segredo revelado", "Revela um segredo de um PJ para quem não devia saber."),
           ("hard", "Proteção", "Manda a tropa \"proteger\" a galera."),
           ("soft", "Outra pergunta", "Responde com outra pergunta.", True),
           ("soft", "Já sabia", "Mostra que já sabia.", True)], disposition=0),
    actor("vera", "Vera Sigal — Sigyn", "adv", "vera-sigal", "vera-sigal", "Sigyn",
          "Sócia de Laufer na agência", "Perigo social com trava (Lealdade a reduzir).",
          P("Coreano-brasileira, 40 anos, fria como um contrato. Protege Laufer sem saber de tudo o que ele fez.",
            "<strong>Trava:</strong> Lealdade a Loki (a reduzir) não completa antes da 3.1. Ao completar, ela \"larga a tigela\": entrega a entrada de serviço da torre e conta qual forma de Loki é a verdadeira (tag <em>Vera conhece o Lucas</em>).",
            "<em>“O Lucas não erra. Ele só às vezes demora para explicar.”</em>"),
          [("Lealdade a Loki", 4)],
          [("hard", "Avisar Laufer", "Avisa Laufer."), ("hard", "Apagar os arquivos", "Apaga os arquivos."),
           ("soft", "Mudar de assunto", "Muda de assunto.", True),
           ("soft", "A agência só atende", "Repete que a agência só atende.", True)], disposition=0),
    actor("guerra", "A guerra no tribunal", "adv", "a-guerra", None, "", "Cena 2.5: três caminhos",
          "Salvar inocentes, escolher um lado ou parar a guerra.",
          P("<strong>Salvar inocentes:</strong> Inocentes salvos (os PJs marcam) e Desabamento (o MC marca a cada rodada).",
            "<strong>Parar a guerra:</strong> Os deuses param não completa. Quando chegar a 4, os dois hesitam ao mesmo tempo, e é o segundo de que Loki precisa."),
          [("Inocentes salvos", 5), ("Desabamento", 4), ("Os deuses param", 5)],
          [("hard", "Raio na galeria", "Um raio derruba parte da galeria: [soterrado-2]."),
           ("hard", "Saída em chamas", "O fogo fecha uma saída."),
           ("soft", "Pânico", "A multidão entra em pânico.", True), ("soft", "As luzes caem", "As luzes caem.", True)]),
    actor("tropa", "Guerreiros da tropa de Odin", "adv", "tropa-de-odin", None, "", "Portais guerreiros de Odin",
          "Soldados no tribunal e na torre.",
          P("O tamanho da tropa depende de <em>O Som da Chuva</em>: com Frida livre, adultos despertados pelo Instituto Fólkvangr; com Frida presa, poucos veteranos.",
            "<em>“O Pai de Todos vê vocês. Sempre viu.”</em>"),
          [("Ferido", 3), ("Subjugado", 3)],
          [("hard", "Golpe", "[ferido-2]."), ("hard", "Derrubar", "[derrubado-2]."),
           ("soft", "Cercar", "Cercam um PJ.", True)], collective=3),
    actor("corte", "Seguranças da corte", "adv", "seguranca-da-corte", None, "", "Polícia judicial da Ministra",
          "Cobertura de Plaut (1.2) e tribunal (2.5).",
          P("Ternos escuros, armas de choque, mandados no bolso.", "<em>“Isso aqui é cena de crime da corte.”</em>"),
          [("Ferido", 3), ("Detido", 3)],
          [("hard", "Algemar", "[algemado-2]."), ("hard", "Choque", "[atordoado-2]."),
           ("soft", "Isolar", "Isolam a área.", True)], collective=2),
    actor("denis", "Dênis Bacarat — Dionísio", "adv", "denis-bacarat", "denis-bacarat", "Dionísio",
          "Anfitrião do Tirso", "Guarda o andar da festa (3.4), com as mênades.",
          P("O anfitrião de <em>A Casa Sempre Ganha</em>. Deve tudo a Loki, que levou Victor ao Tirso na noite do pacto.",
            "<em>“A festa nunca acaba. Só muda de anfitrião.”</em>"),
          [("Ferido", 4), ("Sobriedade", 3)],
          [("hard", "Mênades", "As mênades cercam um PJ: [em-transe-3]."),
           ("hard", "O que você deseja", "Oferece algo que o PJ deseja."),
           ("soft", "A música sobe", "A música sobe.", True), ("soft", "Outra sala", "A festa muda de sala.", True)], disposition=0),
    actor("tezca", "Teo Tezca — Tezcatlipoca", "adv", "teo-tezca", "teo-tezca", "Tezcatlipoca",
          "O artista do espelho", "Guarda o andar dos espelhos (3.4).",
          P("O espelho de obsidiana que mudou a vida dele foi presente de Loki.", "<em>“Toda queda bem filmada vira obra de arte.”</em>"),
          [("Ferido", 4), ("Espelhos quebrados", 3)],
          [("hard", "O que mais deseja", "Um PJ vê no espelho o que mais deseja: [hipnotizado-3]."),
           ("hard", "Reflexo", "Um reflexo ataca pelas costas."),
           ("soft", "O corredor se multiplica", "O corredor se multiplica.", True),
           ("soft", "Ao vivo", "Tezca transmite a luta ao vivo.", True)], disposition=0),
    actor("angelo", "Ângelo Varma — Agni", "adv", "angelo-varma", "angelo-varma", "Agni",
          "O fogo do Fogo Trocado", "Guarda o andar das chamas (3.4).",
          P("Loki conseguiu o veto da Mesa a ele e soprou que a Mesa merecia queimar. Pode mudar de lado se descobrir que Loki armou o veto.",
            "<em>“Deixem queimar. Desta vez a cinza é deles.”</em>"),
          [("Ferido", 4), ("Apagado", 3)],
          [("hard", "O andar pega fogo", "[queimado-3]."), ("hard", "Parede em chamas", "Derruba uma parede em chamas."),
           ("soft", "Fumaça", "A fumaça fecha a visão.", True), ("soft", "Sprinklers", "Os sprinklers falham.", True)], disposition=0),
    actor("seth", "Seth Desmond — Set", "adv", "seth-desmond", "seth-desmond", "Set",
          "Herdeiro da Heliópolis (se assumiu)", "Guarda o andar técnico (3.4), se assumiu a Heliópolis.",
          P("<em>“Eu fiquei com o sol. Ele fica com a Mesa. Todo mundo sai ganhando.”</em>"),
          [("Ferido", 4), ("Exposto", 3)],
          [("hard", "Tempestade de poeira", "Tempestade de poeira e estática: [cego-2]."),
           ("hard", "Traição", "Seth trai quem estiver ao lado dele."),
           ("soft", "As luzes oscilam", "As luzes oscilam.", True), ("soft", "Um acordo", "Oferece um acordo.", True)], disposition=0),
    actor("ray", "Ray Sólaris — Rá", "adv", "ray-solaris", "ray-solaris", "Rá",
          "CEO da Heliópolis", "No lugar de Seth no andar técnico (Rá vigiado ou fantoche de Isadora).",
          P("Loki prometeu devolver o brilho dele. <strong>Fraqueza:</strong> no escuro total (blecaute), enfraquece como no Duat.",
            "<em>“Ele prometeu me devolver o sol. Vocês só me tiraram.”</em>"),
          [("Ferido", 5), ("Eclipsado", 3)],
          [("hard", "Clarão de meio-dia", "[ofuscado-3]."), ("hard", "Calor dos transformadores", "[queimado-2] em quem está perto."),
           ("soft", "Mais potência", "As luzes sobem de potência.", True),
           ("soft", "Ajoelhem-se", "Exige que os PJs se ajoelhem.", True)], disposition=0),
    actor("leona", "Leona Sekh — Sekhmet", "adv", "leona-sekh", "leona-sekh", "Sekhmet",
          "Chefe de segurança da Heliópolis", "No lugar de Seth no andar técnico (Rá intacto ou Heliópolis dividida).",
          P("O \"Olho do Rá\". Loki prometeu a ela o sol inteiro.", "<em>“Eu cacei para o Rá a vida inteira. Agora eu caço para mim.”</em>"),
          [("Ferida", 4), ("Saciada", 3)],
          [("hard", "Salto das passarelas", "[ferido-3]."), ("hard", "Faro", "Fareja o PJ ferido e o persegue: [caçado-2]."),
           ("soft", "Some entre os geradores", "Some entre os geradores.", True),
           ("soft", "Rosnado", "Rosna de algum lugar no escuro.", True)], disposition=0),
]
NPCS = [
    ("plaut", "Augusto Plaut — Pluto", "augusto-plaut", "augusto-plaut", "Pluto", "Dono da Cornucópia Bet (a vítima)",
     "Era o voto que desempatava a Mesa e prometeu o voto aos dois lados. Morreu eletrocutado na banheira.", "<em>“Eu não aposto. Eu sou a casa.”</em>"),
    ("arauto", "Dr. Rafael Arauto — Hermes", "dr-rafael-arauto", "dr-rafael-arauto", "Hermes", "Juiz auxiliar da Ministra",
     "O suspeito plantado: Loki usou o rosto dele. O álibi só aparece no tribunal. Na Sessão 3, órfão da Ministra, vira aliado.",
     "<em>“Eu tenho cinco minutos e uma proposta.”</em>"),
    ("livia", "Lívia Nakamura", "livia-nakamura", "livia-nakamura", "Dormente", "Secretária de Plaut",
     "Vende a agenda da última semana de Plaut pelo melhor preço (cena 1.5).", "<em>“Luto é para quem tem estabilidade.”</em>"),
    ("vulcano", "Jorge Vulcano — Hefesto", "jorge-vulcano", "jorge-vulcano", "Hefesto", "Eletricista das obras do tribunal",
     "A marca no quadro é dele; a ordem veio de \"um juiz jovem de terno\". Protegido, forja algo para os PJs na 3.3.",
     "<em>“A marca no quadro é minha. A ordem não.”</em>"),
    ("bruna", "Bruna Valente — Brunhilde", "bruna-valente", "bruna-valente", "Brunhilde", "Líder da tropa de Odin",
     "Valquíria. Leal a Odin até descobrir quem armou a guerra. Na Sessão 3 pode lutar ao lado dos PJs.",
     "<em>“Eu não pergunto por quê. Pergunto quando.”</em>"),
    ("isadora", "Isadora Iset — Ísis", "isadora-iset", "isadora-iset", "Ísis", "Curadora do Museu de Antiguidades",
     "Condicional: aparece se controla o Rá (Asas de Cera).", "<em>“Eu sei o nome secreto de muita gente.”</em>"),
    ("ivo", "Ivo Varma — Indra", "ivo-varma", "ivo-varma", "Indra", "Dono da Varma Vajra",
     "Condicional: aparece se manteve a cadeira (Fogo Trocado). Luta pela Ministra.", "<em>“A chuva sempre chega.”</em>"),
    ("frida", "Dra. Frida Vanir — Freyja", "dra-frida-vanir", "dra-frida-vanir", "Freyja", "Instituto Fólkvangr",
     "Condicional: aparece se escapou (O Som da Chuva), ao lado de Bruna na 2.3.", "<em>“Quem me contou a profecia?”</em>"),
    ("natan", "Prof. Natan Arcanjo — Noé", "prof-natan-arcanjo", "prof-natan-arcanjo", "Noé", "Colecionador de Mythos",
     "Condicional: aparece se escapou (O Som da Chuva). Reconhece o Mythos de Loki numa frase.", "<em>“Nenhum como ele.”</em>"),
    ("victor", "Victor Gordian", "victor-gordian", "victor-gordian", "", "Apostador",
     "Condicional: aparece se foi libertado (A Casa Sempre Ganha), como órfão na 3.3.", "<em>“Pela primeira vez, eu não sei como isso termina.”</em>"),
    ("delegada", "Delegada Sandra Reis", "delegada", None, "", "Polícia judicial",
     "Cumpre o mandado na cobertura de Plaut (1.2).", "<em>“Ninguém sai com nada no bolso.”</em>"),
    ("garcom", "Garçom do restaurante", "garcom", None, "", "Garçom", "Cena 1.4.",
     "<em>“O senhor Plaut deu gorjeta dobrada.”</em>"),
    ("reporter", "Repórter de TV", "reporter", None, "", "Repórter", "Fim da Sessão 1 e tribunal.",
     "<em>“Ninguém sabe dizer contra quem.”</em>"),
]
for key, name, tok, por, myth, logos, bio, fala in NPCS:
    ACTORS.append(actor(key, name, "npc", tok, por, myth, logos, "", P(bio, fala), disposition=0))
AID = {a["_id"]: a for a in ACTORS}
A = {a_["name"]: a_["_id"] for a_ in ACTORS}
K = {k_: gid("actor", k_) for k_ in ["laufer", "helena", "hugo", "vera", "guerra", "tropa", "corte", "denis", "tezca",
                                      "angelo", "seth", "ray", "leona"] + [n[0] for n in NPCS]}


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
    a = AID[K[akey]]
    pt = a["prototypeToken"]
    return {"_id": gid(skey, "t", str(i)), "name": pt["name"], "actorId": a["_id"], "actorLink": pt["actorLink"],
            "x": round(x * s - grid / 2), "y": round(y * s - grid / 2), "elevation": 0, "width": 1, "height": 1,
            "texture": dict(pt["texture"]), "hidden": hidden, "disposition": pt["disposition"], "displayName": 20,
            "displayBars": 0, "lockRotation": True, "rotation": 0, "alpha": 1, "locked": False,
            "sight": {"enabled": True, "range": 0, "visionMode": "basic"}, "ring": {"enabled": False},
            "delta": {}, "flags": {}}


def size_of(rel):
    return _Img.open(os.path.join(ROOT, "assets", CASE, rel)).size


def rect(x1, y1, x2, y2, kind="wall"):
    return (kind, [(x1, y1), (x2, y1), (x2, y2), (x1, y2), (x1, y1)])


SCENES = []
AMB = [("capa", "0.1 Capa", "capa-do-caso", ""),
       ("abertura", "0.2 Abertura", "abertura-do-caso", ""),
       ("cortinas", "0.3 Por trás das cortinas", "por-tras-das-cortinas", ""),
       ("visitas", "1.1 Três visitas", "bar-no-terraco", "rain"),
       ("cobertura", "1.2 Cobertura de Plaut — a banheira", "cobertura-de-plaut", ""),
       ("canteiro", "1.3 Canteiro do tribunal", "canteiro-do-tribunal", ""),
       ("restaurante", "1.4 O restaurante", "o-restaurante", ""),
       ("guerratv", "1.7 A guerra fica pública", "a-guerra-na-tv", "rain"),
       ("amanhece", "2.1 A Cidade amanhece em guerra", "a-cidade-amanhece-em-guerra", ""),
       ("agencia", "2.4 Agência de crise", "agencia-de-crise", "rain"),
       ("tribunal", "2.5 O Tribunal — a queda dos deuses", "o-tribunal", ""),
       ("rei", "3.1 O rei da mentira", "o-tribunal", ""),
       ("cidadeloki", "3.2 A Cidade de Loki", "a-cidade-de-loki", ""),
       ("orfaos", "3.3 Os órfãos dos deuses", "canteiro-do-tribunal", ""),
       ("torre", "3.4 A torre da Mesa", "a-torre-da-mesa", ""),
       ("salao", "3.5 O salão da Mesa Alta", "o-salao-da-mesa-alta", "rain"),
       ("epilogo", "3.6 Epílogo — A Mesa vazia", "epilogo", ""),
       ("contracapa", "Fim — Contracapa", "contracapa", "")]
for i, (k, n, img, wx) in enumerate(AMB):
    w, h = size_of(f"cenas/{img}.webp")
    SCENES.append(scene(k, n, "amb", f"{AS}/cenas/{img}.webp", w, h, weather=wx, sort=i * 10))

WARM = "#ffcc66"; AMBER = "#ffb347"; WHITE = "#ffffff"; TEAL = "#3fd0dc"; PINK = "#ff6ad5"; FIRE = "#ff7a2a"
RED = "#ff3a3a"; BLUE = "#7a9dff"; GREEN = "#9dffb0"; VIOLET = "#a070ff"

# --- 1.2 Cobertura de Plaut (3520x2352)
s = 3520 / 1200
k = "map-cobertura"
spec = [("glass", [(150, 55), (920, 55)]), ("wall", [(150, 55), (40, 55), (40, 445), (185, 445)]),
        ("door", [(185, 445), (235, 445)]), ("wall", [(235, 445), (590, 445)]),
        ("wall", [(595, 55), (595, 330)]), ("door", [(595, 330), (595, 368)]), ("wall", [(595, 368), (595, 445)]),
        ("wall", [(680, 445), (940, 445)]),
        ("wall", [(940, 55), (940, 330)]), ("door", [(940, 330), (940, 370)]), ("wall", [(940, 370), (940, 430), (1170, 430)]),
        ("wall", [(920, 50), (1170, 50), (1170, 150)]), ("glass", [(1170, 150), (1170, 330)]), ("wall", [(1170, 330), (1170, 430)]),
        ("wall", [(350, 455), (350, 520)]), ("wall", [(350, 600), (350, 630), (885, 630), (885, 600)]),
        ("door", [(885, 515), (885, 595)]), ("wall", [(885, 515), (885, 455)]),
        ("wall", [(885, 460), (1110, 460), (1110, 670), (885, 670), (885, 630)]),
        ("wall", [(345, 455), (345, 520)]), ("wall", [(345, 600), (345, 765), (55, 765), (55, 465), (185, 465)]),
        ("wall", [(235, 465), (345, 465)]),
        ("door", [(75, 505), (75, 600)]), ("door", [(75, 615), (75, 720)])]
SCENES.append(scene(k, "1.2 Cobertura de Plaut", "map", f"{AS}/mapas/cobertura-de-plaut.webp", 3520, 2352,
    grid=105, battle=True, darkness=0.55, sort=10, walls=walls(k, s, spec),
    lights=[L(k, i, x, y, s, 3, 1, WARM, 0.25) for i, (x, y) in enumerate(
        [(90, 195), (490, 150), (630, 245), (895, 165), (895, 310), (1080, 85), (820, 400), (525, 490), (760, 490),
         (315, 565), (315, 640), (980, 490)])],
    tokens=[T(k, 0, "vera", 330, 340, s, 105), T(k, 1, "delegada", 200, 600, s, 105, True),
            T(k, 2, "corte", 260, 650, s, 105, True), T(k, 3, "corte", 150, 650, s, 105, True)]))

# --- 2.5 O Tribunal (1248x832, cena em 2x)
s = 2496 / 1200
k = "map-tribunal"
spec = [("wall", [(105, 40), (105, 605)]), ("wall", [(1100, 40), (1100, 605)]),
        ("wall", [(105, 605), (500, 605)]), ("wall", [(700, 605), (1100, 605)]),
        ("wall", [(370, 605), (370, 800)]), ("wall", [(830, 605), (830, 800)]),
        ("door", [(560, 650), (640, 650)]), ("wall", [(500, 650), (560, 650)]), ("wall", [(640, 650), (700, 650)]),
        ("wall", [(105, 210), (300, 210)]), ("wall", [(900, 210), (1100, 210)]),
        ("door", [(150, 95), (200, 95)]), ("door", [(1000, 95), (1050, 95)]),
        rect(400, 205, 800, 262, "rail"),
        ("rail", [(150, 555), (555, 555)]), ("rail", [(650, 555), (1050, 555)])]
SCENES.append(scene(k, "2.5 O Tribunal", "map", f"{AS}/mapas/o-tribunal.webp", 2496, 1664,
    grid=55, battle=True, darkness=0.35, sort=20, walls=walls(k, s, spec),
    lights=[L(k, i, x, y, s, 4, 2, WARM, 0.2) for i, (x, y) in enumerate(
        [(135, 265), (135, 370), (135, 475), (1065, 265), (1065, 370), (1065, 475), (488, 290), (712, 290), (480, 685), (720, 685)])]
          + [L(k, 20, 600, 120, s, 6, 3, RED, 0.15)],
    tokens=[T(k, 0, "helena", 600, 185, s, 55), T(k, 1, "arauto", 540, 240, s, 55), T(k, 2, "hugo", 600, 470, s, 55),
            T(k, 3, "bruna", 640, 505, s, 55), T(k, 4, "laufer", 520, 330, s, 55, True),
            T(k, 5, "tropa", 450, 590, s, 55, True), T(k, 6, "tropa", 750, 590, s, 55, True), T(k, 7, "tropa", 600, 700, s, 55, True),
            T(k, 8, "corte", 300, 250, s, 55, True), T(k, 9, "corte", 900, 250, s, 55, True),
            T(k, 10, "reporter", 330, 580, s, 55), T(k, 11, "guerra", 600, 420, s, 55, True)]))

# --- 3.4 Andares da torre (2496x1664)
s = 2496 / 1200
k = "map-festa"
spec = [rect(20, 30, 1178, 745, "glass"),
        ("wall", [(150, 30), (150, 185)]), ("wall", [(20, 185), (100, 185)]), ("door", [(100, 185), (150, 185)]),
        ("wall", [(345, 40), (345, 185)]), ("wall", [(545, 40), (545, 185)]), ("wall", [(740, 40), (740, 185)]),
        ("wall", [(35, 570), (215, 570), (215, 640)]),
        ("wall", [(410, 560), (750, 560)]), ("wall", [(360, 600), (360, 745)]), ("wall", [(750, 560), (750, 745)]),
        ("wall", [(790, 580), (1040, 580)]), ("wall", [(790, 580), (790, 620)]),
        ("wall", [(1040, 565), (1178, 565)]), ("wall", [(1040, 565), (1040, 680)]), ("door", [(1040, 680), (1040, 720)]),
        ("wall", [(1040, 720), (1040, 745)])]
SCENES.append(scene(k, "3.4 Andar da festa", "map", f"{AS}/mapas/andar-da-festa.webp", 2496, 1664,
    grid=70, battle=True, darkness=0.6, sort=30, walls=walls(k, s, spec),
    lights=[L(k, 0, 600, 360, s, 6, 3, VIOLET, 0.3, "pulse"), L(k, 1, 890, 150, s, 4, 2, PINK, 0.3, "pulse"),
            L(k, 2, 175, 360, s, 3, 1, AMBER, 0.25)] +
           [L(k, 3 + i, x, y, s, 2, 1, WARM, 0.2) for i, (x, y) in enumerate(
               [(265, 135), (460, 135), (640, 135), (1095, 220), (1095, 345), (1095, 430), (935, 685), (200, 665)])],
    tokens=[T(k, 0, "denis", 600, 380, s, 70, True), T(k, 1, "tropa", 300, 330, s, 70, True)]))

k = "map-espelhos"
spec = [rect(45, 35, 1155, 750, "glass"),
        ("wall", [(150, 40), (150, 185)]), ("wall", [(45, 185), (110, 185)]), ("door", [(110, 185), (150, 185)]),
        ("wall", [(195, 225), (195, 92), (305, 92), (305, 62)]),
        ("wall", [(355, 150), (355, 275), (400, 275), (400, 232), (475, 232)]),
        ("wall", [(518, 232), (670, 232)]), ("wall", [(718, 232), (780, 232), (780, 295), (820, 295)]),
        ("wall", [(595, 92), (595, 200), (625, 200)]), ("wall", [(748, 62), (748, 118), (780, 118), (780, 195)]),
        ("wall", [(820, 92), (925, 92), (925, 195), (822, 195), (822, 265)]),
        ("wall", [(968, 58), (968, 230), (1140, 230), (1140, 75), (1000, 75)]),
        ("wall", [(940, 265), (1055, 265)]), ("wall", [(940, 265), (940, 355), (895, 355)]),
        ("wall", [(1085, 288), (1130, 288), (1130, 420)]),
        ("wall", [(1070, 378), (1070, 455), (940, 455), (940, 555)]),
        ("wall", [(130, 245), (220, 245), (220, 380), (345, 380), (345, 395)]),
        ("wall", [(95, 265), (95, 345), (55, 345)]), ("wall", [(155, 390), (155, 435), (235, 435)]),
        ("wall", [(390, 325), (390, 500), (330, 500), (330, 590)]),
        ("wall", [(785, 340), (785, 530), (850, 530)]),
        ("wall", [(120, 500), (120, 610), (160, 610)]), ("wall", [(275, 520), (275, 610), (250, 610)]),
        ("wall", [(420, 540), (505, 540)]), ("wall", [(675, 540), (755, 540)]),
        ("wall", [(1005, 520), (1005, 575), (1125, 575), (1125, 520)]), ("wall", [(840, 592), (955, 592)]),
        ("wall", [(445, 745), (445, 585), (505, 585)]), ("wall", [(540, 585), (640, 585)]),
        ("wall", [(675, 585), (740, 585), (740, 745)]),
        ("wall", [(205, 630), (205, 740)]), ("wall", [(205, 630), (400, 630), (400, 600)]),
        ("wall", [(775, 630), (775, 650)]), ("door", [(775, 650), (775, 690)]),
        ("wall", [(775, 690), (775, 740), (955, 740), (955, 630), (775, 630)]),
        ("wall", [(1055, 605), (1150, 605)]), ("wall", [(1055, 605), (1055, 615)]), ("door", [(1055, 615), (1055, 655)]),
        ("wall", [(1055, 655), (1055, 745)]), ("wall", [(80, 615), (80, 705), (165, 705)])]
SCENES.append(scene(k, "3.4 Andar dos espelhos", "map", f"{AS}/mapas/andar-dos-espelhos.webp", 2496, 1664,
    grid=65, battle=True, darkness=0.45, sort=40, walls=walls(k, s, spec),
    lights=[L(k, i, x, y, s, 3, 1, WHITE, 0.15) for i, (x, y) in enumerate(
        [(590, 400), (465, 320), (720, 320), (465, 440), (720, 440), (160, 310), (280, 410), (1000, 360), (1040, 480),
         (880, 140), (250, 130), (1060, 140), (180, 545), (600, 680)])],
    tokens=[T(k, 0, "tezca", 600, 470, s, 65, True)]))

k = "map-chamas"
spec = [rect(25, 55, 1180, 740, "glass"),
        ("wall", [(140, 60), (140, 270)]), ("wall", [(25, 270), (100, 270)]), ("door", [(100, 270), (140, 270)]),
        ("wall", [(145, 285), (195, 285)]), ("door", [(195, 285), (225, 285)]), ("wall", [(225, 285), (610, 285)]),
        ("wall", [(610, 60), (610, 285)]),
        ("glass", [(615, 285), (740, 285)]), ("door", [(740, 285), (770, 285)]), ("glass", [(770, 285), (895, 285)]),
        ("glass", [(895, 75), (895, 285)]),
        ("wall", [(925, 75), (925, 365)]), ("door", [(925, 365), (925, 410)]), ("wall", [(960, 410), (1180, 410)]),
        ("wall", [(375, 610), (375, 355), (690, 355), (690, 610)]), ("wall", [(375, 610), (405, 610)]),
        ("wall", [(660, 610), (690, 610)]),
        ("wall", [(915, 640), (915, 455), (960, 455)]), ("door", [(960, 455), (990, 455)]), ("wall", [(990, 455), (1180, 455)]),
        ("door", [(915, 640), (915, 690)]),
        ("wall", [(1075, 585), (1180, 585)]), ("wall", [(1075, 585), (1075, 690)]), ("door", [(1075, 690), (1075, 730)])]
SCENES.append(scene(k, "3.4 Andar das chamas", "map", f"{AS}/mapas/andar-das-chamas.webp", 2496, 1664,
    grid=65, battle=True, darkness=0.55, sort=50, walls=walls(k, s, spec),
    lights=[L(k, i, x, y, s, 3, 1, WARM, 0.2) for i, (x, y) in enumerate(
        [(300, 185), (470, 175), (755, 180), (215, 385), (215, 515), (805, 385), (805, 515), (530, 645), (1040, 520),
         (1010, 610), (210, 650)])],
    tokens=[T(k, 0, "angelo", 530, 470, s, 65, True)]))

k = "map-tecnico"
spec = [rect(35, 40, 1165, 750),
        ("wall", [(165, 40), (165, 160)]), ("door", [(165, 160), (165, 200)]), ("wall", [(40, 205), (165, 205)]),
        ("wall", [(940, 40), (940, 290), (1010, 290)]), ("door", [(1010, 290), (1050, 290)]), ("wall", [(1050, 290), (1160, 290)]),
        ("wall", [(55, 405), (175, 405), (175, 580)]),
        ("wall", [(1035, 580), (1160, 580)]), ("wall", [(1035, 580), (1035, 620)]), ("door", [(1035, 620), (1035, 650)]),
        ("wall", [(1035, 650), (1035, 745)]),
        rect(300, 50, 855, 125), rect(295, 250, 405, 365), rect(455, 250, 560, 365), rect(610, 250, 715, 365),
        rect(765, 250, 870, 365), rect(240, 510, 385, 590), rect(415, 510, 545, 590), rect(645, 510, 775, 590),
        rect(805, 510, 935, 590), rect(55, 680, 990, 745)]
lights = [L(k, i, x, y, s, 3, 1, AMBER, 0.2) for i, (x, y) in enumerate(
    [(105, 60), (355, 45), (660, 45), (1035, 45), (975, 115), (425, 255), (580, 255), (735, 255), (355, 400), (510, 400),
     (660, 400), (815, 400), (230, 500), (400, 500), (555, 500), (790, 500), (945, 500), (1100, 605), (135, 670), (410, 680)])]
lights += [L(k, 30, 155, 105, s, 2, 1, RED, 0.3, "siren"), L(k, 31, 1030, 630, s, 2, 1, RED, 0.3, "siren")]
SCENES.append(scene(k, "3.4 Andar técnico", "map", f"{AS}/mapas/andar-tecnico.webp", 2496, 1664,
    grid=65, battle=True, darkness=0.7, sort=60, walls=walls(k, s, spec), lights=lights,
    tokens=[T(k, 0, "seth", 600, 450, s, 65, True), T(k, 1, "ray", 520, 450, s, 65, True),
            T(k, 2, "leona", 680, 450, s, 65, True)]))

# --- 3.5 O salão da Mesa Alta
k = "map-salao"
import math
def ellipse(cx, cy, rx, ry, a0, a1, n=24):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
            for i in range(n + 1)]
spec = [("glass", ellipse(600, 400, 570, 470, 20, 160)), ("glass", ellipse(600, 400, 570, 470, 200, 340)),
        ("rail", ellipse(600, 400, 335, 305, 15, 165, 16)), ("rail", ellipse(600, 400, 335, 305, 195, 345, 16)),
        ("wall", [(40, 220), (230, 220), (230, 280), (270, 280), (270, 330)]), ("wall", [(270, 440), (270, 545), (40, 545)]),
        ("wall", [(1000, 290), (1170, 290)]), ("wall", [(1000, 485), (1170, 485)])]
SCENES.append(scene(k, "3.5 O salão da Mesa Alta", "map", f"{AS}/mapas/o-salao-da-mesa-alta.webp", 2496, 1664,
    grid=65, battle=True, darkness=0.6, weather="rain", sort=70, walls=walls(k, s, spec),
    lights=[L(k, i, x, y, s, 3, 1, WARM, 0.2) for i, (x, y) in enumerate(
        [(462, 58), (738, 58), (243, 175), (955, 175), (243, 615), (955, 615), (462, 750), (738, 750), (185, 345),
         (540, 200), (660, 200), (1100, 340)])],
    tokens=[T(k, 0, "laufer", 600, 175, s, 65, True)]))

SC = {sc["_id"]: sc for sc in SCENES}
S = {sc_k: gid("scene", sc_k) for sc_k in [a[0] for a in AMB] + ["map-cobertura", "map-tribunal", "map-festa", "map-espelhos",
                                                                   "map-chamas", "map-tecnico", "map-salao"]}

# ------------------------------------------------------------------ journal
md = open(os.path.join(ROOT, "src", CASE, "caso.md"), encoding="utf-8").read()
md = md[md.index("## Visão geral"):]
md = re.sub(r"^\*\*Estilo visual[.:]\*\*.*\n", "", md, flags=re.M)
md = md.replace(" As artes novas têm prompt; as reaproveitadas indicam o arquivo de origem.", "")
md = md.split("\n## Créditos")[0]
md = re.sub(r"^  - ", "    - ", md, flags=re.M)
_l = md.split("\n"); _o = []
for _i, _ln in enumerate(_l):
    _o.append(_ln)
    if _ln == "" and _i > 0 and _l[_i - 1].startswith(">") and _i + 1 < len(_l) and _l[_i + 1].startswith(">"):
        _o.append("<!-- -->"); _o.append("")
md = "\n".join(_o)

PORTRAITS = {"ministra-helena-cronidia": art("helena", "ministra-helena-cronidia", "retratos"),
             "lucas-laufer-o-dono-da-agencia": art("laufer", "lucas-laufer", "retratos"),
             "dr-rafael-arauto": art("arauto", "dr-rafael-arauto", "retratos"),
             "vera-sigal": art("vera", "vera-sigal", "retratos"), "livia-nakamura": art("livia", "livia-nakamura", "retratos"),
             "jorge-vulcano": art("vulcano", "jorge-vulcano", "retratos"), "bruna-valente": art("bruna", "bruna-valente", "retratos")}
REUSED = {"hugo-corvino": "hugo", "augusto-plaut": "plaut", "angelo-varma": "angelo", "teo-tezca": "tezca",
          "denis-bacarat": "denis", "ray-solaris": "ray", "isadora-iset": "isadora", "seth-desmond": "seth",
          "leona-sekh": "leona", "ivo-varma": "ivo", "dra-frida-vanir": "frida", "prof-natan-arcanjo": "natan",
          "victor-gordian": "victor"}
ART_SCENE = {"por-tras-das-cortinas": "cortinas", "bar-no-terraco-ambientacao": "visitas",
             "cobertura-de-plaut-ambientacao": "cobertura", "cobertura-de-plaut-battlemap": "map-cobertura",
             "canteiro-do-tribunal-ambientacao": "canteiro", "o-restaurante-ambientacao": "restaurante",
             "a-guerra-na-tv-ambientacao": "guerratv", "a-cidade-amanhece-em-guerra-ambientacao": "amanhece",
             "agencia-de-crise-ambientacao": "agencia", "o-tribunal-ambientacao": "tribunal", "o-tribunal-battlemap": "map-tribunal",
             "a-cidade-de-loki-ambientacao": "cidadeloki", "a-torre-da-mesa-ambientacao": "torre",
             "3-4-andar-da-festa-battlemap": "map-festa", "3-4-andar-dos-espelhos-battlemap": "map-espelhos",
             "3-4-andar-das-chamas-battlemap": "map-chamas", "3-4-andar-tecnico-battlemap": "map-tecnico",
             "o-salao-da-mesa-alta-ambientacao": "salao", "o-salao-da-mesa-alta-battlemap": "map-salao",
             "epilogo-ambientacao": "epilogo"}
# artes reaproveitadas dentro do próprio caso: (cena atual, rótulo) -> cena do Foundry
SAME_CASE = {"bar-no-terraco-ambientacao": "visitas", "o-tribunal-ambientacao": "rei", "canteiro-do-tribunal-ambientacao": "orfaos"}
USED = set()


def link_scene(key):
    sc = SC[S[key]]
    return f'<p class="adc-cap">@UUID[Scene.{sc["_id"]}]{{Abrir a cena: {sc["name"]}}}</p>'


def portrait_div(src):
    return f'\n<div class="adc-portrait"><img src="{src}"></div>\n'


def fig(m):
    s_ = slug(m.group(1))
    if s_ in PORTRAITS:
        return portrait_div(PORTRAITS[s_])
    if s_ == "perigos-de-combate":
        return f'\n<figure class="adc-fig"><img src="{AS}/cenas/perigos-de-combate.webp"></figure>\n'
    key = ART_SCENE.get(s_)
    if key is None:
        return "\n"
    USED.add(s_)
    sc = SC[S[key]]
    cls = "adc-fig adc-map" if key.startswith("map-") else "adc-fig"
    return f'\n<figure class="{cls}"><img src="{sc["background"]["src"]}"></figure>{link_scene(key)}\n'


def reused(m):
    s_ = slug(m.group(1))
    if s_ in REUSED:
        k_ = REUSED[s_]
        return portrait_div(art(k_, "", "retratos"))
    if s_ in SAME_CASE:
        return "\n" + link_scene(SAME_CASE[s_]) + "\n"
    if s_ in PORTRAITS:
        return portrait_div(PORTRAITS[s_])
    return "\n"


md = re.sub(r"> \*\*Arte — (.+?)\*\*\s*\n+```text\n.*?```", fig, md, flags=re.S)
md = re.sub(r"> \*\*Arte reaproveitada — (.+?)\*\* · \*.*?\*", reused, md)
assert USED == set(ART_SCENE), set(ART_SCENE) - USED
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
html = re.sub(r"(?<=[.”)\"]) <strong>(Mythos|Quer|Tem|Como interpretar|Sabia|Na guerra):</strong>",
              r"<br><strong>\1:</strong>", html)


def actor_link(key, label="Abrir a ficha"):
    return f'<p class="adc-cap">@UUID[Actor.{K[key]}]{{{label}}}</p>'


for prefix, key in [("Ministra Helena Cronídia", "helena"), ("Hugo Corvino", "hugo"), ("Lucas Laufer", "laufer"),
                    ("Augusto Plaut", "plaut"), ("Dr. Rafael Arauto", "arauto"), ("Vera Sigal", "vera"),
                    ("Lívia Nakamura", "livia"), ("Jorge Vulcano", "vulcano"), ("Bruna Valente", "bruna"),
                    ("Ângelo Varma", "angelo"), ("Teo Tezca", "tezca"), ("Dênis Bacarat", "denis")]:
    html, n_ = re.subn(r"(<h3>" + re.escape(prefix) + r"[^<]*</h3>)", lambda m: m.group(1) + actor_link(key), html, count=1)
    assert n_ == 1, prefix


def links(pairs):
    return "".join(f'<p class="adc-cap">@UUID[Actor.{K[k_]}]{{{n_}}}</p>' for k_, n_ in pairs)


for h3, pairs in [("Perigos sociais", [("helena", "Ministra Helena Cronídia"), ("hugo", "Hugo Corvino / Odin"), ("vera", "Vera Sigal")]),
                  ("Perigos de combate", [("guerra", "A guerra no tribunal"), ("tropa", "Guerreiros da tropa de Odin"),
                                          ("corte", "Seguranças da corte"), ("denis", "Dênis Bacarat"), ("tezca", "Teo Tezca"),
                                          ("angelo", "Ângelo Varma"), ("seth", "Seth Desmond"), ("ray", "Ray Sólaris"),
                                          ("leona", "Leona Sekh"), ("laufer", "Lucas Laufer — Loki")]),
                  ("Figurantes com falas", [("delegada", "Delegada Sandra Reis"), ("garcom", "Garçom do restaurante"),
                                            ("reporter", "Repórter de TV")]),
                  ("Elenco condicional", [("ray", "Ray Sólaris"), ("isadora", "Isadora Iset"), ("seth", "Seth Desmond"),
                                          ("leona", "Leona Sekh"), ("ivo", "Ivo Varma"), ("frida", "Dra. Frida Vanir"),
                                          ("natan", "Prof. Natan Arcanjo"), ("victor", "Victor Gordian")])]:
    html, n_ = re.subn(r"(<h3>" + re.escape(h3) + r"</h3>)", lambda m: m.group(1) + links(pairs), html, count=1)
    assert n_ == 1, h3

OPEN = {"Visão geral": "abertura-do-caso", "Sessão 1": "cobertura-de-plaut", "Sessão 2": "a-cidade-amanhece-em-guerra",
        "Sessão 3": "a-torre-da-mesa", "Como está": "o-salao-da-mesa-alta"}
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
    "_id": JID, "name": "Último Lugar à Mesa — Guia do MC", "folder": F["jou"]["_id"], "sort": 0, "categories": [],
    "pages": [{"_id": gid("page", t), "name": re.sub("<.*?>", "", t), "type": "text", "sort": (i + 1) * 100000,
               "title": {"show": True, "level": 1},
               "text": {"format": 1, "content": f'<div class="mesa-alta ultimo-lugar-a-mesa">{b}</div>', "markdown": ""},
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
    "_id": ADV, "_key": f"!adventures!{ADV}", "name": "Último Lugar à Mesa", "img": f"{AS}/cenas/capa-do-caso.webp",
    "caption": "O último caso da Mesa Alta, em três sessões",
    "description": "<p>O homem mais rico da Cidade morreu na própria banheira. Os deuses que dividem a Cidade dizem que foi assassinato, e cada um tem a prova contra o outro. No alto da torre mais alta, uma cadeira ficou vazia.</p>"
                   f"<p>Importa: o Guia do MC completo com o iceberg do caso e a ficha Como está a sua Mesa, {len(AMB)} cenas de ambientação, {n_map} battlemaps com paredes, portas e luzes, "
                   f"{n_adv} Perigos com espectros, travas e movimentos, {n_npc} NPCs e tokens já posicionados (adversários ocultos). "
                   "Os NPCs que voltam dos outros casos usam os retratos e tokens desses casos.</p>",
    "actors": ACTORS, "combats": [], "items": [], "journal": [journal], "scenes": SCENES, "tables": [], "macros": [],
    "cards": [], "playlists": [], "folders": list(ROOT_F.values()) + list(F.values()), "sort": 50, "flags": {}, "_stats": STATS, "folder": None}

os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    os.remove(os.path.join(OUT, f))
json.dump(adventure, open(os.path.join(OUT, "Ultimo_Lugar_a_Mesa.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("atores", len(ACTORS), "cenas", len(SCENES), "páginas", len(pages))
