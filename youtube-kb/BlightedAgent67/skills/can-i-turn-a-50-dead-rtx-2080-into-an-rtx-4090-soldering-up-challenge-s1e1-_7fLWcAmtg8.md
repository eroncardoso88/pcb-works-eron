# Skill/Referência: Can I Turn a $50 Dead RTX 2080 Into an RTX 4090? — Soldering Up Challenge S1E1

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=_7fLWcAmtg8
- **Categorias / Tags:** GPU, RTX 2080, Micron 2018, early Micron, artefatos, Space Invaders, GDDR6, reballing BGA, estêncil, strap resistors, troca de fabricante VRAM

## Por que esta referência é valiosa
Guia definitivo para diagnosticar e corrigir o famoso defeito de lote **"Early Micron" (2018)** nas placas RTX série 20 e executar com segurança a **troca completa de fabricante de VRAM (Micron -> Samsung)** com reballing manual:
1. **Identificação rápida do fabricante de VRAM pelo multímetro (sem abrir a placa):** medindo `FBVDDQ` nos capacitores atrás das memórias, **`~63 Ω`** indica **Micron ou Hynix**, enquanto **Samsung** lê **`10–12 Ω`** (ou `10–20 Ω` a frio).
2. **Sintomas enganosos do lote defeituoso (Micron 2018):** parece falha de core/VCore (erros de DirectX no Heaven, crashes sob carga, tela preta, pixelação, artefatos arco-íris / *Space Invaders*), além de linhas horizontais verdes típicas de GDDR6. Confirma-se olhando o *date code* no chip Micron: **começando com `8` = fabricado em 2018**.
3. **Dicas de ouro no reballing e soldagem das VRAMs:**
   - No jig com estêncil: aplicar camada **bem fina e uniforme** de fluxo com pincel; **raspar pads cinzentos/oxidados com a pinça** antes de fundir as esferas (senão a esfera não adere); usar **ar quente em temperatura baixa e vazão baixa**. Sempre rebalar chips extras (10 para 8 necessários).
   - Na placa (pré-aquecida): tocar cada chip com a pinça antes de puxar para não arrancar pads; preaquecer os chips novos antes de posicionar para evitar choque térmico; observar o **pino 1 (ponto no canto)** — **placas Nvidia alternam a rotação das VRAMs ao redor do core**, enquanto AMD mantém todas na mesma orientação (os pads de energia do GDDR6 são simétricos, então errar rotação não queima, apenas obriga a refazer).
   - **Armadilha térmica na medição pós-solda:** com o PCB/die ainda quente, a memória Samsung leu **`5 Ω`**, mas ao colocar o dissipador e esfriar voltou para o normal (`10–20 Ω`).
4. **Straps ao converter Micron -> Samsung na RTX 2080:** Micron usava `100` (`STRAP0=1` em *pull-up* `1.8V` com resistor de `100 kΩ`); para Samsung, mover `STRAP0` para *pull-down* GND (`000`) e validar com o multímetro (`100 kΩ` do traço do strap ao GND).

## Quando acionar na conversa
- RTX 2070 / 2080 / 2080 Ti dando vídeo normalmente, mas travando em 3D/jogos, dando erro de DirectX, tela preta ou artefatos *Space Invaders* / linhas verdes horizontais.
- Identificação de fabricante de VRAM (Samsung vs Micron/Hynix) apenas pela resistência de `FBVDDQ`.
- Execução passo a passo de reballing de memórias GDDR6 com estêncil e troca de configuração de *strap resistors* entre fabricantes.

## Momentos-Chave (Timestamps)
- [02:07](https://www.youtube.com/watch?v=_7fLWcAmtg8&t=127s) — Regra prática pela resistência de `FBVDDQ`: `~63 Ω` = Micron/Hynix; `10–12 Ω` = Samsung.
- [02:22](https://www.youtube.com/watch?v=_7fLWcAmtg8&t=142s) — Sintomas do lote defeituoso *early Micron* (parecem falha de core: erro DirectX, crashes sob carga, *Space Invaders*) + linhas horizontais verdes de GDDR6.
- [04:11](https://www.youtube.com/watch?v=_7fLWcAmtg8&t=251s) — Como confirmar o lote 2018 pelo *date code* começando com `8` impresso no chip Micron.
- [05:15](https://www.youtube.com/watch?v=_7fLWcAmtg8&t=315s) — Preparação do reballing no jig: limpeza com malha + IPA, fluxo fino com pincel, depósito das esferas pelo estêncil e raspagem de pads cinzentos/oxidados.
- [07:04](https://www.youtube.com/watch?v=_7fLWcAmtg8&t=424s) — Fusão das esferas com ar quente em baixa temperatura e baixa vazão; dica de rebalar chips extras de reserva.
- [07:31](https://www.youtube.com/watch?v=_7fLWcAmtg8&t=451s) — Retrabalho no PCB: pré-aquecedor, teste com pinça antes de levantar chips, preparação dos pads planos com estanho leaded + malha, e pré-aquecimento dos chips novos.
- [08:52](https://www.youtube.com/watch?v=_7fLWcAmtg8&t=532s) — Regra de orientação: placas Nvidia alternam a rotação do pino 1 das VRAMs ao redor da GPU (AMD mantém igual).
- [09:35](https://www.youtube.com/watch?v=_7fLWcAmtg8&t=575s) — Alerta: resistência da memória Samsung lê mais baixa (`5 Ω`) logo após soldar com a placa quente, subindo para `10–20 Ω` ao esfriar.
- [10:22](https://www.youtube.com/watch?v=_7fLWcAmtg8&t=622s) — Reconfiguração de *strap resistors* de Micron (`100`) para Samsung (`000`) usando resistor de `100 kΩ` e confirmação com multímetro + MATS/MODS.

## Adaptação para a Nossa Bancada
- **Diagnóstico inicial imediato:** já podemos aplicar hoje mesmo com nosso **multímetro padrão** (medindo `FBVDDQ` atrás das memórias para saber se é `~63 Ω` Micron/Hynix ou `10–12 Ω` Samsung) e com o **MICROLONG 1080P** (lendo o *date code* `8xxxx` nos chips Micron e verificando trilhas/pads).
- **Ferramentas pendentes para executar o reparo completo:** trocar e rebalar 8 chips GDDR6 com segurança exige **chapa pré-aquecedora BGA**, **jig + estêncil GDDR6** e esferas de solda com chumbo (`0.45mm` ou pasta apropriada). Tentar remover e soldar 8 BGAs apenas com a **YiHUA 8858 IV** e **Quicko T12-942** aumenta muito o risco de delaminação ou solda fria. Se surgir uma RTX série 20 com *early Micron*, **esse é um bom momento para considerar comprar um pré-aquecedor BGA e um kit de estênceis/jig GDDR6**.
- **Softwares:** baixar **MODS/MATS** no Linux da bancada para validar os 8 canais após o reparo e confirmar a mudança de fabricante no **GPU-Z** (Windows).
