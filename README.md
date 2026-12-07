# City of Mist — Mesa Alta

Módulo de aventuras para o Foundry VTT (v13–v14) e o sistema **City of Mist / Mist Engine** (`city-of-mist`).

Várias aventuras ao redor da lore da **Mesa Alta**, o clube secreto de deuses que manda na Cidade. Cada caso roda sozinho e vem num compêndio próprio: importe só o que for jogar. Juntos, formam uma série.

## Aventuras incluídas

### Asas de Cera

Um bilionário cai em chamas diante de cem testemunhas que não lembram de nada. Uma detetive teimosa vê no caso a ponta de uma rede que manda na Cidade. E, no alto da torre mais brilhante, um sol que não aceita ser ofuscado.

- Guia do MC em journal (13 páginas, com o iceberg do caso), 14 cenas de ambientação e 4 battlemaps com paredes, portas, vidros e luzes.
- 9 Perigos com espectros e movimentos, 10 NPCs e tokens já posicionados (adversários ocultos).

### Reflexos no Espelho

Nico Valença tinha dois milhões de seguidores e nenhum espelho em casa. Três dias depois de cair na piscina de borda infinita do Hotel Aqua Miragem, ele faz uma live. Um terapeuta que nunca teve celular diz que aquela não é a voz dele. E, num rooftop da Cidade, alguém prepara a obra de arte do ano.

- Guia do MC em journal (13 páginas, com o iceberg do caso), 16 cenas de ambientação e 6 battlemaps com paredes, portas e luzes (o rooftop tem um mapa para a montagem e outro para o lançamento).
- 7 Perigos com espectros, travas e movimentos, 7 NPCs e tokens já posicionados (adversários ocultos).
- Apêndice no Guia do MC para ligar o caso ao Asas de Cera numa campanha.

### O Som da Chuva

Chove há 35 dias. O colunista que ouvia a cidade inteira morreu afogado na própria banheira, e a polícia arquivou como acidente. No alto do morro, um professor gentil abre as portas de um conjunto habitacional para quem precisa de abrigo. Faltam cinco dias para a arca se fechar.

- Guia do MC em journal (13 páginas, com o iceberg do caso), 24 cenas de ambientação com chuva e 4 battlemaps com paredes, portas e luzes.
- 7 Perigos com espectros, travas e movimentos, 7 NPCs e tokens já posicionados (adversários ocultos).
- Adendo para PJs Portais de deuses da chuva e apêndice para ligar o caso à Mesa Alta numa campanha.

### A Casa Sempre Ganha

No último minuto, o artilheiro do Pactolo F.C. arma o chute que salvaria o clube, e cai morto em campo. Ninguém tocou nele. O coração estava perfeito. Seguindo esse rastro, a galera descobre um padrão: mortes que chegam sempre na hora exata e um apostador elegante que acerta tudo e nunca sorri.

- Guia do MC em journal (13 páginas, com o iceberg do caso), 25 cenas de ambientação e 2 battlemaps com paredes, portas e luzes (a cobertura de Victor e o Tirso).
- 8 Perigos com espectros, travas e movimentos, 6 NPCs e tokens já posicionados (adversários ocultos).
- Apêndice para ligar o caso à Mesa Alta e aos outros três casos numa campanha.

### Fogo Trocado

A Cidade queima aos pedaços, e cada fogo escolhe o que come. Um contador morreu no último incêndio, e o pai dele quer o incendiário entregue nas suas mãos. Mas fogo tem dono, e na Mesa Alta toda culpa tem um endereço. Um caso com foco em combate: um chefe por sessão.

- Guia do MC em journal (10 páginas, com o iceberg do caso), 20 cenas de ambientação e 6 battlemaps com paredes, portas e luzes (a Galeria Floresta, o esgoto, o apartamento de Vicente, o galpão alfandegário, a avenida no apagão e a Subestação Leste).
- 7 Perigos com espectros, travas e movimentos, 6 NPCs e tokens já posicionados (adversários ocultos). Na Subestação Leste, as luzes começam ocultas por causa do apagão: revele quando a luz voltar.
- Apêndice para ligar o caso aos outros casos da Mesa Alta, com o rastro de Lucas Laufer.

### Último Lugar à Mesa

