# Skill/Referência: How I Take Resistance Measurements With No Schematic (AN515-45-R6XD)

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=NMPQw37w1Rw
- **Categorias / Tags:** Notebook, Acer Nitro AN515-45-R6XD, sem esquema, medição de resistência, derramamento de líquido, oxidação, água e sabão, SSD, boardview equivalente

## Por que esta referência é valiosa
- **Protocolo prático de medição "às cegas" (sem esquema nem boardview):**
  1. Com o multímetro em resistência (ponta preta no GND, vermelha nos pontos), sondar **todas as bobinas** e **ambos os lados dos capacitores grandes (MLCC/tântalo)** próximos aos CIs principais. O objetivo inicial não é saber o valor exato de cada trilho, mas **descartar 0 Ω (curto franco)**.
  2. Referências empíricas citadas: CPU costuma ficar em **5–10 Ω** (~8 Ω neste Acer Nitro AMD), ~20 Ω pode ser chipset/SoC, ~270 Ω pode ser DRAM/auxiliar, valores em **kΩ** são ótimos e GPU dedicada frequentemente mede quase **0 Ω** mesmo saudável.
  3. **Exceção de armadilha:** Em circuitos de **áudio**, existem capacitores ligados entre terra analógico e terra digital — eles aparentam estar aterrados dos dois lados sem ser curto!
  4. **Pós-resistência sem curto:** Energizar, checar os **19 V** após o resistor *current sense* de entrada, procurar as fontes *always-on* (**3,3 V** e **5 V**) e observar a placa na câmera térmica (consumo ~5 W sem bateria e EC apenas morno a ~30 °C é normal).
- **Limpeza de líquido orgânico (refrigerante/bebida):** O autor destaca que **álcool isopropílico não remove resíduos orgânicos/açucarados** de refrigerante; nesses casos é necessário lavar com **água e sabão** (e secar muito bem depois).
- **Macete de boardview equivalente:** Quando não existe esquema/boardview exato da placa na bancada (ex.: ASUS RTX 3090), baixar o boardview de outro fabricante da mesma geração/plataforma (ex.: Gigabyte RTX 3090) e localizar o mesmo bloco de circuito para descobrir valores de resistores e capacitores.

## Quando acionar na conversa
- Reparo de notebook ou placa sem esquema/boardview disponível (incluindo falha após derramamento de líquido).
- Dúvida sobre o que é resistência normal vs. curto ao sondar bobinas e capacitores grandes sem referência prévia.
- Suspeita de curto em capacitor próximo ao circuito de áudio (ambos os lados dando baixa resistência ao GND).
- Notebook liga e dá vídeo, mas não detecta SSD/periférico após contato com líquido.

## Momentos-Chave (Timestamps)
- [00:31](https://www.youtube.com/watch?v=NMPQw37w1Rw&t=31s) — Sondagem de resistência em todas as bobinas sem esquema (CPU ~8 Ω, GPU quase 0 Ω, busca por 0 Ω indevido e leituras em kΩ).
- [01:26](https://www.youtube.com/watch?v=NMPQw37w1Rw&t=86s) — Checagem dos dois lados dos capacitores grandes ao redor dos chips (exceção de áudio com GND analógico/digital) e resistor de *current sense*.
- [02:30](https://www.youtube.com/watch?v=NMPQw37w1Rw&t=150s) — Energização após descartar curtos: medição de 19 V no resistor sense e busca pelas tensões *always-on* de 3,3 V e 5 V.
- [04:21](https://www.youtube.com/watch?v=NMPQw37w1Rw&t=261s) — Inspeção térmica em standby (~30 °C na região de 5 V e EC levemente morno considerados normais).
- [05:56](https://www.youtube.com/watch?v=NMPQw37w1Rw&t=356s) — Notebook dá vídeo, mas falha ao detectar SSDs → remoção completa da placa-mãe para inspecionar o verso oxidado.
- [06:48](https://www.youtube.com/watch?v=NMPQw37w1Rw&t=408s) — Regra de limpeza para bebidas/derramamentos orgânicos: usar água e sabão (álcool isopropílico não dissolve).
- [07:00](https://www.youtube.com/watch?v=NMPQw37w1Rw&t=420s) — Avaliação empírica de resistores/indutores e macete de usar boardview de marca concorrente equivalente quando falta o exato.

## Adaptação para a Nossa Bancada
- **Vantagem com a Joyfox 30V/10A:** Em vez de ligar direto no carregador do notebook com medidor de tomada (como no vídeo), alimente a entrada de 19 V pela **Joyfox 30V/10A** com limite de corrente controlado (ex.: 1 A–2 A inicial) para enxergar consumo em mA com precisão e evitar danos caso exista fuga oculta.
- **Térmica e Microscópio:** A **NOYAFA térmica** verifica perfeitamente se o EC ou reguladores 3,3 V/5 V estão em temperatura normal (~30 °C) ou aquecendo por fuga. O **MICROLONG 1080P** permite mapear pontos de corrosão por refrigerante nos dois lados do PCB e nos slots M.2 antes e depois da lavagem com água e sabão (finalizando com enxágue em álcool isopropílico e secagem suave com a **YiHUA 8858 IV**).
- **Softwares na Bancada:** Para a dica de usar boardview equivalente, o **OpenBoardView / BoardViewer** roda nativamente no nosso ambiente multi-OS sem necessidade de assinatura paga imediata.