O homem mais rico da Cidade morreu na própria banheira. Os deuses que dividem a Cidade dizem que foi assassinato, e cada um tem a prova contra o outro. No alto da torre mais alta, uma cadeira ficou vazia: a Lei quer ocupá-la, e quem está acima da Lei também. O caso que encerra a campanha da Mesa Alta.

- Guia do MC em journal (10 páginas, com o iceberg do caso e a ficha Como está a sua Mesa), 18 cenas de ambientação e 7 battlemaps com paredes, portas e luzes (a cobertura de Plaut, o tribunal, os quatro andares da torre e o salão da Mesa Alta).
- 13 Perigos com espectros, travas e movimentos, 13 NPCs e tokens já posicionados (adversários ocultos). Os NPCs que voltam dos outros casos usam os retratos e tokens desses casos.
- No andar técnico, Seth, Ray e Leona estão todos posicionados e ocultos: revele só quem a sua Mesa tiver (ver Como está a sua Mesa).

## Instalação

No Foundry: *Add-on Modules → Install Module* e cole o manifesto:

```
https://raw.githubusercontent.com/pedronaraujo/City-of-Mist---Mesa-Alta/main/module.json
```

Ative o módulo num mundo com o sistema City of Mist. Na aba de compêndios, abra a pasta **Mesa Alta**, escolha a aventura e clique em **Import Adventure**.

> **Vindo da versão 1 (asas-de-cera)?** O ID do módulo mudou para `mesa-alta`. Desinstale o módulo antigo, instale este e reimporte a Asas de Cera nos mundos onde ela já estava (as imagens importadas pela versão antiga apontam para a pasta do módulo antigo).

## Desenvolvimento

```
python3 tools/tokens_asas_de_cera.py              # tokens redondos (Asas de Cera)
python3 tools/prep_reflexos.py "<pasta Imagens>"  # artes de Reflexos no Espelho -> assets/
python3 tools/tokens_reflexos.py                  # tokens redondos (Reflexos no Espelho)
python3 tools/build_asas_de_cera.py               # src/packs/asas-de-cera a partir de src/asas-de-cera/caso.md
python3 tools/build_reflexos_no_espelho.py        # src/packs/reflexos-no-espelho a partir de src/reflexos-no-espelho/caso.md
python3 tools/prep_som_da_chuva.py "<pasta Imagens>"  # artes de O Som da Chuva -> assets/
python3 tools/tokens_som_da_chuva.py              # tokens redondos (O Som da Chuva)
python3 tools/build_o_som_da_chuva.py             # src/packs/o-som-da-chuva a partir de src/o-som-da-chuva/caso.md
python3 tools/prep_casa_sempre_ganha.py "<pasta com as artes>"  # artes de A Casa Sempre Ganha -> assets/
python3 tools/tokens_casa_sempre_ganha.py         # tokens redondos (A Casa Sempre Ganha)
python3 tools/build_a_casa_sempre_ganha.py        # src/packs/a-casa-sempre-ganha a partir de src/a-casa-sempre-ganha/caso.md
python3 tools/prep_fogo_trocado.py "<pasta com as artes>"  # artes de Fogo Trocado -> assets/
python3 tools/tokens_fogo_trocado.py              # tokens redondos (Fogo Trocado)
python3 tools/build_fogo_trocado.py               # src/packs/fogo-trocado a partir de src/fogo-trocado/caso.md
python3 tools/prep_ultimo_lugar.py "<pasta Imagens>"  # artes de Último Lugar à Mesa -> assets/
python3 tools/tokens_ultimo_lugar.py              # tokens redondos (Último Lugar à Mesa)
python3 tools/build_ultimo_lugar_a_mesa.py        # src/packs/ultimo-lugar-a-mesa a partir de src/ultimo-lugar-a-mesa/caso.md
python3 tools/preview.py reflexos-no-espelho      # confere paredes, luzes e tokens dos battlemaps
node tools/pack.mjs                               # compila os compêndios LevelDB em packs/
# depois gere dist/mesa-alta.zip com module.json, README.md, styles, assets e packs
```

Cada aventura tem sua pasta em `assets/<aventura>/` e `src/<aventura>/`.

## Créditos e aviso

Escrito por Pedro Tostes. Material comunitário **não oficial**. City of Mist é marca da Son of Oak Game Studio. Artes geradas com IA (Midjourney). Uso em mesa pessoal.
